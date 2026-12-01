"""Isolated SC-A1 deterministic safety coupling. No source model or RNG mutation."""
import csv
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path
import resource
import subprocess
import sys
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import autonomous_safety as aq
import common_mode_dependence as hd
import exact_g as ex
import exposure_intensity as ei
import time_varying_g as tv
from manuscript_figure_data import build_figure3_data as f3

HERE = Path(__file__).resolve().parent
CONFIG_HASH = 'acd6da6b0d90f1a6000b4274c0ffdeb50e211df682364f10b18ac0ef8c383f4f'


def config():
    raw = (HERE / 'config.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != CONFIG_HASH:
        raise ValueError('frozen config changed')
    return json.loads(raw)


def coupled_log_safety(autonomous_log_safety, log_capability, theta):
    if theta < 0 or not math.isfinite(theta):
        raise ValueError('theta must be a nonnegative finite elasticity')
    # Exact delegation avoids a null-path recomputation.
    if theta == 0:
        return autonomous_log_safety
    return autonomous_log_safety + theta * log_capability


def exposure_counts(log_capability, eta_aut, exposure_elasticity, E0):
    if isinstance(E0, bool) or not isinstance(E0, int) or E0 < 1:
        raise ValueError('E0 must be a positive integer')
    values = []
    for t, lc in enumerate(log_capability, 1):
        exponent = eta_aut * t + exposure_elasticity * float(lc)
        raw = E0 if exponent == 0 else E0 * math.exp(exponent)
        if not math.isfinite(raw):
            raise OverflowError('exposure cannot be represented without clipping')
        values.append(math.ceil(raw))
    return tuple(values)


def share_path(kind, steps, xi=.01):
    if kind == 'independent': return np.ones(steps)
    if kind == 'fixed_half': return np.full(steps, .5)
    if kind == 'perfect_common': return np.zeros(steps)
    if kind == 'declining_half': return .5 * np.exp(-xi * np.arange(1, steps + 1))
    raise ValueError(kind)


def h_transform(hazards, counts, shares):
    """Exact retained H joint law with new prompt-native schedule compilation.

    This accepts derived new-grid values; it does not manufacture earned F2 objects.
    Retained rational marginal helper and safe integer multiplication are reused.
    """
    if not (len(hazards) == len(counts) == len(shares)):
        raise ValueError('inconsistent paths')
    common, idio, c_values, p_values = [], [], [], []
    for h_raw, count, share in zip(hazards, counts, shares):
        h, u_float = float(h_raw), float(share)
        if isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ValueError('exposure must be a nonnegative Python integer')
        if not math.isfinite(h) or not 0 <= h <= 1 or not 0 <= u_float <= 1:
            raise ValueError('invalid marginal/share')
        u = Fraction.from_float(u_float)
        if count == 0:
            c = p = co = it = 0.
        elif h == 1:
            c, p = (1., 0.) if u == 0 else (1-u_float, 1.)
            co = math.inf if u == 0 else -math.log(u_float)
            it = 0. if u == 0 else math.inf
        else:
            cr, pr = hd._exact_marginal(h, u)
            c, p = float(cr), float(pr)
            co = -math.log1p(-c)
            it = (-math.log1p(-h) - co) if count == 1 else ei._finite_int_times_float(count, -math.log1p(-p))
        common.append(co); idio.append(it); c_values.append(c); p_values.append(p)
    co, it = np.asarray(common), np.asarray(idio)
    lam = co + it
    cumulative = np.cumsum(lam)
    survival = np.exp(-cumulative)
    return dict(common=co, idio=it, c=np.array(c_values), p=np.array(p_values),
                lam=lam, cumulative=cumulative, survival=survival,
                aggregate_hazard=-np.expm1(-lam))


def rates(alpha, q_aut, theta, g, eta_aut, exposure_elasticity, xi):
    beta = alpha * (q_aut + (theta-1)*g)
    eta = eta_aut + exposure_elasticity*g
    snap = lambda x: 0. if abs(x) < 1e-14 else x
    return {k:snap(v) for k,v in dict(beta=beta,eta=eta,common_margin=beta,
             independent_margin=beta-eta,declining_margin=beta+xi-eta,
             d_common_dg=alpha*(theta-1),
             d_independent_dg=alpha*(theta-1)-exposure_elasticity).items()}


def analytic_phase(r, dependence):
    # Permanent positive support and nonnegative eta are premises of this pilot.
    if r['eta'] < 0: raise ValueError('negative eta requires revised ceil/support theory')
    if r['beta'] < 0: return 'divergent_eventual_saturation'
    if r['beta'] == 0: return 'divergent_constant_marginal'
    margin = r['common_margin'] if dependence == 'perfect_common' else (
        r['declining_margin'] if dependence == 'declining_half' else r['independent_margin'])
    if margin > 0: return 'convergent'
    return 'divergent_comparable_equality' if margin == 0 else 'divergent_idiosyncratic_account'


def geometric(h0, rate, T):
    if rate <= 0: raise ValueError('positive geometric decay required')
    return h0 * math.exp(-rate*(T+1)) / (-math.expm1(-rate))


def terminal_bounds(h0, E0, r, dep, xi, T, total):
    if analytic_phase(r, dep) != 'convergent':
        return dict(terminal_S_lower=0.,terminal_S_upper=0.,terminal_status='analytic_zero',
                    remainder_lower=math.inf,remainder_upper=math.inf)
    beta, eta = r['beta'], r['eta']
    hs = geometric(h0,beta,T)
    if dep == 'perfect_common': lower = upper_numerator = hs
    elif dep == 'declining_half':
        us = .5*geometric(h0,beta+xi,T)
        eus = .5*E0*geometric(h0,beta+xi-eta,T)
        lower, upper_numerator = hs-us+eus, hs+us+eus
    else:
        u = 1. if dep == 'independent' else .5
        eus = u*E0*geometric(h0,beta-eta,T)
        lower = (1-u)*hs+eus
        upper_numerator = (0. if u == 1 else hs)+eus+u*hs
    upper = upper_numerator/(1-h0*math.exp(-beta*T))
    # The floating-point envelope is deliberately reported as numerical, not certified intervals.
    lower = max(0.,lower*(1-1e-12))
    upper *= 1+1e-12
    lo = math.exp(-total-upper)*(1-1e-12)
    hi = min(1.,math.exp(-total-lower)*(1+1e-12))
    return dict(terminal_S_lower=lo,terminal_S_upper=hi,
                terminal_status='geometric_numerical_bounds',remainder_lower=lower,remainder_upper=upper)


def new_path(cfg, g, theta, exposure_elasticity, dep, q_aut=None):
    q = cfg['q_aut'] if q_aut is None else q_aut
    steps = max(cfg['checkpoints'])
    t = np.arange(1,steps+1)
    lc, auto = g*t, q*t
    lq = coupled_log_safety(auto,lc,theta)
    # Use logQ-logC to earn hazard; rate formula is independent theorem-side verification.
    logh = math.log(cfg['h0']) - cfg['alpha']*(lq-lc)
    h = np.exp(np.minimum(0.,logh))
    E = exposure_counts(lc,cfg['eta_aut'],exposure_elasticity,cfg['E0'])
    u = share_path(dep,steps,cfg['declining_xi'])
    result = h_transform(h,E,u)
    result.update(logC=lc,logQ=lq,h=h,E=E,u=u)
    return result


def retained_path(cfg, theta, slowdown=None, capability_only=False):
    locked = json.loads((ROOT/'autonomous_safety_m3d2/config.json').read_text())
    g, T, start = cfg['retained_g'],locked['T_HORIZON'],locked['T0_MAIN']
    q = locked['Q0_MAIN'][str(g)]
    if slowdown is None:
        lc = tv.logcap_path(tv.seg_const(g),T)
        auto = aq.logcap_path(aq.seg_q_const(q),T)
    else:
        s,D = slowdown
        dq = 0. if capability_only else aq.dq_for_matched_eq(locked['E_Q_MAIN'],s,locked['D_EQ_MAIN'])
        lc = tv.logcap_path(tv.seg_temp_slowdown(g,s,start,start+D),T)
        auto = aq.logcap_path(aq.seg_q_accel(q,dq,start,start+D),T)
    lq = coupled_log_safety(auto,lc,theta)
    return ex.exact_g_only(lc,lq,t_horizon=T)


def write_csv(path, rows):
    keys = list(dict.fromkeys(k for row in rows for k in row))
    with path.open('w',newline='') as handle:
        writer = csv.DictWriter(handle,fieldnames=keys,lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)


def verify_source_hashes():
    inv = json.loads((HERE/'source_inventory.json').read_text())
    for r in inv['sources'] + inv['local_preservation']:
        if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest() != r['sha256']:
            raise ValueError('source/local change since freeze: '+r['path'])
    return len(inv['sources']),len(inv['local_preservation'])


def run(output):
    cfg = config()
    if output.exists(): raise FileExistsError('immutable outputs already exist')
    verify_source_hashes()
    # Fail closed on uncommitted pilot changes; unrelated pre-existing edits allowed.
    dirty = subprocess.check_output(['git','status','--porcelain','--','sc_a1','tests/test_sc_a1.py'],cwd=ROOT,text=True)
    if dirty.strip(): raise ValueError('SC-A1 implementation must be committed before execution: '+dirty)
    start = time.perf_counter()
    rows, paths, initials = [], [], []
    primary = itertools.product(cfg['g'],cfg['theta'],cfg['exposure_elasticity'],cfg['dependence'])
    controls = itertools.product(cfg['g'],cfg['control_theta'],[0],cfg['control_dependence'])
    for family, cases in [('primary',primary),('control',controls)]:
        for j,(g,theta,k,dep) in enumerate(cases):
            cell = f'{family}_{j:03d}'
            q = cfg['q_aut'] if family == 'primary' else cfg['control_q_aut']
            r = rates(cfg['alpha'],q,theta,g,cfg['eta_aut'],k,cfg['declining_xi'])
            result = new_path(cfg,g,theta,k,dep,q)
            specs = dict(cell_id=cell,family=family,g=g,theta=theta,exposure_elasticity=k,dependence=dep,q_aut=q,eta_aut=cfg['eta_aut'],xi=cfg['declining_xi'] if dep=='declining_half' else 0.)
            initials.append(dict(**specs,t=0,C=1.,Q=1.,marginal_hazard=cfg['h0'],E=cfg['E0'],Lambda=0.,S=1.,initial_state_not_exposed=True))
            for T in cfg['checkpoints']:
                total = float(result['cumulative'][T-1])
                rows.append(dict(**specs,T=T,**r,analytic_phase=analytic_phase(r,dep),
                    common_Lambda=float(np.sum(result['common'][:T])),
                    idiosyncratic_Lambda=float(np.sum(result['idio'][:T])),
                    Lambda_T=total,S_T=float(result['survival'][T-1]),
                    RMST_steps=1+float(np.sum(result['survival'][:T-1])),
                    **terminal_bounds(cfg['h0'],cfg['E0'],r,dep,cfg['declining_xi'],T,total)))
            for i in range(max(cfg['checkpoints'])):
                paths.append(dict(cell_id=cell,t=i+1,logC=float(result['logC'][i]),logQ=float(result['logQ'][i]),
                    marginal_hazard=float(result['h'][i]),E=result['E'][i],u=float(result['u'][i]),
                    aggregate_hazard=float(result['aggregate_hazard'][i]),
                    common_step_Lambda=float(result['common'][i]),idiosyncratic_step_Lambda=float(result['idio'][i]),
                    cumulative_Lambda=float(result['cumulative'][i]),S=float(result['survival'][i])))
    if len(rows)!=312 or len(initials)!=156: raise AssertionError('grid completeness')
    locked = json.loads((ROOT/'autonomous_safety_m3d2/config.json').read_text())
    retained, retained_paths = [], []
    # Source-authority recovery performed again as run entry gate, with no retained writes.
    reference = f3.matched_rows(ROOT)
    checks = dict(config_sha256=CONFIG_HASH,primary_cells=144,control_cells=12,checkpoint_rows=len(rows),
                  original_Figure3_rows_recovered=len(reference),scientific_RNG=False,
                  source_and_local_hashes_verified=verify_source_hashes())
    for theta in cfg['retained_theta']:
        base = retained_path(cfg,theta)
        arms = [('baseline',None,False)] + [(f'{kind}_s{s}',(s,D),kind=='capability_only') for kind in ['combined','capability_only'] for s,D in locked['EQ_PROFILES']]
        for arm, slow, only in arms:
            e = base if slow is None else retained_path(cfg,theta,slow,only)
            lam = -np.log1p(-e.h_path)
            row = dict(theta=theta,arm=arm,T=len(e.S_path),g=cfg['retained_g'],q_aut=.01,
                       original_exposure='binary_gate',original_dependence='independent',
                       Lambda_T=e.Lambda_total,S_T=float(e.S_path[-1]),RMST_steps=e.rmst,
                       delta_Lambda_vs_baseline=e.Lambda_total-base.Lambda_total,
                       delta_S_vs_baseline=float(e.S_path[-1]-base.S_path[-1]),
                       delta_RMST_vs_baseline=e.rmst-base.rmst,
                       postwindow_relative_buffer=float((e.logQ-e.logC-base.logQ+base.logC)[-1]),
                       terminal_status='unevaluated_original_gate_suffix')
            retained.append(row)
            for i in range(len(e.S_path)):
                retained_paths.append(dict(theta=theta,arm=arm,t=i+1,C=float(e.C_path[i]),Q=float(e.Q_path[i]),
                    logC=float(e.logC[i]),logQ=float(e.logQ[i]),E=int(e.I_path[i]),
                    marginal_hazard=float(e.h_path[i]),aggregate_hazard=float(e.h_path[i]),
                    step_Lambda=float(lam[i]),cumulative_Lambda=float(e.Lambda_path[i]),S=float(e.S_path[i])))
    # All products staged inside a new folder; any exception remains explicit failure evidence.
    output.mkdir(parents=True)
    write_csv(output/'cases.csv',rows)
    write_csv(output/'initial_conditions.csv',initials)
    write_csv(output/'trajectories.csv',paths)
    write_csv(output/'retained_cases.csv',retained)
    write_csv(output/'retained_trajectories.csv',retained_paths)
    elapsed = time.perf_counter()-start
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024**2 if sys.platform=='darwin' else 1024)
    checks.update(elapsed_seconds=elapsed,peak_RSS_MiB=rss,
        implementation_lock=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        retained_rows=len(retained),retained_path_rows=len(retained_paths),status='PASS')
    if elapsed>cfg['execution_limit_seconds'] or rss>cfg['execution_limit_rss_mb']:
        checks['status']='STOP_RESOURCE_SCOPE'
    (output/'execution.json').write_text(json.dumps(checks,indent=2)+'\n')
    print(json.dumps(checks,indent=2))


if __name__ == '__main__':
    run(HERE/'outputs')

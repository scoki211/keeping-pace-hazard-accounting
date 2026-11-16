"""SC-A6 numerical helpers; retained SC-A2 laws and explicit interval accounting."""
import csv
from decimal import Decimal, localcontext, ROUND_CEILING
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import sys
import numpy as np
from sc_a1 import pilot as a1
from sc_a2 import pilot as a2
import time_varying_g as tv

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE/'config.json').read_text())
D = lambda x: Decimal(str(x))


def read(path):
    with (ROOT/path).open(newline='') as f:
        return list(csv.DictReader(f))


def write(name, rows):
    if not rows:
        raise ValueError('empty table '+name)
    keys = list(rows[0])
    with (HERE/name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator='\n')
        w.writeheader()
        for row in rows:
            if set(row) != set(keys):
                raise ValueError('inconsistent schema '+name)
            w.writerow(row)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def near(a, b):
    return a == b or math.isclose(float(a), float(b), abs_tol=1e-12, rel_tol=1e-10)


def label(delta, a, b):
    if abs(delta) <= CFG['zero_atol']+CFG['zero_rtol']*max(abs(a), abs(b)):
        return 'null'
    return 'increase' if delta > 0 else 'decrease'


def prob(L):
    return -math.expm1(-L)


def finite(L):
    return (float(L), float(L))


def compare(B, I, exact_equal=False):
    bl, bu = B; il, iu = I
    pb = (prob(bl), prob(bu)); pi = (prob(il), prob(iu))
    dl = ('', '') if math.isinf(bl) and math.isinf(il) else (il-bu, iu-bl)
    dp = (pi[0]-pb[1], pi[1]-pb[0])
    rel = (pi[0]/pb[1]-1, pi[1]/pb[0]-1) if pb[0] else ('', '')
    exact = bl == bu and il == iu
    if exact_equal:
        sign = 'null'
    elif exact:
        sign = label(dp[0], pb[0], pi[0])
    else:
        # Overlap always unresolved, including tiny padded intervals.
        sign = 'increase' if il > bu else 'decrease' if iu < bl else 'unresolved'
        if sign != 'unresolved' and max(abs(dp[0]), abs(dp[1])) <= CFG['zero_atol']+CFG['zero_rtol']*max(pb+pi):
            sign = 'null'
    return dict(Lambda_B_lower=bl, Lambda_B_upper=bu, Lambda_I_lower=il, Lambda_I_upper=iu,
        delta_Lambda_lower=dl[0], delta_Lambda_upper=dl[1],
        probability_B_lower=pb[0], probability_B_upper=pb[1],
        probability_I_lower=pi[0], probability_I_upper=pi[1],
        delta_probability_lower=dp[0], delta_probability_upper=dp[1],
        relative_probability_change_lower=rel[0], relative_probability_change_upper=rel[1], sign=sign,
        delta_Lambda_status='undefined_infinity_minus_infinity' if dl[0] == '' else 'defined')


def arms():
    return [('baseline', 1., 0, False)]+[(f'{kind}_s{s:g}', s, dur, kind=='combined')
        for kind in ['combined', 'capability_only'] for s, dur in CFG['profiles']]


def schedule(rate, onset, s, duration, T):
    if duration == 0 or s == 1:
        return tv.logcap_path([(1, rate)], T)
    segs = [(1, rate), (onset, s*rate)]
    if onset+duration <= T:
        segs.append((onset+duration, rate))
    return tv.logcap_path(segs, T)


@lru_cache(maxsize=512)
def profile_counts(g, onset, s, duration, psi, eta, T, K=0):
    """80-digit outward enclosures, exact decimal schedule, Python int ceilings."""
    with localcontext() as ctx:
        ctx.prec = CFG['decimal_precision']
        values = []
        for t in range(1, T+1):
            n = max(0, min(duration, t-onset+1))
            lc = D(g)*(D(t)-(1-D(s))*n)
            exponent = D(psi)*lc+D(eta)*t
            if exponent == 0:
                values.append(CFG['E0']); continue
            if K:
                y = (-exponent).exp()
                A = D(K)/CFG['E0']-1
                lowden = (1+(A*y.next_minus()).next_minus()).next_minus()
                highden = (1+(A*y.next_plus()).next_plus()).next_plus()
                lo = (D(K)/highden).next_minus()
                hi = (D(K)/lowden).next_plus()
            else:
                y = exponent.exp()
                lo = (D(CFG['E0'])*y.next_minus()).next_minus()
                hi = (D(CFG['E0'])*y.next_plus()).next_plus()
            a = int(lo.to_integral_value(rounding=ROUND_CEILING))
            b = int(hi.to_integral_value(rounding=ROUND_CEILING))
            # Logistic limit can be provably below K while rounding to K at 80 digits.
            if K and b == K+1 and a == K:
                b = K
            require(a == b, 'unresolved decimal ceiling')
            values.append(a)
    return tuple(values)


def path(alpha, theta, psi, law, g=.02, onset=100, s=1., duration=0,
         combined=False, eta=0., K=0, T=1000, q=.03):
    lc = schedule(g, onset, s, duration, T)
    dq = CFG['E_Q']/duration if combined and duration else 0.
    auto = schedule(q, onset, (q+dq)/q, duration, T) if dq else schedule(q, onset, 1, 0, T)
    lq = a1.coupled_log_safety(auto, lc, theta)
    h = np.exp(np.minimum(0., math.log(CFG['h0'])-alpha*(lq-lc)))
    E = profile_counts(g, onset, s, duration, psi, eta, T, K)
    u = a1.share_path(law, T, CFG['xi'])
    result = a1.h_transform(h, E, u)
    result.update(logC=lc, logQ=lq, h=h, E=E, u=u)
    # Decimal rates classify equalities without binary64 cancellation.
    beta = D(alpha)*(D(q)+(D(theta)-1)*D(g))
    erate = D(eta)+D(psi)*D(g)
    margin = beta if law == 'perfect_common' or K else (beta+D(CFG['xi'])-erate if law == 'declining_half' else beta-erate)
    phase = 'convergent' if beta > 0 and margin > 0 else 'divergent'
    result.update(beta=float(beta), eta=float(erate), phase=phase,
        equality=beta == 0 or margin == 0,
        equality_classification='pure_exponential_residual_nondecaying_divergent' if phase=='divergent' and (beta==0 or margin==0) else '',
        H=CFG['h0']*math.exp(alpha*((theta-1)*g*(1-s)*duration-(CFG['E_Q'] if combined and duration else 0))),
        A=CFG['E0']*math.exp(-psi*g*(1-s)*duration), K=K)
    return result


def geo(amplitude, rate, T):
    require(rate > 0, 'nonpositive geometric decay')
    return amplitude*math.exp(-rate*(T+1))/(-math.expm1(-rate))


def terminal(hpath, epath=None, law='independent', T=1000, total=None):
    epath = hpath if epath is None else epath
    if hpath['phase'] != 'convergent':
        return (math.inf, math.inf)
    if total is None:
        total = float(hpath['cumulative'][T-1])
    beta = hpath['beta']; eta = epath['eta']; H = hpath['H']; A = epath['A']
    hs = geo(H, beta, T)
    if epath['K']:
        uh = 0 if law=='perfect_common' else geo(H, beta+CFG['xi'], T)*.5 if law=='declining_half' else hs*(1 if law=='independent' else .5)
        lo = hs; hi = hs+(epath['K']-1)*uh
    elif law == 'perfect_common':
        lo = hi = hs
    elif law == 'declining_half':
        us = .5*geo(H, beta+CFG['xi'], T)
        eus = .5*geo(H*A, beta+CFG['xi']-eta, T)
        lo, hi = hs-us+eus, hs+us+eus
    else:
        u = 1. if law == 'independent' else .5
        eus = u*geo(H*A, beta-eta, T)
        lo, hi = (1-u)*hs+eus, hs+eus
    hi /= 1-H*math.exp(-beta*T)
    eps = CFG['padding']; error = eps*max(1., total)
    return (max(total, total-error+max(0.,lo*(1-eps))), total+error+hi*(1+eps))


def endpoint(p, name):
    T = a2.stopping_index(p['logC'])[0] if name == 'destination' else int(name[1:])
    return T, finite(p['cumulative'][T-1])


def allocations(b, i, law, name):
    """Destination exposure is stopped on its own arm, including cross substitutions."""
    TB = a2.stopping_index(b['logC'])[0] if name=='destination' else 1000 if name=='terminal' else int(name[1:])
    TI = a2.stopping_index(i['logC'])[0] if name=='destination' else TB
    vals = {}
    for key, hp, ep, n in [('BB',b,b,TB),('IB',i,b,TB),('BI',b,i,TI),('II',i,i,TI)]:
        if key in ['BB','II']:
            total = float(hp['cumulative'][n-1])
        else:
            cache_key = '_hybrid_'+key
            if cache_key not in i:
                lam = a1.h_transform(hp['h'], ep['E'], hp['u'])['lam']
                i[cache_key] = np.cumsum(lam)
            total = float(i[cache_key][n-1])
        vals[key] = terminal(hp, ep, law, n, total) if name=='terminal' else finite(total)
    if any(math.isinf(v[0]) for v in vals.values()):
        return dict(D_sym_lower='',D_sym_upper='',X_sym_lower='',X_sym_upper='',allocation_status='undefined_divergent_hazard_totals')
    bb, ib, bi, ii = (vals[k] for k in ['BB','IB','BI','II'])
    dl = (ib[0]-bb[1]+ii[0]-bi[1])/2
    du = (ib[1]-bb[0]+ii[1]-bi[0])/2
    xl = (bi[0]-bb[1]+ii[0]-ib[1])/2
    xu = (bi[1]-bb[0]+ii[1]-ib[0])/2
    return dict(D_sym_lower=dl,D_sym_upper=du,X_sym_lower=xl,X_sym_upper=xu,allocation_status='bounded' if name=='terminal' else 'finite')


def crossing(p, threshold):
    hits = np.flatnonzero(p['cumulative'] > -math.log(threshold))
    return int(hits[0])+1 if len(hits) else ''


def delay(b, i, meta, T, reason='horizon_limit'):
    rows = []
    for threshold in CFG['delay_thresholds']:
        tb, ti = crossing(b, threshold), crossing(i, threshold)
        rows.append(dict(**meta, survival_threshold=threshold, first_step_B=tb, first_step_I=ti,
            delay_steps=ti-tb if tb and ti else '', horizon=T,
            status='observed' if tb and ti else 'right_censored_'+reason,
            first_step_B_lower=tb if tb else T+1, first_step_I_lower=ti if ti else T+1))
    return rows

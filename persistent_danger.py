"""M3-I2 exact persistent/non-retirable opportunity architecture.

Persistence is earned by an immutable deterministic label rule applied to the
same monotone created-unit ledger earned by M3-E2.  It changes only the stock
partition, available stock, and gate.  The inherited hazard source and F2
``E=I*L`` aggregation remain downstream.
"""

from dataclasses import dataclass

import numpy as np

import absorption_dynamics as ad
from chain_1d import cumhaz_term
import exact_g as ex
import exposure_intensity as ei
from hazard import one_step_hazard


_KINDS = {"all_retirable", "first_created_unit_persistent"}


@dataclass(frozen=True)
class PersistenceSpec:
    """Prospective unit-label authority; no aggregate counts are accepted."""

    kind: str

    def __post_init__(self):
        if self.kind not in _KINDS:
            raise ValueError(f"unknown persistence designation kind: {self.kind!r}")


def spec_all_retirable():
    return PersistenceSpec("all_retirable")


def spec_first_created_unit_persistent():
    return PersistenceSpec("first_created_unit_persistent")


def _readonly(values, dtype=None):
    result = np.asarray(values, dtype=dtype).copy()
    result.setflags(write=False)
    return result


def _partition_created_units(total_created, spec):
    """Count deterministic labels on a stable monotone created-unit ledger."""
    if not isinstance(spec, PersistenceSpec):
        raise TypeError("persistence_spec must be a validated PersistenceSpec")
    total = np.asarray(total_created)
    if total.ndim != 1 or total.size == 0:
        raise ValueError("created-unit ledger must be a nonempty one-dimensional path")
    if not np.issubdtype(total.dtype, np.integer) or np.any(total < 0):
        raise ValueError("created-unit ledger must contain nonnegative integers")
    if np.any(np.diff(total) < 0):
        raise ValueError(
            "persistent labels require a monotone created-unit ledger; a decreasing "
            "reachable-stock projection needs separate removal semantics"
        )
    if spec.kind == "all_retirable":
        persistent = np.zeros(total.shape, dtype=np.int64)
    else:
        # Unit identifiers are creation ordered.  The first identifier is labelled
        # at its creation event and retains that label prospectively.
        persistent = (total > 0).astype(np.int64)
    retirable = total.astype(np.int64, copy=False) - persistent
    if not np.array_equal(retirable + persistent, total):
        raise AssertionError("created-stock partition failed exact conservation")
    return _readonly(retirable, np.int64), _readonly(persistent, np.int64)


@dataclass(frozen=True)
class ExactPersistentResult:
    """Immutable I2 state paths and the downstream earned F2 result."""

    creation_source: ex.ExactGResult
    intensity: ei.ExactIntensityResult
    persistence_spec: PersistenceSpec
    Mret_path: np.ndarray
    Mpers_path: np.ndarray
    nret_retirable_path: np.ndarray
    R_path: np.ndarray
    P_path: np.ndarray
    V_path: np.ndarray
    exact_null_delegated: bool
    finite_closure_t: int

    @property
    def Mtotal_path(self):
        return self.intensity.base.Mtot_path

    @property
    def I_path(self):
        return self.intensity.I_path

    @property
    def h_path(self):
        return self.intensity.h_path

    @property
    def L_path(self):
        return self.intensity.L_path

    @property
    def E_path(self):
        return self.intensity.E_path


def _persistent_base(creation, mret, mpers, alpha, barrier):
    """Earn the I2 gate/hazard base from labelled stock, never from a desired gate."""
    horizon = len(creation.Mtot_path)
    nret_path = np.zeros(horizon, dtype=np.int64)
    r_path = np.zeros(horizon, dtype=np.int64)
    p_path = np.asarray(mpers, dtype=np.int64).copy()
    v_path = np.zeros(horizon, dtype=np.int64)
    gate = np.zeros(horizon, dtype=np.int8)
    hazard = np.zeros(horizon, dtype=float)
    survival = np.zeros(horizon, dtype=float)
    cumulative = np.zeros(horizon, dtype=float)

    n_retired = 0
    survived = 1.0
    total_hazard = 0.0
    first_dead = -1
    hazard_one = -1
    opportunities = 0

    for index in range(horizon):
        retirable_created = int(mret[index])
        if n_retired > retirable_created:
            raise AssertionError("retired retirable stock exceeds created retirable stock")
        available_retirable = retirable_created - n_retired
        available_persistent = int(mpers[index])
        available_total = available_retirable + available_persistent
        nret_path[index] = n_retired
        r_path[index] = available_retirable
        v_path[index] = available_total

        if available_total <= 0:
            if first_dead < 0:
                first_dead = index + 1
            survival[index] = survived
            cumulative[index] = total_hazard
            continue

        gate[index] = 1
        opportunities += 1
        one_trial = one_step_hazard(
            float(creation.C_path[index]), float(creation.Q_path[index]), True,
            barrier, alpha,
        )
        hazard[index] = one_trial
        if one_trial >= 1.0 and hazard_one < 0:
            hazard_one = index + 1
        total_hazard += cumhaz_term(one_trial)
        survived *= 1.0 - one_trial
        survival[index] = survived
        cumulative[index] = total_hazard

        # The baseline operation has no reference to persistent stock.  Once R=0,
        # this update is structurally a no-op even while P>0 keeps the gate open.
        if available_retirable > 0:
            n_retired += 1

    first_persistent_dead = -1
    for step in range(horizon, 0, -1):
        if v_path[step - 1] > 0:
            break
        first_persistent_dead = step

    base = ex.ExactGResult()
    base.logC = creation.logC
    base.C_path = creation.C_path
    base.logQ = creation.logQ
    base.Q_path = creation.Q_path
    base.M_path = creation.M_path
    base.arrivals = creation.arrivals
    base.A_path = creation.A_path
    base.Mtot_path = creation.Mtot_path
    base.nret_path = nret_path
    base.avail_path = v_path
    base.I_path = gate
    base.h_path = hazard
    base.S_path = survival
    base.Lambda_path = cumulative
    base.p_abs = 1.0 - survived
    base.rmst = 1.0 + float(np.sum(survival[:-1]))
    base.Lambda_total = total_hazard
    base.first_dead_t = first_dead
    base.first_persistent_dead_t = first_persistent_dead
    base.hazard_reaches_one_t = hazard_one
    base.n_opportunities = opportunities
    return base, nret_path, r_path, p_path, v_path


def exact_persistent_intensity(
        logC, persistence_spec, intensity_spec, logQ=None, arrivals=None,
        t_horizon=ad.T_HORIZON, m0=ad.M0, kappa=ad.KAPPA,
        alpha=ad.ALPHA, barrier=ex.BARRIER):
    """Evaluate the exact I2 path with no caller-supplied partition or gate fields."""
    if not isinstance(persistence_spec, PersistenceSpec):
        raise TypeError("persistence_spec must be a validated PersistenceSpec")

    if persistence_spec.kind == "all_retirable":
        # Strong null: execute the unchanged inherited E/F route itself.
        intensity = ei.exact_intensity(
            logC, intensity_spec, logQ=logQ, arrivals=arrivals,
            t_horizon=t_horizon, m0=m0, kappa=kappa, alpha=alpha,
            barrier=barrier,
        )
        creation = intensity.base
        mret, mpers = _partition_created_units(creation.Mtot_path, persistence_spec)
        nret = _readonly(creation.nret_path, np.int64)
        r_path = _readonly(creation.avail_path, np.int64)
        p_path = _readonly(np.zeros(t_horizon, dtype=np.int64), np.int64)
        v_path = _readonly(creation.avail_path, np.int64)
        closure = creation.first_persistent_dead_t
        return ExactPersistentResult(
            creation, intensity, persistence_spec, mret, mpers, nret,
            r_path, p_path, v_path, True, closure,
        )

    # E2 remains the unique authority for capability stock, arrivals, and total
    # created units.  Its generic retirement projection is deliberately discarded.
    creation = ex.exact_g_only(
        logC, logQ=logQ, arrivals=arrivals, t_horizon=t_horizon,
        m0=m0, kappa=kappa, alpha=alpha, barrier=barrier,
    )
    mret, mpers = _partition_created_units(creation.Mtot_path, persistence_spec)
    base, nret, r_path, p_path, v_path = _persistent_base(
        creation, mret, mpers, alpha, barrier,
    )
    intensity = ei.aggregate_earned_base(base, intensity_spec)
    return ExactPersistentResult(
        creation, intensity, persistence_spec, mret, mpers,
        _readonly(nret, np.int64), _readonly(r_path, np.int64),
        _readonly(p_path, np.int64), _readonly(v_path, np.int64),
        False, base.first_persistent_dead_t,
    )

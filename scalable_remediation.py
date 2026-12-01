"""M3-J2 deterministic scalable ordinary remediation.

The evaluator changes only the survived-step update of retirable stock.  Unit
capacity delegates M3-I2 exactly.  Larger constant capacity reuses I2's earned
created-unit ledger and immutable partition, then applies ``D=min(R, r)`` after
the current hazard-bearing step on the survival-conditioned path.  Persistent
stock is never an operand of the retirement update.
"""

from dataclasses import dataclass

import numpy as np

import absorption_dynamics as ad
from chain_1d import cumhaz_term
import exact_g as ex
import exposure_intensity as ei
from hazard import one_step_hazard
import persistent_danger as pd


_KINDS = {"one", "constant"}


@dataclass(frozen=True)
class RemediationSpec:
    """Immutable prospective authority for ordinary-remediation capacity."""

    kind: str
    capacity: int = 1

    def __post_init__(self):
        if self.kind not in _KINDS:
            raise ValueError(f"unknown remediation kind: {self.kind!r}")
        if isinstance(self.capacity, bool) or not isinstance(self.capacity, int):
            raise TypeError("capacity must be an integer")
        if self.capacity < 1:
            raise ValueError("ordinary-remediation capacity must be positive")
        if self.kind == "one" and self.capacity != 1:
            raise ValueError("the one-capacity null requires capacity=1")


def spec_one():
    return RemediationSpec("one", 1)


def spec_constant(capacity):
    return RemediationSpec("constant", capacity)


def build_capacity(spec, t_horizon):
    """Compile a validated constant family to exact Python integer capacity."""
    if not isinstance(spec, RemediationSpec):
        raise TypeError("remediation must be a validated RemediationSpec")
    if isinstance(t_horizon, bool) or not isinstance(t_horizon, int):
        raise TypeError("t_horizon must be an integer")
    if t_horizon < 1:
        raise ValueError("t_horizon must be positive")
    return (spec.capacity,) * t_horizon


def derive_actual_retirement(available_retirable, capacity, survived):
    """Earn post-step retirement; an absorbing/non-survived step retires nothing."""
    for name, value in (("available_retirable", available_retirable), ("capacity", capacity)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an integer")
        if value < 0:
            raise ValueError(f"{name} must be nonnegative")
    if not isinstance(survived, (bool, np.bool_)):
        raise TypeError("survived must be boolean")
    return min(available_retirable, capacity) if survived else 0


def _readonly(values, dtype=None):
    result = np.asarray(values, dtype=dtype).copy()
    result.setflags(write=False)
    return result


@dataclass(frozen=True)
class ExactRemediationResult:
    """J2 capacity/retirement fields plus the earned I/F-compatible result."""

    persistent_result: pd.ExactPersistentResult
    remediation_spec: RemediationSpec
    capacity_path: tuple
    actual_retirement_path: np.ndarray
    exact_i2_delegated: bool

    @property
    def intensity(self):
        return self.persistent_result.intensity

    @property
    def Mtotal_path(self):
        return self.persistent_result.Mtotal_path

    @property
    def Mret_path(self):
        return self.persistent_result.Mret_path

    @property
    def Mpers_path(self):
        return self.persistent_result.Mpers_path

    @property
    def nret_retirable_path(self):
        return self.persistent_result.nret_retirable_path

    @property
    def R_path(self):
        return self.persistent_result.R_path

    @property
    def P_path(self):
        return self.persistent_result.P_path

    @property
    def finite_closure_t(self):
        return self.persistent_result.finite_closure_t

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


def _capacity_base(source, capacity_path, alpha, barrier):
    """Earn the survival-conditioned state path for non-unit capacity."""
    creation = source.creation_source
    mret = source.Mret_path
    mpers = source.Mpers_path
    horizon = len(creation.Mtot_path)

    nret_path = np.zeros(horizon, dtype=np.int64)
    r_path = np.zeros(horizon, dtype=np.int64)
    p_path = np.asarray(mpers, dtype=np.int64).copy()
    v_path = np.zeros(horizon, dtype=np.int64)
    gate = np.zeros(horizon, dtype=np.int8)
    hazard = np.zeros(horizon, dtype=float)
    survival = np.zeros(horizon, dtype=float)
    cumulative = np.zeros(horizon, dtype=float)
    actual_retirement = np.zeros(horizon, dtype=np.int64)

    n_retired = 0
    survived_probability = 1.0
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
            survival[index] = survived_probability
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
        survived_probability *= 1.0 - one_trial
        survival[index] = survived_probability
        cumulative[index] = total_hazard

        # This is the transition conditional on survival of the complete current
        # hazard-bearing step.  The exact evaluator enumerates no catastrophe draw;
        # derive_actual_retirement(..., False) is the absorbing-step transition.
        removed = derive_actual_retirement(
            available_retirable, capacity_path[index], True,
        )
        actual_retirement[index] = removed
        n_retired += removed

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
    base.p_abs = 1.0 - survived_probability
    base.rmst = 1.0 + float(np.sum(survival[:-1]))
    base.Lambda_total = total_hazard
    base.first_dead_t = first_dead
    base.first_persistent_dead_t = first_persistent_dead
    base.hazard_reaches_one_t = hazard_one
    base.n_opportunities = opportunities
    return base, nret_path, r_path, p_path, v_path, actual_retirement


def exact_scalable_remediation(
        logC, persistence_spec, remediation_spec, intensity_spec,
        logQ=None, arrivals=None, t_horizon=ad.T_HORIZON, m0=ad.M0,
        kappa=ad.KAPPA, alpha=ad.ALPHA, barrier=ex.BARRIER):
    """Evaluate constant ordinary remediation without caller retirement outcomes."""
    if not isinstance(remediation_spec, RemediationSpec):
        raise TypeError("remediation_spec must be a validated RemediationSpec")
    capacity_path = build_capacity(remediation_spec, t_horizon)

    source = pd.exact_persistent_intensity(
        logC, persistence_spec, intensity_spec, logQ=logQ, arrivals=arrivals,
        t_horizon=t_horizon, m0=m0, kappa=kappa, alpha=alpha,
        barrier=barrier,
    )
    if remediation_spec.capacity == 1:
        # Strong null: retain the exact I2 object and every downstream field.
        actual = tuple(
            derive_actual_retirement(int(value), 1, True)
            for value in source.R_path
        )
        return ExactRemediationResult(
            source, remediation_spec, capacity_path,
            _readonly(actual, np.int64), True,
        )

    base, nret, r_path, p_path, v_path, actual = _capacity_base(
        source, capacity_path, alpha, barrier,
    )
    intensity = ei.aggregate_earned_base(base, intensity_spec)
    remediated = pd.ExactPersistentResult(
        source.creation_source, intensity, persistence_spec,
        source.Mret_path, source.Mpers_path,
        _readonly(nret, np.int64), _readonly(r_path, np.int64),
        _readonly(p_path, np.int64), _readonly(v_path, np.int64),
        False, base.first_persistent_dead_t,
    )
    return ExactRemediationResult(
        remediated, remediation_spec, capacity_path,
        _readonly(actual, np.int64), False,
    )

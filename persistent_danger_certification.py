"""Independent M3-I2 closure and phase certificates from infinite specs only."""

from dataclasses import dataclass
import math

import exposure_intensity as ei
import persistent_danger as pd


@dataclass(frozen=True)
class OriginFixedCreationSpec:
    """Finite labelled stock created at the start of one named origin step."""

    total_created: int
    creation_step: int = 1

    def __post_init__(self):
        for name in ("total_created", "creation_step"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"{name} must be an integer")
        if self.total_created < 1 or self.creation_step < 1:
            raise ValueError("total_created and creation_step must be positive")


def classify_persistent_danger(
        creation_spec, persistence_spec, intensity_spec, alpha, g, q,
        dependence_assumption, load_assumption, regularity_assumption):
    """Earn closure and infinite-hazard verdicts without finite evaluator output."""
    if not isinstance(creation_spec, OriginFixedCreationSpec):
        raise TypeError("creation_spec must be OriginFixedCreationSpec")
    if not isinstance(persistence_spec, pd.PersistenceSpec):
        raise TypeError("persistence_spec must be PersistenceSpec")
    if not isinstance(intensity_spec, ei.IntensitySpec):
        raise TypeError("intensity_spec must be IntensitySpec")
    if dependence_assumption != "independent_trials":
        raise ValueError("I2 minimal certifier requires the locked independence premise")
    if load_assumption != "eventually_positive_bounded":
        raise ValueError("I2 certifier requires eventual positive bounded load authority")
    if regularity_assumption != "origin_fixed_stock_regular_exponential_hazard":
        raise ValueError("unknown I2 regularity premise")

    alpha, g, q = float(alpha), float(g), float(q)
    if not all(math.isfinite(value) for value in (alpha, g, q)) or alpha <= 0.0:
        raise ValueError("alpha, g, q must be finite and alpha positive")
    if intensity_spec.kind not in {"one", "constant"} or intensity_spec.constant < 1:
        raise ValueError("eventually positive bounded certification requires positive bounded load")

    persistent_created = int(
        persistence_spec.kind == "first_created_unit_persistent"
        and creation_spec.total_created > 0
    )
    retirable_created = creation_spec.total_created - persistent_created
    beta = alpha * (q - g)
    eta = ei.exponential_rate(intensity_spec)

    if persistent_created == 0:
        closure_class = "conditional_finite_drain_closure"
        closure_time = creation_spec.creation_step + retirable_created
        infinite_gate = "eventually_closed"
        trial_count = "finite"
        phase = "convergent"
        hazard_phase = "finite_support"
        reason = "finite fully retirable stock drains one unit per survived open step"
        theorem_strength = "exact_conditional_path_theorem"
    else:
        closure_class = "no_finite_closure_under_baseline_retirement"
        closure_time = None
        infinite_gate = "eventually_always_open"
        trial_count = "infinite"
        if beta > eta:
            phase = "convergent"
            hazard_phase = "summable_attenuation"
            reason = "persistent gate and bounded exposure with beta>eta"
        else:
            phase = "divergent"
            hazard_phase = "positive_floor" if beta <= 0.0 else "nonsummable_attenuation"
            reason = "persistent gate and bounded positive exposure with beta<=eta"
        theorem_strength = "exact_closure_plus_regular_asymptotic_phase"

    return {
        "authority_type": "independent_infinite_specification_theorem",
        "total_created": creation_spec.total_created,
        "retirable_created": retirable_created,
        "persistent_created": persistent_created,
        "creation_step": creation_spec.creation_step,
        "closure_class": closure_class,
        "expected_closure_time": closure_time,
        "infinite_gate_verdict": infinite_gate,
        "infinite_trial_count_verdict": trial_count,
        "classification": phase,
        "hazard_phase": hazard_phase,
        "reason": reason,
        "theorem_strength": theorem_strength,
        "beta": beta,
        "eta": eta,
        "dependence_assumption": dependence_assumption,
        "load_assumption": load_assumption,
        "regularity_assumption": regularity_assumption,
        "designation_kind": persistence_spec.kind,
        "intensity_kind": intensity_spec.kind,
    }

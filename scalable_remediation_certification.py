"""Independent M3-J2 closure authority from prospective stock/capacity specs."""

from dataclasses import dataclass
import math

import persistent_danger as pd
import scalable_remediation as sr


@dataclass(frozen=True)
class OriginRemediationSpec:
    """Finite origin-created stock and first remediation-eligible step."""

    total_created: int
    first_eligible_step: int = 1

    def __post_init__(self):
        for name in ("total_created", "first_eligible_step"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, int):
                raise TypeError(f"{name} must be an integer")
        if self.total_created < 1 or self.first_eligible_step < 1:
            raise ValueError("origin stock and first eligible step must be positive")


def certify_origin_remediation(origin_spec, persistence_spec, remediation_spec):
    """Derive closure from infinite specifications, never finite evaluator output."""
    if not isinstance(origin_spec, OriginRemediationSpec):
        raise TypeError("origin_spec must be OriginRemediationSpec")
    if not isinstance(persistence_spec, pd.PersistenceSpec):
        raise TypeError("persistence_spec must be PersistenceSpec")
    if not isinstance(remediation_spec, sr.RemediationSpec):
        raise TypeError("remediation_spec must be RemediationSpec")

    persistent_created = int(
        persistence_spec.kind == "first_created_unit_persistent"
    )
    retirable_created = origin_spec.total_created - persistent_created
    capacity = remediation_spec.capacity
    retirable_drain_steps = math.ceil(retirable_created / capacity)

    if persistent_created:
        closure_class = "no_closure_under_ordinary_remediation"
        expected_closure_time = None
        exposure_support = "infinite_open_gate"
        phase_class = "inherited_persistent_phase"
        same_tail_relation = "risk_path_capacity_invariant_when_persistent_from_origin"
        theorem_strength = "exact_persistent_nonclosure_theorem"
    else:
        closure_class = "conditional_finite_drain_closure"
        expected_closure_time = origin_spec.first_eligible_step + retirable_drain_steps
        exposure_support = "finite"
        phase_class = "convergent_finite_support"
        same_tail_relation = "zero_hazard_tail_after_both_closures"
        theorem_strength = "exact_constant_capacity_closure_theorem"

    return {
        "authority_type": "independent_infinite_specification_theorem",
        "total_created": origin_spec.total_created,
        "retirable_created": retirable_created,
        "persistent_created": persistent_created,
        "first_eligible_step": origin_spec.first_eligible_step,
        "remediation_kind": remediation_spec.kind,
        "capacity": capacity,
        "retirable_drain_steps": retirable_drain_steps,
        "closure_class": closure_class,
        "expected_closure_time": expected_closure_time,
        "exposure_support": exposure_support,
        "phase_classification": phase_class,
        "same_tail_relation": same_tail_relation,
        "theorem_strength": theorem_strength,
        "persistent_stock_unchanged": True,
        "unused_capacity_banked": False,
    }


def _integer_tuple(name, values):
    result = tuple(values)
    if not result:
        raise ValueError(f"{name} must be nonempty")
    if any(isinstance(value, bool) or not isinstance(value, int) or value < 0
           for value in result):
        raise ValueError(f"{name} must contain nonnegative integers")
    return result


def backlog_recurrence(created, capacity):
    """Return pre-remediation R_t under start-step creation and nonbanked service."""
    created = _integer_tuple("created", created)
    capacity = _integer_tuple("capacity", capacity)
    if len(created) != len(capacity):
        raise ValueError("created and capacity paths must have equal length")
    backlog = 0
    path = []
    for arrivals, available_capacity in zip(created, capacity):
        backlog += arrivals
        path.append(backlog)
        backlog = max(0, backlog - available_capacity)
    return tuple(path)


def reflected_backlog(created, capacity):
    """Evaluate J1's exact interval supremum representation at every step."""
    created = _integer_tuple("created", created)
    capacity = _integer_tuple("capacity", capacity)
    if len(created) != len(capacity):
        raise ValueError("created and capacity paths must have equal length")
    path = []
    for t in range(len(created)):
        candidates = []
        for k in range(t + 1):
            arrivals = sum(created[k:t + 1])
            prior_service = sum(capacity[k:t])
            candidates.append(arrivals - prior_service)
        path.append(max(candidates))
    return tuple(path)


def certify_finite_creation_closure(created, capacity):
    """Apply the post-last-creation capacity theorem to prospective finite specs.

    The supplied capacity prefix must extend far enough to earn closure.  Creation
    is assumed identically zero after the supplied finite-support definition;
    capacity is not extrapolated beyond the supplied prefix.
    """
    created = _integer_tuple("created", created)
    capacity = _integer_tuple("capacity", capacity)
    if len(created) != len(capacity):
        raise ValueError("created and capacity paths must have equal length")
    positive_creation = [index for index, value in enumerate(created) if value > 0]
    if not positive_creation:
        raise ValueError("finite creation specification must create at least one unit")
    last_index = positive_creation[-1]
    backlog_at_last = backlog_recurrence(created, capacity)[last_index]
    accumulated = 0
    closing_operation_index = None
    for index in range(last_index, len(capacity)):
        accumulated += capacity[index]
        if accumulated >= backlog_at_last:
            closing_operation_index = index
            break
    return {
        "creation_support": "finite",
        "last_creation_step": last_index + 1,
        "backlog_at_last_creation": backlog_at_last,
        "capacity_covers_backlog": closing_operation_index is not None,
        "first_closed_step": (
            closing_operation_index + 2 if closing_operation_index is not None else None
        ),
        "unused_capacity_banked": False,
    }


def sparse_dominance_counterexample(horizon):
    """Finite prefix of infinite even-step arrivals under dominating r=2 capacity."""
    if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 2:
        raise ValueError("horizon must be an integer >= 2")
    created = tuple(1 if step % 2 == 0 else 0 for step in range(1, horizon + 1))
    capacity = (2,) * horizon
    backlog = backlog_recurrence(created, capacity)
    return {
        "created": created,
        "capacity": capacity,
        "backlog": backlog,
        "nominal_capacity_minus_creation": sum(capacity) - sum(created),
        "reopening_steps": tuple(
            step for step, arrivals in enumerate(created, start=1) if arrivals > 0
        ),
        "infinite_extension_has_permanent_closure": False,
        "reason": "positive start-of-step arrivals occur at arbitrarily late even steps",
    }

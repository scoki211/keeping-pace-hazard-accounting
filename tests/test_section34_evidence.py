"""Focused checks of section 3.4 extraction and manuscript-facing comparisons."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("section34", ROOT / "manuscript_figure_data/extract_section34_evidence.py")
extractor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(extractor)


@pytest.fixture(scope="module")
def rows():
    return extractor.read_csv(ROOT / "manuscript_figure_data/section34_persistence_remediation.csv")


def select(rows, sid):
    return [r for r in rows if r["scenario_id"] == sid]


def test_byte_identical_extraction(tmp_path):
    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    extractor.build(ROOT, a)
    extractor.build(ROOT, b)
    assert a.read_bytes() == b.read_bytes() == (ROOT / "manuscript_figure_data/section34_persistence_remediation.csv").read_bytes()


def test_drafted_values_and_closure(rows):
    endpoints = {r["scenario_id"]: r for r in rows if r["step"] == "80"}
    assert len(rows) == 560 and len(endpoints) == 7
    assert f'{float(endpoints["B_C_persistent_no_safety"]["survival"]):.4f}' == "0.9920"
    assert f'{float(endpoints["D_persistent_safety_growth"]["survival"]):.4f}' == "0.9969"
    slow, fast = endpoints["A_unit_fully_retirable"], endpoints["B_fast_fully_retirable"]
    assert (slow["first_closed_exposure_step"], fast["first_closed_exposure_step"]) == ("13", "4")
    assert f'{float(slow["cumulative_log_hazard"]):.7f}' == "0.0012001"
    assert f'{float(fast["cumulative_log_hazard"]):.7f}' == "0.0003000"
    assert f'{float(slow["survival"]):.6f}' == "0.998801"
    assert f'{float(fast["survival"]):.6f}' == "0.999700"


def test_persistence_matches_stock_not_hazard(rows):
    a, b = (select(rows, sid) for sid in ("B_C_persistent_no_safety", "D_persistent_safety_growth"))
    for field in ("total_created", "retirable_created", "persistent_created", "available_retirable",
                  "available_persistent", "retired_retirable", "gate", "realized_exposure_E"):
        assert [r[field] for r in a] == [r[field] for r in b]
    assert a[0]["encounter_hazard_h"] != b[0]["encounter_hazard_h"]
    assert a[-1]["first_zero_retirable_start_step"] == b[-1]["first_zero_retirable_start_step"] == "12"


def test_qualification_changes_stock_not_risk(rows):
    slow = select(rows, "C_unit_persistent")
    fast = select(rows, extractor.QUAL_ID)
    for field in ("available_persistent", "gate", "realized_exposure_E", "encounter_hazard_h",
                  "step_log_hazard_lambda", "cumulative_log_hazard", "survival"):
        assert [r[field] for r in slow] == [r[field] for r in fast]
    assert max(int(a["available_retirable"]) - int(b["available_retirable"]) for a, b in zip(slow, fast)) == 8
    assert {r["path_status"] for r in fast} == {"frozen_qualification_reconstruction"}
    assert fast[-1]["first_zero_retirable_start_step"] == "4" and fast[-1]["first_closed_exposure_step"] == "-1"


def test_quota_order_is_not_actual_retirement_order(rows):
    slow, fast = (select(rows, sid) for sid in ("A_unit_fully_retirable", "B_fast_fully_retirable"))
    assert int(fast[3]["remediation_quota"]) > int(slow[3]["remediation_quota"])
    assert int(fast[3]["actual_retirement_post_survival"]) == 0 < int(slow[3]["actual_retirement_post_survival"])


def test_failed_authority_writes_nothing(tmp_path):
    output = tmp_path / "manuscript_figure_data/out.csv"
    with pytest.raises(FileNotFoundError):
        extractor.build(tmp_path, output)
    assert not output.exists()

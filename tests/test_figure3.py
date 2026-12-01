"""Figure 3 source, deterministic extraction, and CSV-only rendering checks."""

import ast
import copy
import importlib.util
from pathlib import Path
import xml.etree.ElementTree as ET

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / "manuscript_figure_data" / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder = load("figure3_builder", "build_figure3_data.py")
plotter = load("figure3_plotter", "plot_figure3_phase_path_survival.py")


@pytest.fixture(scope="module")
def data():
    return builder.terminal_rows(ROOT), builder.matched_rows(ROOT)


@pytest.fixture(scope="module")
def plot_data():
    return (plotter.read_csv(ROOT / "manuscript_figure_data/figure3_terminal_survival.csv"),
            plotter.read_csv(ROOT / "manuscript_figure_data/figure3_matched_profiles.csv"))


def test_retained_summaries_and_bounds(data):
    terminal, matched = data
    assert [float(r["terminal_survival"]) for r in terminal] == pytest.approx(
        [0.990779, 0.588838, 8.74045e-34], rel=1e-6)
    for r in terminal:
        assert float(r["terminal_survival_lower"]) <= float(r["terminal_survival"]) <= float(r["terminal_survival_upper"])
    endpoints = [r for r in matched if r["step"] == 400]
    assert [f'{r["absorption_probability"]:.5f}' for r in endpoints] == ["0.14067", "0.14314", "0.14451"]
    assert [f'{r["rmst"]:.2f}' for r in endpoints] == ["382.54", "381.76", "381.37"]
    assert [f'{r["banked_survival"]:.4f}' for r in endpoints] == ["0.0688", "0.0659", "0.0643"]
    assert {r["common_matched_state_step"] for r in matched} == {179}
    assert {r["all_windows_end_step"] for r in matched} == {180}


def test_byte_identical_builds_and_committed_csvs(tmp_path):
    a, b = tmp_path / "first_a.csv", tmp_path / "first_b.csv"
    c, d = tmp_path / "second_a.csv", tmp_path / "second_b.csv"
    builder.build(ROOT, a, b)
    builder.build(ROOT, c, d)
    assert a.read_bytes() == c.read_bytes() == (ROOT / "manuscript_figure_data/figure3_terminal_survival.csv").read_bytes()
    assert b.read_bytes() == d.read_bytes() == (ROOT / "manuscript_figure_data/figure3_matched_profiles.csv").read_bytes()


@pytest.mark.parametrize("fault", ["duplicate_step", "bad_survival", "bad_margin", "nonfinite", "bad_match", "wrong_class"])
def test_plot_rejects_corrupted_csvs(plot_data, fault):
    a, b = copy.deepcopy(plot_data)
    if fault == "duplicate_step":
        b[1]["step"] = b[0]["step"]
    elif fault == "bad_survival":
        b[100]["survival"] = "0.5"
    elif fault == "bad_margin":
        b[100]["relative_safety_margin_delta_Z"] = "0.5"
    elif fault == "nonfinite":
        b[100]["encounter_hazard_h"] = "nan"
    elif fault == "bad_match":
        b[100]["common_matched_state_step"] = "180"
    else:
        a[0]["asymptotic_class"] = "divergent"
    with pytest.raises(ValueError):
        plotter.validate(a, b)


def test_failed_census_writes_nothing(tmp_path, monkeypatch):
    def fail(root):
        raise ValueError("Missing retained authority")
    monkeypatch.setattr(builder, "matched_rows", fail)
    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    with pytest.raises(ValueError, match="Missing retained"):
        builder.build(ROOT, a, b)
    assert not a.exists() and not b.exists()


def test_manifest_rejects_changed_artifact(tmp_path):
    family = tmp_path / "retained"
    family.mkdir()
    (family / "table.csv").write_text("changed")
    (family / "manifest.txt").write_text("0" * 64 + "  table.csv\n")
    with pytest.raises(ValueError, match="hash mismatch"):
        builder.check_manifest(tmp_path, "retained", ["table.csv"])


def test_svg_geometry_editable_text_and_full_paths(tmp_path, plot_data):
    a, b = plot_data
    fig = plotter.make_figure(a, b)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    for ax in fig.axes:
        for artist in [ax.title, ax._left_title, ax.xaxis.label, ax.yaxis.label] + list(ax.texts):
            bounds = artist.get_window_extent(renderer)
            assert bounds.x0 >= 0 and bounds.y0 >= 0
            assert bounds.x1 <= fig.bbox.x1 and bounds.y1 <= fig.bbox.y1
        letter = ax.texts[0].get_window_extent(renderer)
        ylabel = ax.yaxis.label.get_window_extent(renderer)
        assert not letter.overlaps(ylabel)
    for ax in fig.axes[1:]:
        assert [len(line.get_xdata()) for line in ax.lines[:3]] == [400] * 3
        assert all(line.get_marker() == "None" for line in ax.lines[:3])
    for left, right in zip(fig.axes[1].lines[:3], fig.axes[2].lines[:3]):
        assert left.get_color() == right.get_color()
        assert left.get_linestyle() == right.get_linestyle()
    inset = fig.axes[2].child_axes[0]
    assert inset.get_xlim() == (395, 400)
    assert inset.get_ylim() == (0.854, 0.865)
    assert not inset.get_window_extent(renderer).overlaps(fig.axes[2].get_legend().get_window_extent(renderer))
    for main, zoom in zip(fig.axes[2].lines[:3], inset.lines):
        assert list(zoom.get_xdata()) == list(main.get_xdata()[-6:])
        assert list(zoom.get_ydata()) == list(main.get_ydata()[-6:])
        assert zoom.get_color() == main.get_color()
        assert zoom.get_linestyle() == main.get_linestyle()
        assert zoom.get_marker() == "None"
        points = fig.axes[2].transData.transform(list(zip(main.get_xdata(), main.get_ydata())))
        box = inset.get_window_extent(renderer)
        assert not any(box.contains(x, y) for x, y in points)
        for artist in inset.get_xticklabels() + inset.get_yticklabels() + [inset.xaxis.label]:
            box = artist.get_window_extent(renderer)
            assert not any(box.contains(x, y) for x, y in points)
    svg = tmp_path / "figure.svg"
    plotter.save_figure(fig, svg)
    assert all(line == line.rstrip() for line in svg.read_text().splitlines())
    doc = ET.parse(svg)
    ns = {"s": "http://www.w3.org/2000/svg"}
    assert not doc.findall(".//s:image", ns)
    assert doc.findall(".//s:text", ns)
    for panel in "bc":
        for sid in plotter.STYLES:
            group = doc.find(f".//s:g[@id='panel_{panel}_{sid}']", ns)
            paths = group.findall("s:path", ns)
            assert len(paths) == 1
            assert paths[0].attrib["d"].count("L") == 399
    for sid in plotter.STYLES:
        group = doc.find(f".//s:g[@id='panel_c_inset_{sid}']", ns)
        assert len(group.findall("s:path", ns)) == 1
        assert group.find("s:path", ns).attrib["d"].count("L") == 5
    labels = [artist.get_text() for artist in fig.axes[0].texts]
    assert "0.991" in labels and "0.589" in labels and r"$8.74\times 10^{-34}$" in labels
    assert "Analytically convergent cases" in labels
    assert "Matched state" in [artist.get_text() for artist in fig.axes[1].texts]
    plotter.plt.close(fig)


def test_plotter_has_no_model_import_or_execution():
    tree = ast.parse((ROOT / "manuscript_figure_data/plot_figure3_phase_path_survival.py").read_text())
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            imports.append(node.module)
    assert set(imports) <= {"argparse", "csv", "io", "pathlib", "matplotlib", "matplotlib.pyplot", "matplotlib.ticker", "numpy"}
    assert not any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and
                   n.func.id in {"eval", "exec", "__import__"} for n in ast.walk(tree))

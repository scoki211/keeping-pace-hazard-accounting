#!/usr/bin/env python3
"""Generate Figure 1 as a compact, editable SVG.

The output intentionally uses only native SVG primitives. A single arrowhead
marker is reused throughout, and related elements are collected into a few
Inkscape-labelled layers so the figure remains straightforward to edit.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence
from xml.etree import ElementTree as ET


SVG_NS = "http://www.w3.org/2000/svg"
INKSCAPE_NS = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG_NS)
ET.register_namespace("inkscape", INKSCAPE_NS)


def qname(namespace: str, name: str) -> str:
    """Return a namespace-qualified XML name."""

    return f"{{{namespace}}}{name}"


def element(tag: str, parent: ET.Element, **attributes: object) -> ET.Element:
    """Append one SVG element using underscore-to-hyphen attribute names."""

    normalized = {
        key.rstrip("_").replace("_", "-"): str(value)
        for key, value in attributes.items()
        if value is not None
    }
    return ET.SubElement(parent, qname(SVG_NS, tag), normalized)


@dataclass(frozen=True)
class Theme:
    """Centralized visual settings for the figure."""

    background: str = "#FFFFFF"
    ink: str = "#17212B"
    muted_ink: str = "#52606D"
    faint_rule: str = "#D7E0E7"
    driver_fill: str = "#F3F7F8"
    driver_stroke: str = "#3B6F73"
    component_fill: str = "#EDF4F7"
    component_stroke: str = "#4F7487"
    aggregate_fill: str = "#F8E9E5"
    aggregate_stroke: str = "#A64B3E"
    outcome_fill: str = "#EAF0F6"
    outcome_stroke: str = "#36566F"
    timing_fill: str = "#F7F8FA"
    accent: str = "#A64B3E"
    font_family: str = "Arial, Helvetica, sans-serif"


@dataclass(frozen=True)
class BoxSpec:
    """Geometry and content for one rounded information box."""

    box_id: str
    x: float
    y: float
    width: float
    height: float
    title: Sequence[str]
    subtitle: Sequence[str] = ()
    fill: str = "#FFFFFF"
    stroke: str = "#000000"
    title_size: int = 29
    subtitle_size: int = 20
    symbol: str | None = None
    symbol_size: int = 23

    @property
    def left(self) -> tuple[float, float]:
        return self.x, self.y + self.height / 2

    @property
    def right(self) -> tuple[float, float]:
        return self.x + self.width, self.y + self.height / 2


def add_text_lines(
    parent: ET.Element,
    lines: Sequence[str],
    x: float,
    first_y: float,
    *,
    font_size: int,
    line_height: float,
    fill: str,
    weight: int = 400,
    anchor: str = "middle",
    font_style: str | None = None,
    font_family: str | None = None,
) -> ET.Element:
    """Add centered multiline text as one SVG text object."""

    text = element(
        "text",
        parent,
        x=x,
        y=first_y,
        fill=fill,
        font_size=font_size,
        font_weight=weight,
        text_anchor=anchor,
        font_style=font_style,
        font_family=font_family,
    )
    for index, line in enumerate(lines):
        span = element("tspan", text, x=x, dy=0 if index == 0 else line_height)
        span.text = line
    return text


def add_box(parent: ET.Element, spec: BoxSpec, theme: Theme) -> ET.Element:
    """Add one editable rounded box with a title and optional explanation."""

    group = element("g", parent, id=spec.box_id, class_="node")
    element(
        "rect",
        group,
        x=spec.x,
        y=spec.y,
        width=spec.width,
        height=spec.height,
        rx=22,
        fill=spec.fill,
        stroke=spec.stroke,
        stroke_width=3,
    )

    title_line_height = spec.title_size * 1.16
    subtitle_line_height = spec.subtitle_size * 1.28
    title_block_height = max(1, len(spec.title)) * title_line_height
    subtitle_block_height = len(spec.subtitle) * subtitle_line_height
    gap = 18 if spec.subtitle else 0
    symbol_gap = 13 if spec.symbol else 0
    symbol_block_height = spec.symbol_size if spec.symbol else 0
    total_height = (
        title_block_height
        + gap
        + subtitle_block_height
        + symbol_gap
        + symbol_block_height
    )
    title_y = spec.y + (spec.height - total_height) / 2 + spec.title_size

    add_text_lines(
        group,
        spec.title,
        spec.x + spec.width / 2,
        title_y,
        font_size=spec.title_size,
        line_height=title_line_height,
        fill=theme.ink,
        weight=700,
    )
    if spec.subtitle:
        subtitle_y = title_y + title_block_height + gap - spec.title_size * 0.35
        add_text_lines(
            group,
            spec.subtitle,
            spec.x + spec.width / 2,
            subtitle_y,
            font_size=spec.subtitle_size,
            line_height=subtitle_line_height,
            fill=theme.muted_ink,
        )
    if spec.symbol:
        if spec.subtitle:
            preceding_y = subtitle_y + (len(spec.subtitle) - 1) * subtitle_line_height
        else:
            preceding_y = title_y + (len(spec.title) - 1) * title_line_height
        symbol_y = preceding_y + symbol_gap + spec.symbol_size
        add_text_lines(
            group,
            (spec.symbol,),
            spec.x + spec.width / 2,
            symbol_y,
            font_size=spec.symbol_size,
            line_height=spec.symbol_size,
            fill=spec.stroke,
            weight=500,
            font_style="italic",
            font_family="STIX Two Math, Cambria Math, DejaVu Serif, serif",
        )
    return group


def add_arrow(
    parent: ET.Element,
    start: tuple[float, float],
    end: tuple[float, float],
    *,
    path_id: str,
    stroke: str,
    via: Iterable[tuple[float, float]] = (),
    dashed: bool = False,
) -> ET.Element:
    """Add a straight or orthogonal connector using the shared arrowhead."""

    points = [start, *via, end]
    commands = [f"M {points[0][0]:.1f},{points[0][1]:.1f}"]
    commands.extend(f"L {x:.1f},{y:.1f}" for x, y in points[1:])
    return element(
        "path",
        parent,
        id=path_id,
        d=" ".join(commands),
        fill="none",
        stroke=stroke,
        stroke_width=4,
        stroke_linecap="round",
        stroke_linejoin="round",
        stroke_dasharray="12 10" if dashed else None,
        marker_end="url(#arrowhead)",
    )


def add_panel_heading(
    parent: ET.Element,
    letter: str,
    heading: str,
    y: float,
    theme: Theme,
) -> None:
    """Add a manuscript-style panel letter and heading."""

    label = element(
        "text",
        parent,
        x=64,
        y=y,
        fill=theme.ink,
        font_size=35,
        font_weight=700,
    )
    label.text = letter
    title = element(
        "text",
        parent,
        x=112,
        y=y,
        fill=theme.ink,
        font_size=31,
        font_weight=700,
    )
    title.text = heading


def add_defs(root: ET.Element, theme: Theme) -> None:
    """Create the sole reusable graphical asset and shared text styling."""

    defs = element("defs", root)
    style = element("style", defs)
    style.text = (
        f"text {{ font-family: {theme.font_family}; }} "
        "path, rect, line { vector-effect: non-scaling-stroke; }"
    )
    marker = element(
        "marker",
        defs,
        id="arrowhead",
        markerWidth=12,
        markerHeight=12,
        refX=10,
        refY=6,
        orient="auto",
        markerUnits="strokeWidth",
    )
    element("path", marker, d="M 0 0 L 12 6 L 0 12 z", fill=theme.ink)


def add_layer(root: ET.Element, layer_id: str, label: str) -> ET.Element:
    """Add one top-level Inkscape layer."""

    return ET.SubElement(
        root,
        qname(SVG_NS, "g"),
        {
            "id": layer_id,
            qname(INKSCAPE_NS, "groupmode"): "layer",
            qname(INKSCAPE_NS, "label"): label,
        },
    )


def build_figure(output_path: Path) -> None:
    """Build and save the complete two-panel figure."""

    theme = Theme()
    width, height = 1800, 1170
    root = ET.Element(
        qname(SVG_NS, "svg"),
        {
            "width": str(width),
            "height": str(height),
            "viewBox": f"0 0 {width} {height}",
            "role": "img",
            "aria-labelledby": "figure-title figure-description",
        },
    )
    title = element("title", root, id="figure-title")
    title.text = "Causal architecture and within-step ordering of the risk model"
    description = element("desc", root, id="figure-description")
    description.text = (
        "Capability and safety determine danger per encounter; dangerous opportunity "
        "and encounter load determine realized exposure; dependence determines how "
        "encounters combine into aggregate hazard; aggregate hazard accumulates into "
        "survival. A second panel shows that hazard is incurred before remediation."
    )
    add_defs(root, theme)

    background = add_layer(root, "background", "Background")
    element("rect", background, x=0, y=0, width=width, height=height, fill=theme.background)
    element(
        "line",
        background,
        x1=64,
        y1=810,
        x2=1736,
        y2=810,
        stroke=theme.faint_rule,
        stroke_width=3,
    )

    architecture = add_layer(root, "architecture", "A Causal architecture")
    add_panel_heading(architecture, "A", "How risk accumulates", 72, theme)

    capability = BoxSpec(
        "capability-and-safety",
        70,
        125,
        390,
        210,
        ("Capability and safety",),
        ("What can the system do,", "and how safely?"),
        theme.driver_fill,
        theme.driver_stroke,
        symbol="Cₜ, Qₜ",
    )
    opportunity = BoxSpec(
        "opportunity-and-load",
        70,
        365,
        390,
        210,
        ("Dangerous opportunities", "and encounter load"),
        ("Where and how often is", "danger encountered?"),
        theme.driver_fill,
        theme.driver_stroke,
        title_size=27,
        symbol="Rₜ, Pₜ, Lₜ",
    )
    dependence = BoxSpec(
        "dependence",
        70,
        610,
        390,
        160,
        ("Dependence between", "encounters"),
        ("Which failures are shared?",),
        theme.driver_fill,
        theme.driver_stroke,
        title_size=27,
        subtitle_size=19,
        symbol="uₜ",
    )
    encounter_danger = BoxSpec(
        "danger-per-encounter",
        585,
        140,
        330,
        180,
        ("Danger per", "encounter"),
        (),
        theme.component_fill,
        theme.component_stroke,
        symbol="hₜ",
    )
    exposure = BoxSpec(
        "realized-exposure",
        585,
        380,
        330,
        180,
        ("Realized exposure",),
        ("Number of hazardous", "encounters"),
        theme.component_fill,
        theme.component_stroke,
        symbol="Eₜ",
    )
    aggregate = BoxSpec(
        "aggregate-step-hazard",
        1060,
        305,
        330,
        205,
        ("Aggregate", "step hazard"),
        ("Risk incurred during", "the current step"),
        theme.aggregate_fill,
        theme.aggregate_stroke,
        symbol="λₜ",
    )
    outcome = BoxSpec(
        "cumulative-hazard-and-survival",
        1495,
        305,
        250,
        205,
        ("Cumulative", "hazard and", "survival"),
        (),
        theme.outcome_fill,
        theme.outcome_stroke,
        title_size=27,
        symbol="Λₜ, Sₜ",
    )

    for box in (
        capability,
        opportunity,
        dependence,
        encounter_danger,
        exposure,
        aggregate,
        outcome,
    ):
        add_box(architecture, box, theme)

    connectors = element("g", architecture, id="architecture-connectors")
    add_arrow(
        connectors,
        capability.right,
        encounter_danger.left,
        path_id="capability-to-danger",
        stroke=theme.ink,
    )
    add_arrow(
        connectors,
        opportunity.right,
        exposure.left,
        path_id="opportunity-to-exposure",
        stroke=theme.ink,
    )
    add_arrow(
        connectors,
        encounter_danger.right,
        (aggregate.x, aggregate.y + 65),
        path_id="danger-to-aggregate",
        stroke=theme.ink,
        via=((985, encounter_danger.right[1]), (985, aggregate.y + 65)),
    )
    add_arrow(
        connectors,
        exposure.right,
        (aggregate.x, aggregate.y + aggregate.height - 65),
        path_id="exposure-to-aggregate",
        stroke=theme.ink,
        via=((985, exposure.right[1]), (985, aggregate.y + aggregate.height - 65)),
    )
    add_arrow(
        connectors,
        dependence.right,
        (aggregate.x + aggregate.width / 2, aggregate.y + aggregate.height),
        path_id="dependence-to-aggregate",
        stroke=theme.ink,
        via=((1225, dependence.right[1]),),
    )
    add_arrow(
        connectors,
        aggregate.right,
        outcome.left,
        path_id="aggregate-to-survival",
        stroke=theme.ink,
    )

    intervention_note = element("g", architecture, id="intervention-reach-note")
    element(
        "rect",
        intervention_note,
        x=1495,
        y=570,
        width=250,
        height=155,
        rx=18,
        fill="#FBF7EF",
        stroke="#C69A52",
        stroke_width=2.5,
    )
    note_title = element(
        "text",
        intervention_note,
        x=1620,
        y=610,
        fill=theme.ink,
        font_size=22,
        font_weight=700,
        text_anchor="middle",
    )
    note_title.text = "Intervention reach"
    add_text_lines(
        intervention_note,
        ("Risk changes only", "through the component", "an intervention reaches."),
        1620,
        649,
        font_size=20,
        line_height=25,
        fill=theme.muted_ink,
    )

    timing = add_layer(root, "step-order", "B Within step ordering")
    add_panel_heading(timing, "B", "Within-step ordering", 873, theme)

    step_boxes = [
        BoxSpec(
            "state-at-start",
            70,
            925,
            270,
            130,
            ("State at", "step start"),
            (),
            theme.timing_fill,
            theme.component_stroke,
            title_size=25,
            symbol="Xₜ",
        ),
        BoxSpec(
            "exposure-and-hazard",
            405,
            925,
            270,
            130,
            ("Exposure and", "hazard"),
            (),
            theme.aggregate_fill,
            theme.aggregate_stroke,
            title_size=25,
        ),
        BoxSpec(
            "survive-or-absorb",
            740,
            925,
            270,
            130,
            ("Survive or", "absorb"),
            (),
            theme.timing_fill,
            theme.component_stroke,
            title_size=25,
        ),
        BoxSpec(
            "remediation-and-control",
            1075,
            925,
            310,
            130,
            ("Remediation and", "reactive control"),
            (),
            "#FBF7EF",
            "#C69A52",
            title_size=25,
        ),
        BoxSpec(
            "next-step-state",
            1450,
            925,
            295,
            130,
            ("Next-step", "state"),
            (),
            theme.timing_fill,
            theme.component_stroke,
            title_size=25,
            symbol="Xₜ₊₁",
        ),
    ]
    for box in step_boxes:
        add_box(timing, box, theme)

    timing_connectors = element("g", timing, id="step-order-connectors")
    for index, (left, right) in enumerate(zip(step_boxes, step_boxes[1:]), start=1):
        add_arrow(
            timing_connectors,
            left.right,
            right.left,
            path_id=f"step-order-{index}",
            stroke=theme.ink,
        )

    annotation = element(
        "text",
        timing,
        x=895,
        y=1109,
        fill=theme.accent,
        font_size=22,
        font_weight=700,
        text_anchor="middle",
    )
    annotation.text = "Current-step hazard is incurred before same-step remediation."

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tree.write(output_path, encoding="utf-8", xml_declaration=True)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("figure1_causal_architecture.svg"),
        help="Destination SVG path.",
    )
    return parser.parse_args()


def main() -> None:
    """Command-line entry point."""

    args = parse_args()
    build_figure(args.output)


if __name__ == "__main__":
    main()

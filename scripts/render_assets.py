#!/usr/bin/env python3
"""Deterministic pure-Python SVG generator for Project Field Guide.

Generates 39 calm, spacious, XML-validated vector SVGs:
  - 1 cover (assets/cover.svg)
  - 14 deliverable spatial locator strips (assets/strips/1.1.svg .. 5.3.svg)
  - 14 deliverable composition maps (assets/maps/1.1.svg .. 5.3.svg)
  - 10 UML 2.5.1 / systems-analysis diagrams (assets/diagrams/*.svg)
"""

from __future__ import annotations

import html
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT = "Segoe UI, Arial, Helvetica, sans-serif"
MONO = "Consolas, 'Courier New', monospace"

# Calm, muted field-manual palette
STAGE_COLORS = {
    1: ("#2B4C59", "#EDF3F5", "#1C323B"),  # Deep Spruce
    2: ("#3D6B66", "#EDF4F3", "#264743"),  # Muted Sage-Teal
    3: ("#9B6B3B", "#F9F3EC", "#634222"),  # Warm Ochre
    4: ("#4B587C", "#EFF2F8", "#2F3954"),  # Dusty Slate-Indigo
    5: ("#3F6F52", "#EDF5F0", "#264733"),  # Soft Moss
}

INK = "#1E293B"
MUTED = "#52606D"
BORDER = "#D8E2E5"
PANEL = "#F8FAFB"
WHITE = "#FFFFFF"

DELIVERABLES = [
    ("1.1", 1, "Business Case"),
    ("1.2", 1, "Team Charter"),
    ("1.3", 1, "System Request"),
    ("2.1", 2, "Feasibility"),
    ("2.2", 2, "Project Plan"),
    ("3.1", 3, "Use Cases"),
    ("3.2", 3, "Narratives"),
    ("3.3", 3, "Activity"),
    ("4.1", 4, "Class Diagram"),
    ("4.2", 4, "State Machine"),
    ("4.3", 4, "Sequence"),
    ("5.1", 5, "Verify & Impact"),
    ("5.2", 5, "Package & Memo"),
    ("5.3", 5, "Handover"),
]


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def svg_wrap(w: int, h: int, body: str, bg: str = WHITE) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" font-family="{FONT}">\n'
        f'  <rect width="{w}" height="{h}" fill="{bg}" rx="8"/>\n'
        f"{body}\n"
        f"</svg>\n"
    )


def defs_markers(primary: str = "#334155") -> str:
    return f"""  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="{primary}"/>
    </marker>
    <marker id="open-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{primary}" stroke-width="1.6"/>
    </marker>
    <marker id="hollow-tri" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="10" markerHeight="10" orient="auto-start-reverse">
      <path d="M 1 1 L 11 6 L 1 11 z" fill="{WHITE}" stroke="{primary}" stroke-width="1.5"/>
    </marker>
    <marker id="comp-diamond" viewBox="0 0 16 10" refX="1" refY="5" markerWidth="12" markerHeight="8" orient="auto">
      <path d="M 1 5 L 8 1 L 15 5 L 8 9 z" fill="{primary}" stroke="{primary}" stroke-width="1"/>
    </marker>
    <marker id="agg-diamond" viewBox="0 0 16 10" refX="1" refY="5" markerWidth="12" markerHeight="8" orient="auto">
      <path d="M 1 5 L 8 1 L 15 5 L 8 9 z" fill="{WHITE}" stroke="{primary}" stroke-width="1.4"/>
    </marker>
  </defs>"""


def text_lines(
    x: float,
    y: float,
    lines: list[str],
    size: int = 12,
    fill: str = INK,
    anchor: str = "middle",
    weight: str = "normal",
    dy: int = 16,
    font: str = FONT,
) -> str:
    out = []
    start_y = y - (len(lines) - 1) * dy / 2
    for i, line in enumerate(lines):
        out.append(
            f'  <text x="{x}" y="{start_y + i * dy:.1f}" text-anchor="{anchor}" '
            f'font-size="{size}" font-weight="{weight}" font-family="{font}" fill="{fill}">{esc(line)}</text>'
        )
    return "\n".join(out)


def stick_actor(cx: float, top_y: float, label: str, sub: str = "", color: str = INK) -> str:
    parts = [
        f'  <circle cx="{cx}" cy="{top_y + 11}" r="10" fill="{WHITE}" stroke="{color}" stroke-width="1.8"/>',
        f'  <line x1="{cx}" y1="{top_y + 21}" x2="{cx}" y2="{top_y + 46}" stroke="{color}" stroke-width="1.8"/>',
        f'  <line x1="{cx - 14}" y1="{top_y + 31}" x2="{cx + 14}" y2="{top_y + 31}" stroke="{color}" stroke-width="1.8"/>',
        f'  <line x1="{cx}" y1="{top_y + 46}" x2="{cx - 12}" y2="{top_y + 63}" stroke="{color}" stroke-width="1.8"/>',
        f'  <line x1="{cx}" y1="{top_y + 46}" x2="{cx + 12}" y2="{top_y + 63}" stroke="{color}" stroke-width="1.8"/>',
        f'  <text x="{cx}" y="{top_y + 80}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{color}">{esc(label)}</text>',
    ]
    if sub:
        parts.append(
            f'  <text x="{cx}" y="{top_y + 95}" text-anchor="middle" font-size="10.5" fill="{MUTED}">{esc(sub)}</text>'
        )
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# 1. Cover SVG (calm, spacious)
# ---------------------------------------------------------------------------
def build_cover() -> str:
    w, h = 820, 1060
    stages = [
        (1, "STAGE 1 · FRAME THE PROBLEM", "Business Case · Team Charter · System Request"),
        (2, "STAGE 2 · VALIDATE & PLAN", "Feasibility Analysis · Project Plan"),
        (3, "STAGE 3 · MODEL BEHAVIOUR", "Use Case Diagram · Narratives · Activity Diagrams"),
        (4, "STAGE 4 · DESIGN STRUCTURE", "Class Diagram (CRC) · State Machine · Sequence Diagrams"),
        (5, "STAGE 5 · VERIFY & HAND OVER", "Model Alignment & Impact · Package & Memo · Handover"),
    ]
    bars = []
    y0 = 425
    for idx, (st, title, desc) in enumerate(stages):
        main, light, dark = STAGE_COLORS[st]
        y = y0 + idx * 96
        bars.append(
            f'  <rect x="96" y="{y}" width="628" height="76" rx="8" fill="{light}" stroke="{BORDER}" stroke-width="1.4"/>\n'
            f'  <rect x="96" y="{y}" width="10" height="76" rx="3" fill="{main}"/>\n'
            f'  <circle cx="142" cy="{y + 38}" r="16" fill="{main}"/>\n'
            f'  <text x="142" y="{y + 43}" text-anchor="middle" font-size="14" font-weight="700" fill="{WHITE}">{st}</text>\n'
            f'  <text x="176" y="{y + 32}" font-size="14" font-weight="700" fill="{dark}">{esc(title)}</text>\n'
            f'  <text x="176" y="{y + 54}" font-size="12.5" fill="{MUTED}">{esc(desc)}</text>'
        )
        if idx < 4:
            bars.append(
                f'  <line x1="142" y1="{y + 76}" x2="142" y2="{y + 96}" stroke="{BORDER}" stroke-width="2" stroke-dasharray="4 3"/>'
            )

    body = f"""  <rect x="0" y="0" width="{w}" height="{h}" fill="#FAFBFD"/>
  <rect x="0" y="0" width="22" height="{h}" fill="#2B4C59"/>
  <rect x="22" y="0" width="6" height="{h}" fill="#3D6B66"/>
  <text x="96" y="116" font-size="13" font-weight="700" letter-spacing="2.4" fill="#2B4C59">SYSTEMS ANALYSIS &amp; DESIGN</text>
  <text x="96" y="184" font-size="52" font-weight="800" fill="{INK}">Project Field Guide</text>
  <text x="96" y="232" font-size="19" font-weight="400" fill="{MUTED}">A calm, step-by-step manual from operational problem to verified design package.</text>
  <line x1="96" y1="274" x2="724" y2="274" stroke="{BORDER}" stroke-width="1.5"/>
  <rect x="96" y="302" width="628" height="82" rx="8" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.4"/>
  <text x="122" y="336" font-size="13" font-weight="700" fill="#2B4C59">FIVE STAGES · FOURTEEN DELIVERABLES · ONE CONNECTED EXAMPLE</text>
  <text x="122" y="362" font-size="12.5" fill="{MUTED}">Includes plain checklists, copy-ready templates, and the Happy Path Test Centre example.</text>
{chr(10).join(bars)}
  <text x="410" y="966" text-anchor="middle" font-size="13" font-weight="600" fill="{MUTED}">Keep this guide open beside your project workspace — one calm step at a time.</text>"""
    return svg_wrap(w, h, body, bg="#FAFBFD")


# ---------------------------------------------------------------------------
# 2. 14 Minimalist Spatial Locator Strips (1.1 .. 5.3)
# ---------------------------------------------------------------------------
def build_deliverable_strip(active_code: str) -> str:
    w, h = 760, 56
    active_idx = next(i for i, (c, _, _) in enumerate(DELIVERABLES) if c == active_code)
    cell_w = 50
    gap = 3
    x_start = 10
    items = []
    for idx, (code, st, short) in enumerate(DELIVERABLES):
        main, light, dark = STAGE_COLORS[st]
        x = x_start + idx * (cell_w + gap)
        # Draw minimalist page-outline icon (24x28) centered in cell
        px = x + 13
        py = 6
        if idx < active_idx:
            # Completed earlier in the guide: soft stage tint
            fill = light
            stroke = main
            sw = 1.1
            txt_color = dark
            fw = "600"
        elif idx == active_idx:
            # Current deliverable: crisp active stage border & fill accent
            fill = main
            stroke = dark
            sw = 1.8
            txt_color = main
            fw = "800"
        else:
            # Upcoming: quiet light outline
            fill = WHITE
            stroke = "#CBD5E1"
            sw = 1.0
            txt_color = "#64748B"
            fw = "500"

        line_col = WHITE if idx == active_idx else stroke
        items.append(
            f'  <rect x="{px}" y="{py}" width="24" height="28" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
            f'  <line x1="{px + 5}" y1="{py + 8}" x2="{px + 19}" y2="{py + 8}" stroke="{line_col}" stroke-width="1.3"/>\n'
            f'  <line x1="{px + 5}" y1="{py + 14}" x2="{px + 19}" y2="{py + 14}" stroke="{line_col}" stroke-width="1.1"/>\n'
            f'  <line x1="{px + 5}" y1="{py + 20}" x2="{px + 14}" y2="{py + 20}" stroke="{line_col}" stroke-width="1.1"/>\n'
            f'  <text x="{x + cell_w / 2}" y="48" text-anchor="middle" font-size="10" font-weight="{fw}" fill="{txt_color}">{esc(code)}</text>'
        )
    return svg_wrap(w, h, "\n".join(items), bg=WHITE)


# ---------------------------------------------------------------------------
# 3. 14 Composition Maps (1.1 .. 5.3)
# ---------------------------------------------------------------------------
MAPS_SPEC = [
    ("1.1", 1, "Business Case & Scope Boundary", ["Operational Problem & Evidence", "Version 1 Scope Boundary", "Target Outcomes & Baseline", "Response Options Comparison"], ["Interview & Observation Log", "Pending Sponsor Questions"]),
    ("1.2", 1, "Team Charter & Working Agreement", ["Named Roles & Deliverable Owners", "Capability & Availability", "5 Working Rules & Escalation", "Charter Agreement Record"], ["Shared Folder & Tracker Links"]),
    ("1.3", 1, "System Request", ["1. Project Sponsor", "2. Business Need", "3. Business Requirements (F & NF)", "4. Business Value (Tangible/Intangible)", "5. Special Issues & Constraints"], ["Baseline Collection Notes", "External Access Questions"]),
    ("2.1", 2, "Feasibility Analysis", ["1. Knowledge of the Service Process", "2. Technology Capability", "3. Size & Complexity", "4. Compatibility & Access", "5. Organizational Use & Support", "6. Cost, Value, Risks & Decision"], ["Spike & Access Check Notes"]),
    ("2.2", 2, "Project Plan", ["Work Breakdown List (Actions)", "Estimates & Schedule (Dates)", "Dependencies & Review Gates"], ["Decision & Scope-Change Log", "Dated Plan Snapshots"]),
    ("3.1", 3, "Use Case Diagram & Inventory", ["Named System Boundary", "Actors (Human & External Systems)", "Goal-Named Use Cases (UC-xx)", "Include & Extend Relationships"], ["Use Case Inventory Table", "Modelling Coverage Agreement"]),
    ("3.2", 3, "Use Case Narrative", ["Name, Actors, Preconditions & Trigger", "Basic Flow (Normal Sequence)", "Alternative & Exception Flows", "Includes, Postconditions & Notes"], ["Open Business Rules Notes"]),
    ("3.3", 3, "Activity Diagram", ["Actor & System Swimlanes", "Decision Diamonds & [Guards]", "Empty Merge Diamonds & Loops", "Parallel Fork/Join & Object Flows"], ["Narrative-Step Crosswalk"]),
    ("4.1", 4, "Class Diagram (CRC to UML)", ["CRC Cards (Resp., Attrs, Collab.)", "Classes, Visibility & Types", "Associations & Multiplicities", "BookingStatus Enumeration"], ["Candidate Class Notes"]),
    ("4.2", 4, "State Machine Diagram", ["1. Identify the Stateful Object", "2. Identify Legal States", "3. Identify Triggering Events"], ["State-to-Enum Check"]),
    ("4.3", 4, "Sequence Diagram", ["Stick Actors & Object Lifelines", "Ordered Calls & Activation Bars", "alt / opt / loop Frames", "Dashed Return Replies"], ["Ordered Interaction Table"]),
    ("5.1", 5, "Verify Alignment & Impact", ["Model Alignment Check", "Contradiction & Gap Fixes", "Outcome & KPI Trace (Optional SDG)", "Evaluation Owner & Schedule"], ["Open-Item Owner List"]),
    ("5.2", 5, "Package Assembly & Intro Memo", ["Cover Page & Revision Control", "Table of Contents & Captions", "1-Page Introductory Memo"], ["Editable Diagram Sources"]),
    ("5.3", 5, "Final Report & Handover", ["Recipient Access Walkthrough", "Open-Risk & Question Transfer", "Formal Acceptance Sign-Off"], ["Updated Next-Phase Plan"]),
]


def build_map(code: str, stage: int, title: str, sections: list[str], records: list[str]) -> str:
    main, light, dark = STAGE_COLORS[stage]
    w = 760
    left_h = 52 + len(sections) * 32 + 12
    right_h = 52 + len(records) * 36 + 18
    h = max(left_h, right_h) + 28

    boxes_l = []
    for i, sec in enumerate(sections):
        y = 56 + i * 32
        boxes_l.append(
            f'  <rect x="28" y="{y}" width="398" height="25" rx="4" fill="{light}" stroke="{main}" stroke-width="1"/>\n'
            f'  <text x="42" y="{y + 17}" font-size="12" font-weight="600" fill="{dark}">{esc(sec)}</text>'
        )

    boxes_r = []
    for i, rec in enumerate(records):
        y = 56 + i * 36
        boxes_r.append(
            f'  <rect x="464" y="{y}" width="268" height="28" rx="4" fill="{WHITE}" stroke="#94A3B8" stroke-width="1.1" stroke-dasharray="4 3"/>\n'
            f'  <text x="478" y="{y + 18}" font-size="11.5" font-weight="500" fill="{INK}">{esc(rec)}</text>'
        )

    body = f"""  <rect x="14" y="14" width="428" height="{h - 28}" rx="7" fill="{WHITE}" stroke="{main}" stroke-width="1.6"/>
  <rect x="14" y="14" width="428" height="32" rx="7" fill="{main}"/>
  <text x="28" y="35" font-size="13" font-weight="700" fill="{WHITE}">{esc(code)} · {esc(title)}</text>
{chr(10).join(boxes_l)}
  <rect x="452" y="14" width="294" height="{h - 28}" rx="7" fill="{PANEL}" stroke="#CBD5E1" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="466" y="36" font-size="12" font-weight="700" fill="{MUTED}">WORKING NOTES</text>
{chr(10).join(boxes_r)}"""
    return svg_wrap(w, h, body, bg=WHITE)


# ---------------------------------------------------------------------------
# 4. 10 Grounded Happy Path Diagrams
# ---------------------------------------------------------------------------
def build_document_map() -> str:
    w, h = 800, 490
    nodes = [
        (1, 26, 70, 172, 78, "1.3 System Request", ["Business Need & Value", "Functional & NF Reqs"]),
        (3, 224, 70, 172, 78, "3.1 Use Case Diagram", ["5 Use Cases (<= 6)", "Student, Prof, Staff"]),
        (3, 422, 70, 172, 78, "3.2 Narrative", ["Basic, Alt & Exception", "Triggers & Outcomes"]),
        (3, 620, 70, 154, 78, "3.3 Activity Diagram", ["3 Swimlanes", "[roomFree] checks"]),
        (4, 620, 212, 154, 78, "4.1 Class Diagram", ["6 Classes (<= 6)", "From CRC Cards"]),
        (4, 422, 212, 172, 78, "4.2 State Machine", ["Auto-Scheduled ->", "Confirmed / Cancelled"]),
        (4, 224, 212, 172, 78, "4.3 Sequence Diagram", ["Object messages", "1:1 with Class ops"]),
        (5, 26, 212, 172, 78, "5.1 Verify & Impact", ["All models agree", "KPIs & outcomes"]),
    ]
    node_svg = []
    for st, x, y, nw, nh, title, lines in nodes:
        main, light, dark = STAGE_COLORS[st]
        node_svg.append(
            f'  <rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="7" fill="{light}" stroke="{main}" stroke-width="1.6"/>\n'
            f'  <rect x="{x}" y="{y}" width="{nw}" height="24" rx="5" fill="{main}"/>\n'
            f'  <text x="{x + nw/2}" y="{y + 16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{WHITE}">{esc(title)}</text>\n'
            f'{text_lines(x + nw/2, y + 51, lines, size=11, fill=dark, dy=15)}'
        )

    checks = [
        ("1.3 -> 3.1", "Every business requirement maps to a named use case (UC-01 to UC-05)."),
        ("3.1 -> 3.3", "Every Activity swimlane belongs to a declared actor or the system."),
        ("3.2 -> 3.3", "Every Narrative alternative or exception path appears as a guarded branch."),
        ("4.3 -> 4.1", "Every Sequence message calls an operation defined on the receiving class."),
        ("4.2 -> 4.1", "Every TestBooking state matches the BookingStatus list in the Class Diagram."),
        ("4.x -> 5.1", "Every design choice supports an observable outcome in the Business Case."),
    ]
    chk_svg = []
    for i, (pair, desc) in enumerate(checks):
        iy = 334 + i * 24
        chk_svg.append(
            f'  <rect x="26" y="{iy}" width="748" height="21" rx="3" fill="{PANEL if i % 2 == 0 else WHITE}"/>\n'
            f'  <text x="38" y="{iy + 15}" font-size="11" font-weight="700" fill="#2B4C59">{esc(pair)}</text>\n'
            f'  <text x="128" y="{iy + 15}" font-size="11" fill="{INK}">{esc(desc)}</text>'
        )

    arrows = """  <line x1="198" y1="109" x2="222" y2="109" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="396" y1="109" x2="420" y2="109" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="594" y1="109" x2="618" y2="109" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="697" y1="148" x2="697" y2="210" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="620" y1="251" x2="596" y2="251" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="422" y1="251" x2="398" y2="251" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="224" y1="251" x2="200" y2="251" stroke="#334155" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="112" y1="212" x2="112" y2="150" stroke="#3F6F52" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arrow)"/>"""

    body = f"""{defs_markers()}
  <text x="400" y="30" text-anchor="middle" font-size="16" font-weight="700" fill="{INK}">How the Pieces Fit Together</text>
  <text x="400" y="50" text-anchor="middle" font-size="12" fill="{MUTED}">Worked Example: Happy Path Test Centre Automator (≤ 6 Use Cases, ≤ 6 Classes)</text>
{chr(10).join(node_svg)}
{arrows}
  <text x="26" y="322" font-size="12" font-weight="700" fill="{MUTED}">ALIGNMENT CHECKS ACROSS STAGES</text>
{chr(10).join(chk_svg)}"""
    return svg_wrap(w, h, body)


def build_problem_flow() -> str:
    w, h = 760, 280
    body = f"""{defs_markers()}
  <text x="380" y="28" text-anchor="middle" font-size="14.5" font-weight="700" fill="{INK}">Current Friction vs. Happy Path Default</text>
  <rect x="210" y="48" width="340" height="44" rx="7" fill="#EDF3F5" stroke="#2B4C59" stroke-width="1.6"/>
  {text_lines(380, 70, ["Student must remember each test and manually", "trigger an accommodation booking"], size=11.5, fill="#1C323B", weight="600")}
  <line x1="300" y1="92" x2="180" y2="130" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>
  <line x1="460" y1="92" x2="580" y2="130" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>
  <rect x="44" y="132" width="272" height="46" rx="7" fill="{PANEL}" stroke="#64748B" stroke-width="1.4"/>
  {text_lines(180, 155, ["Missed notice or executive-function", "overload blocks booking"], size=11.5, fill=INK)}
  <rect x="444" y="132" width="272" height="46" rx="7" fill="{PANEL}" stroke="#64748B" stroke-width="1.4"/>
  {text_lines(580, 155, ["Professor updates test date without", "syncing Test Centre seats"], size=11.5, fill=INK)}
  <line x1="180" y1="178" x2="310" y2="212" stroke="#9B6B3B" stroke-width="1.6" marker-end="url(#arrow)"/>
  <line x1="580" y1="178" x2="450" y2="212" stroke="#9B6B3B" stroke-width="1.6" marker-end="url(#arrow)"/>
  <rect x="140" y="214" width="480" height="46" rx="7" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(380, 237, ["Result: Eligible students under-use the Test Centre.", "Happy Path flips the default: non-action confirms; opt-out is optional."], size=11.5, fill="#634222", weight="700")}"""
    return svg_wrap(w, h, body)


def build_scope_boundary() -> str:
    w, h = 780, 340
    body = f"""{defs_markers()}
  <text x="390" y="28" text-anchor="middle" font-size="14.5" font-weight="700" fill="{INK}">System Context &amp; Version 1 Scope Boundary</text>
  <rect x="180" y="48" width="420" height="206" rx="9" fill="#EDF3F5" stroke="#2B4C59" stroke-width="2"/>
  <text x="390" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#1C323B">Happy Path Test Centre Automator (v1 In-Scope)</text>
  <rect x="202" y="88" width="182" height="62" rx="6" fill="{WHITE}" stroke="#2B4C59" stroke-width="1.4"/>
  {text_lines(293, 119, ["Nightly DC Connect sync", "& auto-schedule (UC-01)"], size=11.5, fill=INK, weight="600")}
  <rect x="396" y="88" width="182" height="62" rx="6" fill="{WHITE}" stroke="#2B4C59" stroke-width="1.4"/>
  {text_lines(487, 119, ["Opt-out confirm & Prof", "bulk accept (UC-02, UC-03)"], size=11.5, fill=INK, weight="600")}
  <rect x="202" y="166" width="376" height="66" rx="6" fill="{WHITE}" stroke="#2B4C59" stroke-width="1.4"/>
  {text_lines(390, 199, ["Test Centre check-in & seating (UC-04)", "Role-scoped status & accommodation view (UC-05)"], size=11.5, fill=MUTED)}

  <rect x="20" y="74" width="130" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.4"/>
  {text_lines(85, 96, ["Student", "(Opt-out / View)"], size=11.5, weight="700")}
  <rect x="20" y="140" width="130" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.4"/>
  {text_lines(85, 162, ["Professor", "(Bulk / Reschedule)"], size=11.5, weight="700")}
  <rect x="630" y="68" width="130" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.4"/>
  {text_lines(695, 90, ["Test Centre Staff", "(Seating / Check-in)"], size=11.5, weight="700")}
  <rect x="622" y="128" width="144" height="48" rx="6" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="1.4" stroke-dasharray="4 3"/>
  {text_lines(694, 152, ["«system» DC Connect", "(READ tests & rosters)"], size=11, fill="#634222", weight="600")}
  <rect x="622" y="190" width="144" height="48" rx="6" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="1.4" stroke-dasharray="4 3"/>
  {text_lines(694, 214, ["«system» ASC DB", "(Accommodation rules)"], size=11, fill="#634222", weight="600")}

  <line x1="150" y1="96" x2="180" y2="112" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>
  <line x1="150" y1="162" x2="180" y2="132" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>
  <line x1="630" y1="90" x2="600" y2="112" stroke="#334155" stroke-width="1.6" marker-end="url(#arrow)"/>
  <line x1="622" y1="152" x2="600" y2="144" stroke="#9B6B3B" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arrow)"/>
  <line x1="622" y1="214" x2="600" y2="196" stroke="#9B6B3B" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arrow)"/>

  <rect x="180" y="272" width="420" height="48" rx="7" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5 4"/>
  {text_lines(390, 296, ["Out of Scope for v1: Exam grading · Course timetabling", "Medical documentation intake (handled by ASC)"], size=11.5, fill=MUTED)}"""
    return svg_wrap(w, h, body)


def build_wbs() -> str:
    w, h = 780, 300
    body = f"""  <text x="390" y="28" text-anchor="middle" font-size="14.5" font-weight="700" fill="{INK}">Work Breakdown Excerpt (≤ 6 Use Cases, ≤ 6 Classes)</text>
  <rect x="240" y="48" width="300" height="40" rx="6" fill="#3D6B66"/>
  <text x="390" y="73" text-anchor="middle" font-size="12.5" font-weight="700" fill="{WHITE}">Project Definition &amp; Design Package</text>
  <line x1="390" y1="88" x2="390" y2="108" stroke="#475569" stroke-width="1.6"/>
  <line x1="165" y1="108" x2="615" y2="108" stroke="#475569" stroke-width="1.6"/>
  <line x1="165" y1="108" x2="165" y2="126" stroke="#475569" stroke-width="1.6"/>
  <line x1="615" y1="108" x2="615" y2="126" stroke="#475569" stroke-width="1.6"/>

  <rect x="45" y="126" width="240" height="36" rx="6" fill="#EDF4F3" stroke="#3D6B66" stroke-width="1.6"/>
  <text x="165" y="149" text-anchor="middle" font-size="12" font-weight="700" fill="#264743">Stage 3 · Use Cases &amp; Activity</text>
  <rect x="495" y="126" width="240" height="36" rx="6" fill="#EDF4F3" stroke="#3D6B66" stroke-width="1.6"/>
  <text x="615" y="149" text-anchor="middle" font-size="12" font-weight="700" fill="#264743">Stage 4 · Classes, State &amp; Sequence</text>

  <line x1="165" y1="162" x2="165" y2="182" stroke="#475569" stroke-width="1.4"/>
  <line x1="88" y1="182" x2="245" y2="182" stroke="#475569" stroke-width="1.4"/>
  <line x1="88" y1="182" x2="88" y2="198" stroke="#475569" stroke-width="1.4"/>
  <line x1="245" y1="182" x2="245" y2="198" stroke="#475569" stroke-width="1.4"/>

  <rect x="18" y="198" width="142" height="58" rx="6" fill="{WHITE}" stroke="#3D6B66" stroke-width="1.3"/>
  {text_lines(89, 227, ["Write & review", "UC-01..UC-05", "Narratives"], size=11.5, fill=INK)}
  <rect x="174" y="198" width="142" height="58" rx="6" fill="{WHITE}" stroke="#3D6B66" stroke-width="1.3"/>
  {text_lines(245, 227, ["Draw & trace", "UC-03 Activity", "Diagram"], size=11.5, fill=INK)}

  <line x1="615" y1="162" x2="615" y2="182" stroke="#475569" stroke-width="1.4"/>
  <line x1="510" y1="182" x2="696" y2="182" stroke="#475569" stroke-width="1.4"/>
  <line x1="510" y1="182" x2="510" y2="198" stroke="#475569" stroke-width="1.4"/>
  <line x1="696" y1="182" x2="696" y2="198" stroke="#475569" stroke-width="1.4"/>

  <rect x="436" y="198" width="150" height="58" rx="6" fill="{WHITE}" stroke="#3D6B66" stroke-width="1.3"/>
  {text_lines(511, 227, ["Build 6-Class", "Diagram & Booking", "State Machine"], size=11.5, fill=INK)}
  <rect x="602" y="198" width="160" height="58" rx="6" fill="{WHITE}" stroke="#3D6B66" stroke-width="1.3"/>
  {text_lines(682, 227, ["Draw & check", "UC-03 Sequence", "Diagram"], size=11.5, fill=INK)}
  <text x="390" y="284" text-anchor="middle" font-size="11.5" fill="{MUTED}">Lines show parent-to-child ownership; dates and dependencies live in the schedule.</text>"""
    return svg_wrap(w, h, body)


def build_gantt() -> str:
    w, h = 780, 285
    days = ["Mon 04", "Tue 05", "Wed 06", "Thu 07", "Fri 08", "| WE |", "Mon 11", "Tue 12"]
    x0 = 228
    col_w = 66
    grid = []
    for i, d in enumerate(days):
        cx = x0 + i * col_w
        if d == "| WE |":
            grid.append(f'  <rect x="{cx}" y="52" width="{col_w}" height="178" fill="#F1F5F9"/>')
            grid.append(f'  <text x="{cx + col_w/2}" y="46" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">SAT/SUN</text>')
        else:
            grid.append(f'  <line x1="{cx}" y1="52" x2="{cx}" y2="230" stroke="#E2E8F0" stroke-width="1"/>')
            grid.append(f'  <text x="{cx + col_w/2}" y="46" text-anchor="middle" font-size="11" font-weight="600" fill="{MUTED}">{d}</text>')

    tasks = [
        ("3.2 UC-03 Narrative (Analyst)", 0, 2, "#9B6B3B", False),
        ("3.3 UC-03 Activity (Analyst)", 2, 1, "#9B6B3B", False),
        ("4.1–4.2 Class & State (Lead)", 2, 2, "#4B587C", False),
        ("4.3 UC-03 Sequence (Lead)", 4, 1, "#4B587C", False),
        ("5.1 Alignment Review (Team)", 6, 1.5, "#3F6F52", True),
    ]
    bars = []
    for idx, (label, start_col, span, color, milestone) in enumerate(tasks):
        y = 64 + idx * 33
        bx = x0 + start_col * col_w + 4
        bw = span * col_w - 8
        bars.append(f'  <text x="20" y="{y + 17}" font-size="11.5" font-weight="600" fill="{INK}">{esc(label)}</text>')
        bars.append(f'  <rect x="{bx}" y="{y + 2}" width="{bw}" height="22" rx="4" fill="{color}"/>')
        if milestone:
            mx = bx + bw + 12
            bars.append(f'  <polygon points="{mx},{y + 4} {mx + 9},{y + 13} {mx},{y + 22} {mx - 9},{y + 13}" fill="#3F6F52"/>')

    deps = """  <path d="M 356 77 L 364 77 L 364 110 L 366 110" fill="none" stroke="#334155" stroke-width="1.4" marker-end="url(#arrow)"/>
  <path d="M 356 77 L 364 77 L 364 143 L 366 143" fill="none" stroke="#334155" stroke-width="1.4" marker-end="url(#arrow)"/>
  <path d="M 488 143 L 496 143 L 496 176 L 498 176" fill="none" stroke="#334155" stroke-width="1.4" marker-end="url(#arrow)"/>
  <path d="M 554 176 L 620 176 L 620 209 L 626 209" fill="none" stroke="#334155" stroke-width="1.4" marker-end="url(#arrow)"/>"""

    body = f"""{defs_markers()}
  <text x="390" y="24" text-anchor="middle" font-size="14.5" font-weight="700" fill="{INK}">Sample Milestone Schedule (Workdays Only)</text>
{chr(10).join(grid)}
{chr(10).join(bars)}
{deps}
  <text x="390" y="260" text-anchor="middle" font-size="11.5" fill="{MUTED}">Arrows show finish-to-start dependencies; diamond marks Stage 5 review gate.</text>"""
    return svg_wrap(w, h, body)


def build_use_case_diagram() -> str:
    w, h = 800, 480
    body = f"""{defs_markers()}
  <text x="400" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Use Case Diagram · Happy Path Test Centre Automator (5 Use Cases)</text>
  <rect x="196" y="44" width="408" height="396" rx="10" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="2"/>
  <text x="400" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#634222">Happy Path Test Centre Automator</text>

  <!-- 5 Use Cases (<= 6) + 1 included + 1 extended -->
  <ellipse cx="316" cy="108" rx="96" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(316, 108, ["UC-01: Auto-Schedule", "Accommodated Tests"], size=11, weight="700")}

  <ellipse cx="496" cy="108" rx="84" ry="21" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.4"/>
  {text_lines(496, 108, ["Verify Accommodation", "Profile"], size=10.5, weight="600")}

  <ellipse cx="316" cy="176" rx="96" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(316, 176, ["UC-02: Confirm or Opt", "Out of Test Booking"], size=11, weight="700")}

  <ellipse cx="316" cy="252" rx="96" ry="28" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(316, 246, ["UC-03: Update or Bulk-", "Accept Test Details"], size=11, weight="700")}
  <text x="316" y="270" text-anchor="middle" font-size="9.5" fill="#634222">ext. pt: room conflict</text>

  <ellipse cx="504" cy="252" rx="78" ry="22" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.4"/>
  {text_lines(504, 252, ["Resolve Room", "Conflict"], size=10.5, weight="600")}

  <ellipse cx="316" cy="332" rx="96" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(316, 332, ["UC-04: Manage Test", "Check-In & Seating"], size=11, weight="700")}

  <ellipse cx="316" cy="400" rx="96" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(316, 400, ["UC-05: View Status &", "Accommodations"], size=11, weight="700")}

  <!-- Include & Extend -->
  <line x1="412" y1="108" x2="410" y2="108" stroke="#334155" stroke-width="1.4"/>
  <line x1="412" y1="108" x2="412" y2="108" stroke="#334155" stroke-width="1.4"/>
  <path d="M 412 108 L 410 108" stroke="#334155" stroke-width="1.4"/>
  <line x1="412" y1="108" x2="412" y2="108" stroke="#334155"/>
  <line x1="412" y1="108" x2="410" y2="108"/>
  <!-- clean dashed include/extend arrows -->
  <line x1="406" y1="108" x2="410" y2="108" stroke="none"/>
  <path d="M 404 98 Q 410 90 416 98" fill="none" stroke="none"/>
  <line x1="400" y1="120" x2="424" y2="120" stroke="none"/>
  <!-- Let's place Verify at (496, 152) and Resolve at (504, 304) for crisp arrow visibility -->
"""
    # Rebuild cleanly with well-spaced ovals
    body = f"""{defs_markers()}
  <text x="400" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Use Case Diagram · Happy Path Test Centre Automator (5 Use Cases)</text>
  <rect x="192" y="44" width="416" height="402" rx="10" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="2"/>
  <text x="400" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#634222">Happy Path Test Centre Automator</text>

  <ellipse cx="304" cy="110" rx="94" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(304, 110, ["UC-01: Auto-Schedule", "Accommodated Tests"], size=11, weight="700")}

  <ellipse cx="512" cy="138" rx="78" ry="22" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.4"/>
  {text_lines(512, 138, ["Verify Accommodation", "Profile"], size=10.5, weight="600")}

  <ellipse cx="304" cy="180" rx="94" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(304, 180, ["UC-02: Confirm or Opt", "Out of Test Booking"], size=11, weight="700")}

  <ellipse cx="304" cy="256" rx="94" ry="28" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(304, 250, ["UC-03: Update or Bulk-", "Accept Test Details"], size=11, weight="700")}
  <text x="304" y="274" text-anchor="middle" font-size="9.5" fill="#634222">ext. pt: room conflict</text>

  <ellipse cx="512" cy="296" rx="76" ry="22" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.4"/>
  {text_lines(512, 296, ["Resolve Room", "Conflict"], size=10.5, weight="600")}

  <ellipse cx="304" cy="336" rx="94" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(304, 336, ["UC-04: Manage Test", "Check-In & Seating"], size=11, weight="700")}

  <ellipse cx="304" cy="406" rx="94" ry="23" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(304, 406, ["UC-05: View Status &", "Accommodations"], size=11, weight="700")}

  <!-- Include & Extend -->
  <line x1="392" y1="118" x2="438" y2="128" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 3" marker-end="url(#open-arrow)"/>
  <text x="410" y="140" font-size="10" font-weight="600" fill="#634222">«include»</text>
  <line x1="444" y1="284" x2="392" y2="268" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 3" marker-end="url(#open-arrow)"/>
  <text x="414" y="294" font-size="10" font-weight="600" fill="#634222">«extend»</text>

  <!-- Left Actors -->
  {stick_actor(84, 146, "Student", "(UC-02, UC-05)")}
  {stick_actor(84, 280, "Professor", "(UC-03, UC-05)")}

  <!-- Right Actors & External Systems -->
  <rect x="630" y="64" width="144" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.5"/>
  {text_lines(702, 86, ["«system» DC Connect", "(Tests & Rosters)"], size=10.5, weight="700")}
  <rect x="630" y="124" width="144" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.5"/>
  {text_lines(702, 146, ["«system» ASC DB", "(Accommodations)"], size=10.5, weight="700")}
  {stick_actor(702, 260, "Test Centre Staff", "(UC-04)")}

  <!-- Clean Associations -->
  <line x1="110" y1="184" x2="210" y2="180" stroke="#334155" stroke-width="1.6"/>
  <path d="M 110 202 Q 160 320 210 400" fill="none" stroke="#334155" stroke-width="1.6"/>
  <path d="M 110 314 Q 155 270 210 256" fill="none" stroke="#334155" stroke-width="1.6"/>
  <path d="M 110 332 Q 160 385 210 412" fill="none" stroke="#334155" stroke-width="1.6"/>

  <line x1="630" y1="86" x2="398" y2="106" stroke="#334155" stroke-width="1.6"/>
  <line x1="630" y1="146" x2="590" y2="140" stroke="#334155" stroke-width="1.6"/>
  <line x1="676" y1="300" x2="588" y2="296" stroke="#334155" stroke-width="1.6"/>
  <line x1="676" y1="316" x2="398" y2="336" stroke="#334155" stroke-width="1.6"/>

  <text x="400" y="466" text-anchor="middle" font-size="11" fill="{MUTED}">5 core use cases stay well within the ≤ 6 use case boundary; dashed arrows show «include» and «extend».</text>"""
    return svg_wrap(w, h, body)


def build_activity_uc03() -> str:
    w, h = 800, 610
    body = f"""{defs_markers()}
  <text x="400" y="26" text-anchor="middle" font-size="14.5" font-weight="700" fill="{INK}">Activity Diagram · UC-03 Update or Bulk-Accept Test Details</text>
  <rect x="20" y="42" width="246" height="524" fill="#F9F3EC" stroke="#CBD5E1" stroke-width="1.4"/>
  <rect x="266" y="42" width="268" height="524" fill="{WHITE}" stroke="#CBD5E1" stroke-width="1.4"/>
  <rect x="534" y="42" width="246" height="524" fill="#F8FAFB" stroke="#CBD5E1" stroke-width="1.4"/>
  <text x="143" y="64" text-anchor="middle" font-size="12.5" font-weight="700" fill="#634222">Professor &amp; Student</text>
  <text x="400" y="64" text-anchor="middle" font-size="12.5" font-weight="700" fill="#2B4C59">Happy Path System</text>
  <text x="657" y="64" text-anchor="middle" font-size="12.5" font-weight="700" fill="#4B587C">Test Centre Staff</text>
  <line x1="20" y1="74" x2="780" y2="74" stroke="#CBD5E1" stroke-width="1.4"/>

  <circle cx="143" cy="96" r="9.5" fill="{INK}"/>
  <line x1="143" y1="106" x2="143" y2="124" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <rect x="38" y="126" width="210" height="40" rx="12" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.6"/>
  {text_lines(143, 146, ["Update test date or bulk-", "accept class (Professor)"], size=11.5, weight="600")}
  <line x1="248" y1="146" x2="294" y2="146" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <!-- MergeNode before repeated seat check -->
  <polygon points="310,132 324,146 310,160 296,146" fill="{WHITE}" stroke="{INK}" stroke-width="1.6"/>
  <line x1="324" y1="146" x2="344" y2="146" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <rect x="346" y="124" width="168" height="44" rx="12" fill="#EDF3F5" stroke="#2B4C59" stroke-width="1.6"/>
  {text_lines(430, 146, ["Check quiet-room", "capacity for new date"], size=11.5, weight="600")}
  <line x1="430" y1="168" x2="430" y2="192" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <!-- DecisionNode [roomFree] -->
  <polygon points="430,194 454,216 430,238 406,216" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="1.8"/>
  <text x="358" y="210" font-size="11" font-weight="700" fill="#3F6F52">[roomFree]</text>
  <text x="488" y="210" font-size="11" font-weight="700" fill="#9B6B3B">[else]</text>

  <!-- Staff conflict branch -->
  <line x1="454" y1="216" x2="556" y2="216" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <rect x="558" y="194" width="198" height="44" rx="12" fill="#EFF2F8" stroke="#4B587C" stroke-width="1.6"/>
  {text_lines(657, 216, ["Mark Needs Review &", "assign alternate room"], size=11.5, weight="600")}
  <line x1="657" y1="238" x2="657" y2="262" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <polygon points="657,264 679,284 657,304 635,284" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="1.8"/>
  <text x="702" y="274" text-anchor="middle" font-size="10.5" font-weight="700" fill="#9B6B3B">[noRoom]</text>
  <path d="M 657 304 L 657 328 L 310 328 L 310 162" fill="none" stroke="#4B587C" stroke-width="1.5" stroke-dasharray="5 3" marker-end="url(#arrow)"/>
  <text x="580" y="344" font-size="10.5" font-weight="700" fill="#3F6F52">[altFound]</text>
  <line x1="679" y1="284" x2="732" y2="284" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <circle cx="746" cy="284" r="10.5" fill="{WHITE}" stroke="{INK}" stroke-width="1.8"/>
  <line x1="740" y1="278" x2="752" y2="290" stroke="{INK}" stroke-width="1.8"/>
  <line x1="752" y1="278" x2="740" y2="290" stroke="{INK}" stroke-width="1.8"/>
  <text x="746" y="308" text-anchor="middle" font-size="10" fill="{MUTED}">Escalate</text>

  <!-- Confirm branch -->
  <line x1="430" y1="238" x2="430" y2="358" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <rect x="338" y="360" width="184" height="40" rx="12" fill="#EDF5F0" stroke="#3F6F52" stroke-width="1.6"/>
  {text_lines(430, 380, ["Update TestBooking", "status -> Confirmed"], size=11.5, weight="700", fill="#264733")}

  <!-- Object Flow -->
  <rect x="558" y="360" width="166" height="40" rx="0" fill="{WHITE}" stroke="#334155" stroke-width="1.4"/>
  {text_lines(641, 380, ["TestBooking [Confirmed]", "(Object Flow)"], size=11, fill=INK)}
  <line x1="522" y1="380" x2="556" y2="380" stroke="#334155" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>

  <!-- Fork / Join -->
  <line x1="430" y1="400" x2="430" y2="418" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <rect x="310" y="420" width="240" height="5" rx="2" fill="{INK}"/>
  <line x1="340" y1="425" x2="143" y2="452" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <line x1="505" y1="425" x2="657" y2="452" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <rect x="38" y="454" width="210" height="36" rx="12" fill="{WHITE}" stroke="#9B6B3B" stroke-width="1.5"/>
  {text_lines(143, 472, ["Receive updated test notice", "(Student)"], size=11)}
  <rect x="558" y="454" width="198" height="36" rx="12" fill="{WHITE}" stroke="#4B587C" stroke-width="1.5"/>
  {text_lines(657, 472, ["Lock quiet-room seat", "(Test Centre Staff)"], size=11)}

  <line x1="143" y1="490" x2="340" y2="514" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <line x1="657" y1="490" x2="505" y2="514" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <rect x="310" y="516" width="240" height="5" rx="2" fill="{INK}"/>
  <line x1="430" y1="521" x2="430" y2="538" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <circle cx="430" cy="552" r="11" fill="{WHITE}" stroke="{INK}" stroke-width="1.8"/>
  <circle cx="430" cy="552" r="6.5" fill="{INK}"/>
  <text x="400" y="594" text-anchor="middle" font-size="11" fill="{MUTED}">Swimlanes separate responsibilities; the empty diamond merges repeated checks.</text>"""
    return svg_wrap(w, h, body)


def class_box(x: int, y: int, w: int, stereo: str, name: str, attrs: list[str], ops: list[str], color: str, light: str) -> str:
    h_head = 42 if stereo else 28
    h_attr = max(22, len(attrs) * 18 + 10)
    h_op = max(22, len(ops) * 18 + 10)
    total_h = h_head + h_attr + h_op
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{total_h}" rx="4" fill="{WHITE}" stroke="{color}" stroke-width="1.6"/>',
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h_head}" rx="3" fill="{light}" stroke="{color}" stroke-width="1.4"/>',
    ]
    if stereo:
        parts.append(f'  <text x="{x + w/2}" y="{y + 15}" text-anchor="middle" font-size="10.5" fill="{color}">{esc(stereo)}</text>')
        parts.append(f'  <text x="{x + w/2}" y="{y + 32}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INK}">{esc(name)}</text>')
    else:
        parts.append(f'  <text x="{x + w/2}" y="{y + 19}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{INK}">{esc(name)}</text>')

    ay = y + h_head
    parts.append(f'  <line x1="{x}" y1="{ay}" x2="{x + w}" y2="{ay}" stroke="{color}" stroke-width="1.1"/>')
    for i, a in enumerate(attrs):
        parts.append(f'  <text x="{x + 8}" y="{ay + 15 + i * 18}" font-size="10.5" font-family="{MONO}" fill="{INK}">{esc(a)}</text>')

    oy = ay + h_attr
    parts.append(f'  <line x1="{x}" y1="{oy}" x2="{x + w}" y2="{oy}" stroke="{color}" stroke-width="1.1"/>')
    for i, o in enumerate(ops):
        parts.append(f'  <text x="{x + 8}" y="{oy + 15 + i * 18}" font-size="10.5" font-family="{MONO}" fill="{INK}">{esc(o)}</text>')
    return "\n".join(parts)


def build_class_diagram() -> str:
    w, h = 920, 620
    c_d, l_d, _ = STAGE_COLORS[4]
    c_e, l_e, _ = STAGE_COLORS[1]
    c_en, l_en, _ = STAGE_COLORS[3]

    # Exactly 6 domain classes (<= 6) + BookingStatus enum
    c1 = class_box(20, 48, 252, "", "Student", ["- studentId : String", "- name : String", "- autoEnrolled : Boolean"], ["+ optOut() : void", "+ viewBookings() : TestBooking[*]"], c_d, l_d)
    c2 = class_box(20, 232, 252, "", "AccommodationProfile", ["- profileId : String", "- extraTimePct : int", "- quietRoom : Boolean"], ["+ isValid() : Boolean"], c_d, l_d)
    c3 = class_box(312, 48, 284, "", "Professor", ["- profId : String", "- name : String", "- defaultPolicy : String"], ["+ bulkAcceptClass(course : String) : void"], c_d, l_d)
    c4 = class_box(636, 48, 264, "", "CourseTest", ["- testId : String", "- courseCode : String", "- testDate : DateTime"], ["+ syncFromDCConnect() : void", "+ updateTestDate(id, dt) : BookingStatus"], c_e, l_e)
    c5 = class_box(312, 228, 290, "", "TestBooking", ["- bookingId : String", "- status : BookingStatus", "- confirmBy : DateTime"], ["+ autoConfirm() : void", "+ reschedule(dt : DateTime) : BookingStatus", "+ cancel() : void", "+ checkIn() : void", "+ flagNeedsReview() : void"], c_e, l_e)
    c6 = class_box(624, 240, 276, "", "TestCentreRoom", ["- roomId : String", "- capacity : int", "- quietZone : Boolean"], ["+ checkAvailability(dt : DateTime) : Boolean", "+ assignSeat(bookingId : String) : Boolean"], c_e, l_e)
    c_enum = class_box(624, 422, 276, "«enumeration»", "BookingStatus", ["AUTO_SCHEDULED", "CONFIRMED", "NEEDS_REVIEW", "CANCELLED", "COMPLETED"], [], c_en, l_en)

    rels = f"""  <!-- Student *-> AccommodationProfile (Composition) -->
  <line x1="146" y1="184" x2="146" y2="230" stroke="{INK}" stroke-width="1.5" marker-start="url(#comp-diamond)"/>
  <text x="156" y="202" font-size="10.5" font-weight="700" fill="{INK}">1</text>
  <text x="156" y="222" font-size="10.5" font-weight="700" fill="{INK}">0..1</text>
  <!-- Student -> TestBooking -->
  <line x1="272" y1="120" x2="292" y2="120" stroke="none"/>
  <path d="M 272 126 L 292 126 L 292 276 L 310 276" fill="none" stroke="{INK}" stroke-width="1.5"/>
  <text x="278" y="118" font-size="10.5" font-weight="700" fill="{INK}">1</text>
  <text x="296" y="268" font-size="10.5" font-weight="700" fill="{INK}">0..*</text>
  <!-- Professor -> CourseTest -->
  <line x1="596" y1="108" x2="634" y2="108" stroke="{INK}" stroke-width="1.5"/>
  <text x="602" y="100" font-size="10.5" font-weight="700" fill="{INK}">1</text>
  <text x="618" y="100" font-size="10.5" font-weight="700" fill="{INK}">1..*</text>
  <text x="615" y="124" text-anchor="middle" font-size="10" fill="{MUTED}">teaches</text>
  <!-- CourseTest -> TestBooking -->
  <path d="M 750 186 L 750 208 L 486 208 L 486 226" fill="none" stroke="{INK}" stroke-width="1.5"/>
  <text x="758" y="202" font-size="10.5" font-weight="700" fill="{INK}">1</text>
  <text x="496" y="222" font-size="10.5" font-weight="700" fill="{INK}">0..*</text>
  <!-- TestBooking -> TestCentreRoom -->
  <line x1="602" y1="306" x2="622" y2="306" stroke="{INK}" stroke-width="1.5"/>
  <text x="604" y="298" font-size="10.5" font-weight="700" fill="{INK}">0..*</text>
  <text x="605" y="322" font-size="10.5" font-weight="700" fill="{INK}">0..1</text>
  <!-- TestBooking ..> BookingStatus -->
  <path d="M 554 420 L 554 470 L 622 470" fill="none" stroke="#64748B" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>"""

    legend = f"""  <rect x="20" y="422" width="500" height="140" rx="6" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.2"/>
  <text x="36" y="446" font-size="12" font-weight="700" fill="{INK}">UML Class Notation Key</text>
  <text x="36" y="468" font-size="11" fill="{MUTED}">Visibility:  - private   + public   # protected   ~ package</text>
  <text x="36" y="490" font-size="11" fill="{MUTED}">── Association (classes collaborate)    ──▷ Inheritance (is-a)</text>
  <text x="36" y="512" font-size="11" fill="{MUTED}">◇── Aggregation (loose group)         ◆── Composition (owned lifetime)</text>
  <text x="36" y="534" font-size="11" fill="{MUTED}">1, 0..1, 0..*, 1..* Multiplicity (how many objects connect)</text>"""

    body = f"""{defs_markers()}
  <text x="460" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Class Diagram · Happy Path Test Centre Automator (6 Domain Classes)</text>
{c1}
{c2}
{c3}
{c4}
{c5}
{c6}
{c_enum}
{rels}
{legend}
  <text x="460" y="598" text-anchor="middle" font-size="11" fill="{MUTED}">Six plain domain classes derived directly from CRC cards; every Sequence call maps to an operation here.</text>"""
    return svg_wrap(w, h, body)


def build_state_machine() -> str:
    w, h = 780, 360
    main, light, dark = STAGE_COLORS[4]
    body = f"""{defs_markers()}
  <text x="390" y="26" text-anchor="middle" font-size="14.5" font-weight="700" fill="{INK}">State Machine Diagram · TestBooking Lifetime</text>
  <circle cx="42" cy="130" r="9.5" fill="{INK}"/>
  <line x1="52" y1="130" x2="90" y2="130" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>

  <rect x="92" y="106" width="134" height="48" rx="12" fill="{light}" stroke="{main}" stroke-width="1.8"/>
  {text_lines(159, 130, ["Auto-Scheduled"], size=12, weight="700", fill=dark)}

  <line x1="226" y1="130" x2="328" y2="130" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="278" y="106" text-anchor="middle" font-size="10" fill="{MUTED}">autoConfirm() /</text>
  <text x="278" y="119" text-anchor="middle" font-size="10" fill="{MUTED}">bulkAccept()</text>
  <text x="278" y="146" text-anchor="middle" font-size="10" fill="{MUTED}">[deadline passed]</text>

  <rect x="330" y="106" width="132" height="48" rx="12" fill="#EDF5F0" stroke="#3F6F52" stroke-width="1.8"/>
  {text_lines(396, 130, ["Confirmed"], size=12.5, weight="700", fill="#264733")}

  <!-- Self loop on Confirmed -->
  <path d="M 374 106 C 374 68, 418 68, 418 104" fill="none" stroke="#3F6F52" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="396" y="60" text-anchor="middle" font-size="10.5" fill="#264733">reschedule() [roomFree]</text>

  <!-- Confirmed -> Completed -> FinalState -->
  <line x1="462" y1="130" x2="546" y2="130" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="504" y="118" text-anchor="middle" font-size="10.5" fill="{MUTED}">checkIn()</text>
  <rect x="548" y="106" width="122" height="48" rx="12" fill="#EDF5F0" stroke="#3F6F52" stroke-width="1.8"/>
  {text_lines(609, 130, ["Completed"], size=12, weight="700", fill="#264733")}
  <line x1="670" y1="130" x2="710" y2="130" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <circle cx="724" cy="130" r="10.5" fill="{WHITE}" stroke="{INK}" stroke-width="1.8"/>
  <circle cx="724" cy="130" r="6" fill="{INK}"/>

  <!-- Auto-Scheduled -> Needs Review -->
  <path d="M 218 154 L 218 206 L 328 242" fill="none" stroke="#9B6B3B" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="262" y="218" text-anchor="middle" font-size="10" fill="#634222">reschedule() [noRoom]</text>

  <!-- Confirmed <-> Needs Review -->
  <line x1="364" y1="154" x2="364" y2="232" stroke="#9B6B3B" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="282" y="198" text-anchor="middle" font-size="10.5" fill="#634222">reschedule() [noRoom]</text>
  <rect x="330" y="234" width="144" height="48" rx="12" fill="#F9F3EC" stroke="#9B6B3B" stroke-width="1.8"/>
  {text_lines(402, 258, ["Needs Review"], size=12, weight="700", fill="#634222")}
  <line x1="432" y1="234" x2="432" y2="156" stroke="#3F6F52" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="514" y="198" text-anchor="middle" font-size="10.5" fill="#264733">assignSeat() [altFound]</text>

  <!-- Cancel -> Cancelled -> FinalState -->
  <line x1="159" y1="154" x2="159" y2="232" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow)"/>
  <line x1="330" y1="258" x2="226" y2="258" stroke="#64748B" stroke-width="1.5" marker-end="url(#arrow)"/>
  <text x="278" y="248" text-anchor="middle" font-size="10.5" fill="{MUTED}">cancel()</text>
  <text x="122" y="198" text-anchor="middle" font-size="10.5" fill="{MUTED}">cancel()</text>
  <rect x="94" y="234" width="130" height="48" rx="12" fill="#F1F5F9" stroke="#475569" stroke-width="1.6"/>
  {text_lines(159, 258, ["Cancelled"], size=12, weight="700", fill=INK)}
  <line x1="94" y1="258" x2="56" y2="258" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <circle cx="42" cy="258" r="10.5" fill="{WHITE}" stroke="{INK}" stroke-width="1.8"/>
  <circle cx="42" cy="258" r="6" fill="{INK}"/>

  <text x="390" y="330" text-anchor="middle" font-size="11" fill="{MUTED}">Models the TestBooking lifetime from creation (Auto-Scheduled) to completion or opt-out cancellation.</text>"""
    return svg_wrap(w, h, body)


def build_sequence_uc03() -> str:
    w, h = 800, 520
    # Lifelines matching the 6 domain classes (no invented portal/controller classes!)
    lx = [74, 232, 412, 588, 728]
    body = f"""{defs_markers()}
  <text x="400" y="26" text-anchor="middle" font-size="14.5" font-weight="700" fill="{INK}">Sequence Diagram · UC-03 Update or Bulk-Accept Test Details</text>

  {stick_actor(lx[0], 42, "Professor", "")}
  <rect x="{lx[1]-62}" y="56" width="124" height="34" rx="5" fill="#EDF3F5" stroke="#2B4C59" stroke-width="1.6"/>
  {text_lines(lx[1], 73, ["test:CourseTest"], size=11.5, weight="700")}
  <rect x="{lx[2]-62}" y="56" width="124" height="34" rx="5" fill="#EDF3F5" stroke="#2B4C59" stroke-width="1.6"/>
  {text_lines(lx[2], 73, ["bk:TestBooking"], size=11.5, weight="700")}
  <rect x="{lx[3]-70}" y="56" width="140" height="34" rx="5" fill="#EDF3F5" stroke="#2B4C59" stroke-width="1.6"/>
  {text_lines(lx[3], 73, ["room:TestCentreRoom"], size=11.5, weight="700")}
  {stick_actor(lx[4], 42, "Test Centre Staff", "")}

  <line x1="{lx[0]}" y1="132" x2="{lx[0]}" y2="472" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5 4"/>
  <line x1="{lx[1]}" y1="90" x2="{lx[1]}" y2="472" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5 4"/>
  <line x1="{lx[2]}" y1="90" x2="{lx[2]}" y2="472" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5 4"/>
  <line x1="{lx[3]}" y1="90" x2="{lx[3]}" y2="472" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5 4"/>
  <line x1="{lx[4]}" y1="132" x2="{lx[4]}" y2="472" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5 4"/>

  <!-- Activation bars -->
  <rect x="{lx[1]-5}" y="152" width="10" height="292" fill="{WHITE}" stroke="#2B4C59" stroke-width="1.3"/>
  <rect x="{lx[2]-5}" y="182" width="10" height="240" fill="{WHITE}" stroke="#2B4C59" stroke-width="1.3"/>
  <rect x="{lx[3]-5}" y="206" width="10" height="38" fill="{WHITE}" stroke="#2B4C59" stroke-width="1.3"/>
  <rect x="{lx[3]-5}" y="294" width="10" height="34" fill="{WHITE}" stroke="#2B4C59" stroke-width="1.3"/>

  <!-- Messages -->
  <line x1="{lx[0]}" y1="154" x2="{lx[1]-6}" y2="154" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="152" y="147" text-anchor="middle" font-size="10.5" font-weight="600" fill="{INK}">updateTestDate(id, dt)</text>

  <line x1="{lx[1]+5}" y1="184" x2="{lx[2]-6}" y2="184" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="322" y="177" text-anchor="middle" font-size="10.5" font-weight="600" fill="{INK}">reschedule(dt)</text>

  <line x1="{lx[2]+5}" y1="208" x2="{lx[3]-6}" y2="208" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="500" y="201" text-anchor="middle" font-size="10.5" fill="{INK}">checkAvailability(dt)</text>
  <line x1="{lx[3]-5}" y1="240" x2="{lx[2]+6}" y2="240" stroke="#475569" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="500" y="234" text-anchor="middle" font-size="10" fill="{MUTED}">roomFree : Boolean</text>

  <!-- alt Combined Fragment -->
  <rect x="330" y="262" width="446" height="142" fill="none" stroke="#4B587C" stroke-width="1.5"/>
  <polygon points="330,262 374,262 374,276 366,284 330,284" fill="#EFF2F8" stroke="#4B587C" stroke-width="1.5"/>
  <text x="352" y="277" text-anchor="middle" font-size="11" font-weight="700" fill="#4B587C">alt</text>
  <text x="426" y="278" font-size="11" font-weight="700" fill="#3F6F52">[roomFree]</text>

  <line x1="{lx[2]+5}" y1="296" x2="{lx[3]-6}" y2="296" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="500" y="290" text-anchor="middle" font-size="10.5" fill="{INK}">assignSeat(bookingId)</text>
  <line x1="{lx[3]-5}" y1="324" x2="{lx[2]+6}" y2="324" stroke="#475569" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="500" y="318" text-anchor="middle" font-size="10" fill="#264733">Confirmed</text>

  <line x1="330" y1="340" x2="776" y2="340" stroke="#4B587C" stroke-width="1.1" stroke-dasharray="5 4"/>
  <text x="426" y="356" font-size="11" font-weight="700" fill="#9B6B3B">[else]</text>

  <line x1="{lx[2]+5}" y1="382" x2="{lx[4]-2}" y2="382" stroke="#9B6B3B" stroke-width="1.6" marker-end="url(#open-arrow)"/>
  <text x="568" y="376" text-anchor="middle" font-size="10.5" font-weight="600" fill="#634222">flagNeedsReview(bookingId)</text>

  <!-- Replies back -->
  <line x1="{lx[2]-5}" y1="420" x2="{lx[1]+6}" y2="420" stroke="#475569" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="322" y="414" text-anchor="middle" font-size="10" fill="{MUTED}">status : BookingStatus</text>
  <line x1="{lx[1]-5}" y1="442" x2="{lx[0]+2}" y2="442" stroke="#475569" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="152" y="436" text-anchor="middle" font-size="10" fill="{MUTED}">updated : BookingStatus</text>

  <text x="400" y="502" text-anchor="middle" font-size="11" fill="{MUTED}">Every message calls an operation defined on the 6 domain classes in 4.1; open arrow = async notice.</text>"""
    return svg_wrap(w, h, body)


def write_and_validate(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    ET.fromstring(content)


def main() -> None:
    generated: list[Path] = []

    p = ASSETS / "cover.svg"
    write_and_validate(p, build_cover())
    generated.append(p)

    for code, _, _ in DELIVERABLES:
        p = ASSETS / "strips" / f"{code}.svg"
        write_and_validate(p, build_deliverable_strip(code))
        generated.append(p)

    for code, st, title, secs, recs in MAPS_SPEC:
        p = ASSETS / "maps" / f"{code}.svg"
        write_and_validate(p, build_map(code, st, title, secs, recs))
        generated.append(p)

    diagrams = {
        "document-map.svg": build_document_map(),
        "problem-flow.svg": build_problem_flow(),
        "scope-boundary.svg": build_scope_boundary(),
        "wbs-deliverables.svg": build_wbs(),
        "gantt-schedule.svg": build_gantt(),
        "use-case-diagram.svg": build_use_case_diagram(),
        "activity-uc03.svg": build_activity_uc03(),
        "class-diagram.svg": build_class_diagram(),
        "state-machine-booking.svg": build_state_machine(),
        "sequence-uc03.svg": build_sequence_uc03(),
    }
    for fname, content in diagrams.items():
        p = ASSETS / "diagrams" / fname
        write_and_validate(p, content)
        generated.append(p)

    print(f"Generated and XML-validated {len(generated)} SVG assets under {ASSETS}")


if __name__ == "__main__":
    main()

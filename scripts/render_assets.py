#!/usr/bin/env python3
"""Deterministic pure-Python SVG generator for Project Field Guide.

Generates 30 self-contained, overlap-free vector SVGs:
  - 1 cover (assets/cover.svg)
  - 5 stage progress strips (assets/strips/stage-1.svg .. stage-5.svg)
  - 14 deliverable composition maps (assets/maps/1.1.svg .. 5.3.svg)
  - 10 UML 2.5.1 / systems-analysis diagrams (assets/diagrams/*.svg)
"""

from __future__ import annotations

import html
import os
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT = "Segoe UI, Arial, Helvetica, sans-serif"
MONO = "Consolas, 'Courier New', monospace"

STAGE_COLORS = {
    1: ("#1E5B70", "#E6F1F5", "#0F3847"),  # Slate Blue
    2: ("#0F766E", "#E6F4F1", "#094843"),  # Teal
    3: ("#B45309", "#FEF3C7", "#78350F"),  # Amber Ochre
    4: ("#4338CA", "#EEF2FF", "#2E248C"),  # Indigo
    5: ("#15803D", "#DCFCE7", "#0F5328"),  # Emerald
}

STAGE_NAMES = {
    1: "1. Frame",
    2: "2. Validate",
    3: "3. Model",
    4: "4. Design",
    5: "5. Verify",
}

INK = "#0F172A"
MUTED = "#475569"
BORDER = "#CBD5E1"
PANEL = "#F8FAFC"
WHITE = "#FFFFFF"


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


def defs_markers(primary: str = "#1E293B") -> str:
    return f"""  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="{primary}"/>
    </marker>
    <marker id="arrow-muted" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 10 5 L 0 8.5 z" fill="#64748B"/>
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
  </defs>"""


def text_lines(x: float, y: float, lines: list[str], size: int = 12, fill: str = INK,
               anchor: str = "middle", weight: str = "normal", dy: int = 16, font: str = FONT) -> str:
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
        f'  <circle cx="{cx}" cy="{top_y + 12}" r="11" fill="{WHITE}" stroke="{color}" stroke-width="2"/>',
        f'  <line x1="{cx}" y1="{top_y + 23}" x2="{cx}" y2="{top_y + 50}" stroke="{color}" stroke-width="2"/>',
        f'  <line x1="{cx - 16}" y1="{top_y + 33}" x2="{cx + 16}" y2="{top_y + 33}" stroke="{color}" stroke-width="2"/>',
        f'  <line x1="{cx}" y1="{top_y + 50}" x2="{cx - 13}" y2="{top_y + 68}" stroke="{color}" stroke-width="2"/>',
        f'  <line x1="{cx}" y1="{top_y + 50}" x2="{cx + 13}" y2="{top_y + 68}" stroke="{color}" stroke-width="2"/>',
        f'  <text x="{cx}" y="{top_y + 86}" text-anchor="middle" font-size="13" font-weight="700" fill="{color}">{esc(label)}</text>',
    ]
    if sub:
        parts.append(
            f'  <text x="{cx}" y="{top_y + 102}" text-anchor="middle" font-size="11" fill="{MUTED}">{esc(sub)}</text>'
        )
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# 1. Cover SVG
# ---------------------------------------------------------------------------
def build_cover() -> str:
    w, h = 820, 1060
    bars = []
    stage_meta = [
        (1, "STAGE 1 · FRAME THE PROBLEM", "Business Case · Team Charter · System Request & NFRs"),
        (2, "STAGE 2 · VALIDATE & PLAN", "Feasibility & Risk Register · Rolling-Wave Delivery Plan"),
        (3, "STAGE 3 · MODEL BEHAVIOUR", "Use Case Diagram · Narratives · Swimlane Activity Diagrams"),
        (4, "STAGE 4 · DESIGN STRUCTURE", "Domain Class Diagram (BCE) · State Machine · Sequence Diagrams"),
        (5, "STAGE 5 · VERIFY & HAND OVER", "6-Invariant Audit · Impact Trace · Executive Brief & Handover"),
    ]
    y0 = 420
    for idx, (st, title, desc) in enumerate(stage_meta):
        main, light, dark = STAGE_COLORS[st]
        y = y0 + idx * 98
        bars.append(
            f'  <rect x="96" y="{y}" width="628" height="78" rx="10" fill="{light}" stroke="{main}" stroke-width="2"/>\n'
            f'  <rect x="96" y="{y}" width="14" height="78" rx="4" fill="{main}"/>\n'
            f'  <circle cx="144" cy="{y + 39}" r="18" fill="{main}"/>\n'
            f'  <text x="144" y="{y + 44}" text-anchor="middle" font-size="15" font-weight="700" fill="{WHITE}">{st}</text>\n'
            f'  <text x="180" y="{y + 33}" font-size="15" font-weight="700" fill="{dark}">{esc(title)}</text>\n'
            f'  <text x="180" y="{y + 56}" font-size="13" fill="{INK}">{esc(desc)}</text>'
        )
        if idx < 4:
            bars.append(
                f'  <line x1="144" y1="{y + 78}" x2="144" y2="{y + 98}" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="4 3"/>'
            )

    body = f"""  <rect x="0" y="0" width="{w}" height="{h}" fill="#F8FAFC"/>
  <rect x="0" y="0" width="28" height="{h}" fill="#1E5B70"/>
  <rect x="28" y="0" width="8" height="{h}" fill="#0F766E"/>
  <text x="96" y="108" font-size="14" font-weight="700" letter-spacing="2.5" fill="#1E5B70">SYSTEMS ANALYSIS &amp; OBJECT-ORIENTED DESIGN</text>
  <text x="96" y="180" font-size="54" font-weight="800" fill="{INK}">Project Field Guide</text>
  <text x="96" y="230" font-size="22" font-weight="500" fill="{MUTED}">From operational problem to verified design package</text>
  <line x1="96" y1="268" x2="724" y2="268" stroke="#CBD5E1" stroke-width="2"/>
  <rect x="96" y="294" width="628" height="86" rx="10" fill="{WHITE}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="122" y="328" font-size="14" font-weight="700" fill="#1E5B70">ONE GOLDEN THREAD · FIVE CONNECTED STAGES · FOURTEEN DELIVERABLES</text>
  <text x="122" y="355" font-size="12.5" fill="{MUTED}">Copy-ready templates, UML 2.5.1 diagrams, and one unified reference case (BK-2026-0418).</text>
{chr(10).join(bars)}
  <rect x="96" y="934" width="628" height="62" rx="8" fill="#0F172A"/>
  <text x="410" y="970" text-anchor="middle" font-size="14" font-weight="600" fill="{WHITE}">Logical Systems Analysis · Behavioural Modelling · Interaction Design · Handover</text>"""
    return svg_wrap(w, h, body, bg="#F8FAFC")


# ---------------------------------------------------------------------------
# 2. Stage Progress Strips (1..5)
# ---------------------------------------------------------------------------
def build_strip(active_stage: int) -> str:
    w, h = 760, 44
    seg_w = 144
    gap = 8
    parts = []
    for st in range(1, 6):
        main, light, dark = STAGE_COLORS[st]
        x = 4 + (st - 1) * (seg_w + gap)
        if st < active_stage:
            fill, stroke, txt = light, main, dark
            badge = "✓ "
        elif st == active_stage:
            fill, stroke, txt = main, main, WHITE
            badge = "● "
        else:
            fill, stroke, txt = "#F1F5F9", "#CBD5E1", "#64748B"
            badge = ""
        parts.append(
            f'  <rect x="{x}" y="4" width="{seg_w}" height="34" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>\n'
            f'  <text x="{x + seg_w / 2}" y="26" text-anchor="middle" font-size="12.5" font-weight="700" fill="{txt}">{esc(badge + STAGE_NAMES[st])}</text>'
        )
    return svg_wrap(w, h, "\n".join(parts), bg=WHITE)


# ---------------------------------------------------------------------------
# 3. Deliverable Composition Maps (1.1 .. 5.3)
# ---------------------------------------------------------------------------
MAPS_SPEC = [
    ("1.1", 1, "Business Case & Scope Boundary", ["Operational Problem & Evidence", "System Context & Scope Boundary", "Target Outcomes & Baseline Measures", "Response Options Comparison"], ["Interview & Observation Log", "Pending Sponsor Questions"]),
    ("1.2", 1, "Team Charter & Working Agreement", ["Named Roles & Deliverable Owners", "Capability & Availability Matrix", "5-Rule Governance & Escalation", "Charter Sign-Off Record"], ["Shared Workspace & Tracker URLs"]),
    ("1.3", 1, "System Request & Quality Attributes", ["Confirmed Sponsor & Authority", "Business Need Statement", "Functional Capabilities (BR-xx)", "Non-Functional Requirements (NFR-xx)", "Tangible & Intangible Value"], ["Baseline Collection Actions", "External Dependency Register"]),
    ("2.1", 2, "Feasibility & Risk Assessment", ["Process Knowledge & Technology Check", "Compatibility, Access & Privacy/Legal", "Organizational Readiness & Support", "Economic Feasibility Mini-Ledger", "Risk Register & Go/No-Go Recommendation"], ["Proof-of-Concept & Access Tickets"]),
    ("2.2", 2, "Delivery Plan & Schedule", ["Rolling-Wave Work Breakdown (WBS)", "Effort & Duration Schedule (Gantt)", "Review Gates & Milestones"], ["Decision & Scope-Change Log", "Dated Baseline Snapshots"]),
    ("3.1", 3, "Use Case Diagram & Goal Inventory", ["Named System Boundary", "Actors (Human & External Systems)", "Goal-Named Use Cases (UC-xx)", "Include & Extend Relationships"], ["Full Traceability Inventory Table", "Modelling Coverage Agreement"]),
    ("3.2", 3, "Use Case Narratives", ["Header, Actors, Trigger & Preconditions", "Numbered Basic Flow", "Alternative & Exception Flow Tables", "Postconditions & Inline NFR Rules"], ["Open Business Rules Notes"]),
    ("3.3", 3, "Activity Diagrams", ["Actor & System Swimlanes", "Decision Diamonds & [Guards]", "Empty Merge Diamonds & Loops", "Parallel Fork/Join & Object Flows"], ["Narrative-Step Crosswalk List"]),
    ("4.1", 4, "Domain Class Diagram (BCE)", ["Boundary, Control & Entity Classes", "Private Attributes & Public Operations", "Associations, Multiplicities & Arrows", "Enumerations (e.g. BookingStatus)"], ["Candidate Class & GRASP Notes"]),
    ("4.2", 4, "Object State Machine", ["Initial & Legal Lifecycle States", "Guarded Transition Events", "Entry/Exit Actions & Terminal States"], ["State-to-Enum Parity Check"]),
    ("4.3", 4, "Sequence Diagrams", ["Stick Actors & BCE Object Lifelines", "Activation Bars & Sync/Async Arrows", "Combined Fragments (alt / opt / loop)", "Dashed Return Replies"], ["Ordered Interaction Table"]),
    ("5.1", 5, "Cross-Model Audit & Impact Trace", ["6-Invariant Coherence Checklist", "Defect Resolution & Parity Log", "Mechanism-to-Benefit Trace Matrix", "Post-Launch Evaluation Schedule"], ["Open-Item Owner Assignments"]),
    ("5.2", 5, "Package Assembly & Executive Brief", ["Cover Metadata & Revision Control", "Auto-Generated TOC & Figure Index", "1-Page Executive Decision Brief"], ["Editable Diagram Source Bundle"]),
    ("5.3", 5, "Handover & Ownership Transfer", ["Recipient Walkthrough & Access Check", "Open-Risk & Decision Ownership", "Formal Acceptance Sign-Off Record"], ["Updated Next-Phase Plan"]),
]


def build_map(code: str, stage: int, title: str, sections: list[str], records: list[str]) -> str:
    main, light, dark = STAGE_COLORS[stage]
    w = 760
    left_h = 54 + len(sections) * 34 + 14
    right_h = 54 + len(records) * 38 + 20
    h = max(left_h, right_h) + 32

    boxes_l = []
    for i, sec in enumerate(sections):
        y = 58 + i * 34
        boxes_l.append(
            f'  <rect x="30" y="{y}" width="396" height="27" rx="5" fill="{light}" stroke="{main}" stroke-width="1.2"/>\n'
            f'  <text x="44" y="{y + 18}" font-size="12.5" font-weight="600" fill="{dark}">{i + 1}. {esc(sec)}</text>'
        )

    boxes_r = []
    for i, rec in enumerate(records):
        y = 58 + i * 38
        boxes_r.append(
            f'  <rect x="466" y="{y}" width="264" height="30" rx="5" fill="{WHITE}" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4 3"/>\n'
            f'  <text x="480" y="{y + 19}" font-size="12" font-weight="500" fill="{INK}">{esc(rec)}</text>'
        )

    body = f"""  <rect x="14" y="14" width="428" height="{h - 28}" rx="8" fill="{WHITE}" stroke="{main}" stroke-width="2"/>
  <rect x="14" y="14" width="428" height="34" rx="8" fill="{main}"/>
  <text x="30" y="36" font-size="13.5" font-weight="700" fill="{WHITE}">{esc(code)} · {esc(title)}</text>
{chr(10).join(boxes_l)}
  <rect x="452" y="14" width="294" height="{h - 28}" rx="8" fill="{PANEL}" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="468" y="38" font-size="12.5" font-weight="700" fill="{MUTED}">COMPANION WORKING RECORDS</text>
{chr(10).join(boxes_r)}"""
    return svg_wrap(w, h, body, bg=WHITE)


# ---------------------------------------------------------------------------
# 4. Technical Diagrams (10 SVGs)
# ---------------------------------------------------------------------------
def build_golden_thread() -> str:
    w, h = 820, 560
    nodes = [
        (1, 30, 74, 170, 82, "1.3 System Request", ["BR-02: Revise booking", "NFR-01: Privacy mask"]),
        (3, 232, 74, 170, 82, "3.1 Use Case Diagram", ["UC-02: Revise booking", "Actors: Instructor, Coord."]),
        (3, 434, 74, 170, 82, "3.2 Narrative", ["BF-1..5, AF-1, EF-1", "Guard & status rules"]),
        (3, 636, 74, 154, 82, "3.3 Activity", ["3 Swimlanes", "[slotAvailable]"]),
        (4, 636, 230, 154, 82, "4.1 Class (BCE)", ["Booking.reviseDate()", "BookingStatus enum"]),
        (4, 434, 230, 170, 82, "4.2 State Machine", ["CONFIRMED ->", "REVISION_REQUIRED"]),
        (4, 232, 230, 170, 82, "4.3 Sequence", ["ctrl -> bk.reviseDate()", "alt [slotAvailable]"]),
        (5, 30, 230, 170, 82, "5.1 Benefit Trace", ["Single bookingId", "Zero split emails"]),
    ]
    node_svg = []
    for st, x, y, nw, nh, title, lines in nodes:
        main, light, dark = STAGE_COLORS[st]
        node_svg.append(
            f'  <rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="8" fill="{light}" stroke="{main}" stroke-width="2"/>\n'
            f'  <rect x="{x}" y="{y}" width="{nw}" height="26" rx="6" fill="{main}"/>\n'
            f'  <text x="{x + nw/2}" y="{y + 18}" text-anchor="middle" font-size="12" font-weight="700" fill="{WHITE}">{esc(title)}</text>\n'
            f'{text_lines(x + nw/2, y + 54, lines, size=11.5, fill=dark, dy=16)}'
        )

    invariants = [
        ("Invariant 1", "1.3 ↔ 3.1", "Every funded capability (BR-02) maps to at least one named use case (UC-02)."),
        ("Invariant 2", "3.1 ↔ 3.3", "Every Activity swimlane belongs to a declared actor or the system boundary."),
        ("Invariant 3", "3.2 ↔ 3.3", "Every Narrative Alternative/Exception flow matches a guarded Activity branch."),
        ("Invariant 4", "4.3 ↔ 4.1", "Every Sequence call arrow maps 1:1 to a public operation on the receiving class."),
        ("Invariant 5", "4.2 ↔ 4.1/4.3", "Every status change uses a legal BookingStatus enum state and guarded transition."),
        ("Invariant 6", "4.x ↔ 1.1/5.1", "Every core design mechanism traces forward to an observable operational benefit."),
    ]
    inv_svg = []
    for i, (k, link, desc) in enumerate(invariants):
        iy = 368 + i * 28
        inv_svg.append(
            f'  <rect x="30" y="{iy}" width="760" height="23" rx="4" fill="{PANEL if i % 2 == 0 else WHITE}"/>\n'
            f'  <text x="42" y="{iy + 16}" font-size="11.5" font-weight="700" fill="#1E5B70">{esc(k)}</text>\n'
            f'  <text x="122" y="{iy + 16}" font-size="11.5" font-weight="700" fill="{INK}">{esc(link)}</text>\n'
            f'  <text x="215" y="{iy + 16}" font-size="11.5" fill="{MUTED}">{esc(desc)}</text>'
        )

    arrows = """  <line x1="200" y1="115" x2="230" y2="115" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="402" y1="115" x2="432" y2="115" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="604" y1="115" x2="634" y2="115" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="713" y1="156" x2="713" y2="228" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="636" y1="271" x2="606" y2="271" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="434" y1="271" x2="404" y2="271" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="232" y1="271" x2="202" y2="271" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="115" y1="230" x2="115" y2="158" stroke="#15803D" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#arrow)"/>"""

    body = f"""{defs_markers()}
  <text x="410" y="34" text-anchor="middle" font-size="18" font-weight="800" fill="{INK}">The Golden Thread: 6 Mechanical Invariants</text>
  <text x="410" y="54" text-anchor="middle" font-size="12.5" fill="{MUTED}">Reference Thread: BK-2026-0418 · Maya Lin · BIO-204 · UC-02 Revise a booking on date change</text>
{chr(10).join(node_svg)}
{arrows}
  <text x="30" y="354" font-size="13" font-weight="700" fill="{INK}">CROSS-MODEL VERIFICATION LOCKS</text>
{chr(10).join(inv_svg)}"""
    return svg_wrap(w, h, body)


def build_problem_flow() -> str:
    w, h = 760, 290
    body = f"""{defs_markers()}
  <text x="380" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Current-State Operational Bottleneck (BIO-204 Date Change)</text>
  <rect x="240" y="48" width="280" height="46" rx="8" fill="#E6F1F5" stroke="#1E5B70" stroke-width="2"/>
  {text_lines(380, 71, ["Instructor moves BIO-204 exam date", "(2026-10-18 -> 2026-10-21)"], size=12, fill="#0F3847", weight="600")}
  <line x1="320" y1="94" x2="180" y2="136" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="440" y1="94" x2="580" y2="136" stroke="#1E293B" stroke-width="2" marker-end="url(#arrow)"/>
  <rect x="40" y="138" width="280" height="48" rx="8" fill="{PANEL}" stroke="#64748B" stroke-width="1.6"/>
  {text_lines(180, 162, ["Email sent to Student (Maya Lin)", "Original booking BK-2026-0418 unchanged"], size=12, fill=INK)}
  <rect x="440" y="138" width="280" height="48" rx="8" fill="{PANEL}" stroke="#64748B" stroke-width="1.6"/>
  {text_lines(580, 162, ["Separate notice to Test Centre Coordinator", "Quiet-room capacity unverified"], size=12, fill=INK)}
  <line x1="180" y1="186" x2="320" y2="220" stroke="#B45309" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="580" y1="186" x2="440" y2="220" stroke="#B45309" stroke-width="2" marker-end="url(#arrow)"/>
  <rect x="165" y="222" width="430" height="48" rx="8" fill="#FEF3C7" stroke="#B45309" stroke-width="2"/>
  {text_lines(380, 246, ["Conflicting records & manual follow-up", "Result: 3-5 day delay & risk of missed accommodation"], size=12.5, fill="#78350F", weight="700")}"""
    return svg_wrap(w, h, body)


def build_scope_boundary() -> str:
    w, h = 780, 340
    body = f"""{defs_markers()}
  <text x="390" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">System Context &amp; Version 1 Scope Boundary</text>
  <rect x="180" y="48" width="420" height="206" rx="10" fill="#E6F1F5" stroke="#1E5B70" stroke-width="2.2"/>
  <text x="390" y="72" text-anchor="middle" font-size="13.5" font-weight="700" fill="#0F3847">Accommodated Exam Booking System (v1 In-Scope)</text>
  <rect x="206" y="88" width="176" height="66" rx="7" fill="{WHITE}" stroke="#1E5B70" stroke-width="1.5"/>
  {text_lines(294, 121, ["UC-01: Submit booking", "request (BK-2026-0418)"], size=12, fill=INK, weight="600")}
  <rect x="398" y="88" width="176" height="66" rx="7" fill="{WHITE}" stroke="#1E5B70" stroke-width="1.5"/>
  {text_lines(486, 121, ["UC-02: Revise booking", "on date change"], size=12, fill=INK, weight="600")}
  <rect x="206" y="170" width="368" height="64" rx="7" fill="{WHITE}" stroke="#1E5B70" stroke-width="1.5"/>
  {text_lines(390, 202, ["Shared status ledger · Quiet-room & time-extension checks", "Role-scoped accommodation privacy masking"], size=11.5, fill=MUTED)}

  <rect x="20" y="72" width="130" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.5"/>
  {text_lines(85, 94, ["Student", "(Maya Lin)"], size=12, weight="700")}
  <rect x="20" y="138" width="130" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.5"/>
  {text_lines(85, 160, ["Instructor", "(BIO-204)"], size=12, weight="700")}
  <rect x="630" y="72" width="130" height="44" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.5"/>
  {text_lines(695, 94, ["Coordinator", "(Test Centre)"], size=12, weight="700")}
  <rect x="622" y="142" width="144" height="58" rx="6" fill="#FEF3C7" stroke="#B45309" stroke-width="1.5" stroke-dasharray="4 3"/>
  {text_lines(694, 171, ["«system»", "Academic Calendar", "Service"], size=11.5, fill="#78350F", weight="600")}

  <line x1="150" y1="94" x2="180" y2="112" stroke="#1E293B" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="150" y1="160" x2="180" y2="132" stroke="#1E293B" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="630" y1="94" x2="600" y2="112" stroke="#1E293B" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="622" y1="171" x2="600" y2="148" stroke="#B45309" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arrow)"/>

  <rect x="180" y="272" width="420" height="48" rx="8" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5 4"/>
  {text_lines(390, 296, ["Out of Scope for v1: Exam grading · Course timetabling · Student registration", "Medical documentation intake (handled by Accessibility Office)"], size=11.5, fill=MUTED)}"""
    return svg_wrap(w, h, body)


def build_wbs() -> str:
    w, h = 780, 310
    body = f"""  <text x="390" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Rolling-Wave Work Breakdown (Stage 3–4 Expansion Excerpt)</text>
  <rect x="240" y="48" width="300" height="42" rx="7" fill="#0F766E"/>
  <text x="390" y="74" text-anchor="middle" font-size="13" font-weight="700" fill="{WHITE}">Project Definition &amp; Design Package</text>
  <line x1="390" y1="90" x2="390" y2="110" stroke="#475569" stroke-width="1.8"/>
  <line x1="165" y1="110" x2="615" y2="110" stroke="#475569" stroke-width="1.8"/>
  <line x1="165" y1="110" x2="165" y2="128" stroke="#475569" stroke-width="1.8"/>
  <line x1="615" y1="110" x2="615" y2="128" stroke="#475569" stroke-width="1.8"/>

  <rect x="45" y="128" width="240" height="38" rx="6" fill="#E6F4F1" stroke="#0F766E" stroke-width="1.8"/>
  <text x="165" y="152" text-anchor="middle" font-size="12.5" font-weight="700" fill="#094843">3.2–3.3 Behaviour Models</text>
  <rect x="495" y="128" width="240" height="38" rx="6" fill="#E6F4F1" stroke="#0F766E" stroke-width="1.8"/>
  <text x="615" y="152" text-anchor="middle" font-size="12.5" font-weight="700" fill="#094843">4.1–4.3 Structure &amp; Sequence</text>

  <line x1="165" y1="166" x2="165" y2="186" stroke="#475569" stroke-width="1.5"/>
  <line x1="88" y1="186" x2="245" y2="186" stroke="#475569" stroke-width="1.5"/>
  <line x1="88" y1="186" x2="88" y2="202" stroke="#475569" stroke-width="1.5"/>
  <line x1="245" y1="186" x2="245" y2="202" stroke="#475569" stroke-width="1.5"/>

  <rect x="18" y="202" width="142" height="62" rx="6" fill="{WHITE}" stroke="#0F766E" stroke-width="1.4"/>
  {text_lines(89, 233, ["Write & review", "UC-01 Narrative", "& Activity"], size=11.5, fill=INK)}
  <rect x="174" y="202" width="142" height="62" rx="6" fill="{WHITE}" stroke="#0F766E" stroke-width="1.4"/>
  {text_lines(245, 233, ["Write & review", "UC-02 Narrative", "& Activity"], size=11.5, fill=INK)}

  <line x1="615" y1="166" x2="615" y2="186" stroke="#475569" stroke-width="1.5"/>
  <line x1="510" y1="186" x2="696" y2="186" stroke="#475569" stroke-width="1.5"/>
  <line x1="510" y1="186" x2="510" y2="202" stroke="#475569" stroke-width="1.5"/>
  <line x1="696" y1="186" x2="696" y2="202" stroke="#475569" stroke-width="1.5"/>

  <rect x="436" y="202" width="150" height="62" rx="6" fill="{WHITE}" stroke="#0F766E" stroke-width="1.4"/>
  {text_lines(511, 233, ["Build BCE Class", "Diagram & Booking", "State Machine"], size=11.5, fill=INK)}
  <rect x="602" y="202" width="160" height="62" rx="6" fill="{WHITE}" stroke="#0F766E" stroke-width="1.4"/>
  {text_lines(682, 233, ["Draw & verify", "UC-01 & UC-02", "Sequence Diagrams"], size=11.5, fill=INK)}
  <text x="390" y="292" text-anchor="middle" font-size="11.5" fill="{MUTED}">Lines denote decomposition (belongs to); execution order and dependencies live in the schedule (2.2).</text>"""
    return svg_wrap(w, h, body)


def build_gantt() -> str:
    w, h = 780, 295
    days = ["Mon 04", "Tue 05", "Wed 06", "Thu 07", "Fri 08", "| WE |", "Mon 11", "Tue 12"]
    x0 = 228
    col_w = 66
    grid = []
    for i, d in enumerate(days):
        cx = x0 + i * col_w
        if d == "| WE |":
            grid.append(f'  <rect x="{cx}" y="52" width="{col_w}" height="186" fill="#F1F5F9"/>')
            grid.append(f'  <text x="{cx + col_w/2}" y="46" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">SAT/SUN</text>')
        else:
            grid.append(f'  <line x1="{cx}" y1="52" x2="{cx}" y2="238" stroke="#E2E8F0" stroke-width="1"/>')
            grid.append(f'  <text x="{cx + col_w/2}" y="46" text-anchor="middle" font-size="11" font-weight="600" fill="{MUTED}">{d}</text>')

    tasks = [
        ("3.2 UC-02 Narrative (Analyst A)", 0, 2, "#B45309", False),
        ("3.3 UC-02 Activity (Analyst A)", 2, 1, "#B45309", False),
        ("4.1–4.2 Class &amp; State (Analyst B)", 2, 2, "#4338CA", False),
        ("4.3 UC-02 Sequence (Analyst B)", 4, 1, "#4338CA", False),
        ("5.1 Cross-Model Gate (Lead)", 6, 1.5, "#15803D", True),
    ]
    bars = []
    for idx, (label, start_col, span, color, milestone) in enumerate(tasks):
        y = 66 + idx * 34
        bx = x0 + start_col * col_w + 4
        bw = span * col_w - 8
        bars.append(f'  <text x="20" y="{y + 17}" font-size="11.5" font-weight="600" fill="{INK}">{label}</text>')
        bars.append(f'  <rect x="{bx}" y="{y + 2}" width="{bw}" height="22" rx="5" fill="{color}"/>')
        if milestone:
            mx = bx + bw + 12
            bars.append(f'  <polygon points="{mx},{y + 4} {mx + 9},{y + 13} {mx},{y + 22} {mx - 9},{y + 13}" fill="#15803D"/>')

    # Dependency connectors
    deps = """  <path d="M 356 79 L 364 79 L 364 113 L 366 113" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#arrow)"/>
  <path d="M 356 79 L 364 79 L 364 147 L 366 147" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#arrow)"/>
  <path d="M 488 147 L 496 147 L 496 181 L 498 181" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#arrow)"/>
  <path d="M 554 181 L 620 181 L 620 215 L 626 215" fill="none" stroke="#334155" stroke-width="1.5" marker-end="url(#arrow)"/>"""

    body = f"""{defs_markers()}
  <text x="390" y="24" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Milestone Schedule Excerpt (January · Workdays Only)</text>
{chr(10).join(grid)}
{chr(10).join(bars)}
{deps}
  <text x="390" y="268" text-anchor="middle" font-size="11.5" fill="{MUTED}">Arrows show finish-to-start dependencies; diamond marks Stage 5 verification gate; weekend gap shown explicitly.</text>"""
    return svg_wrap(w, h, body)


def build_use_case_diagram() -> str:
    w, h = 780, 410
    body = f"""{defs_markers()}
  <text x="390" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Use Case Diagram · Accommodated Exam Booking System</text>
  <rect x="194" y="48" width="392" height="326" rx="10" fill="#FFFBEB" stroke="#B45309" stroke-width="2.2"/>
  <text x="390" y="72" text-anchor="middle" font-size="13.5" font-weight="700" fill="#78350F">Accommodated Exam Booking System</text>

  <ellipse cx="316" cy="116" rx="94" ry="27" fill="{WHITE}" stroke="#B45309" stroke-width="1.8"/>
  {text_lines(316, 116, ["UC-01: Submit a", "booking request"], size=11.5, weight="700")}

  <ellipse cx="316" cy="204" rx="98" ry="34" fill="{WHITE}" stroke="#B45309" stroke-width="1.8"/>
  {text_lines(316, 198, ["UC-02: Revise a booking", "on date change"], size=11.5, weight="700")}
  <text x="316" y="226" text-anchor="middle" font-size="9.5" fill="#78350F">ext. pt: capacity conflict</text>

  <ellipse cx="486" cy="160" rx="80" ry="25" fill="{WHITE}" stroke="#B45309" stroke-width="1.6"/>
  {text_lines(486, 160, ["Verify accommodation", "profile"], size=11, weight="600")}

  <ellipse cx="482" cy="318" rx="84" ry="25" fill="{WHITE}" stroke="#B45309" stroke-width="1.6"/>
  {text_lines(482, 318, ["Escalate capacity", "conflict"], size=11, weight="600")}

  <!-- Include & Extend -->
  <line x1="402" y1="128" x2="432" y2="140" stroke="#1E293B" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#open-arrow)"/>
  <text x="434" y="124" font-size="10.5" font-weight="600" fill="#78350F">«include»</text>
  <line x1="404" y1="190" x2="434" y2="178" stroke="#1E293B" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#open-arrow)"/>
  <text x="436" y="198" font-size="10.5" font-weight="600" fill="#78350F">«include»</text>
  <line x1="436" y1="296" x2="366" y2="236" stroke="#1E293B" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#open-arrow)"/>
  <text x="416" y="266" font-size="10.5" font-weight="600" fill="#78350F">«extend»</text>

  <!-- Primary Actors (Left) -->
  {stick_actor(84, 68, "Student", "(Primary: UC-01)")}
  {stick_actor(84, 184, "Instructor", "(Primary: UC-02)")}

  <!-- Supporting Actors (Right) -->
  {stick_actor(690, 84, "Coordinator", "(Supporting)")}
  <rect x="614" y="242" width="146" height="58" rx="6" fill="{PANEL}" stroke="#475569" stroke-width="1.8"/>
  {text_lines(687, 271, ["«system»", "Academic Calendar", "Service"], size=11.5, weight="700")}

  <!-- Associations (routing cleanly around ellipses) -->
  <line x1="112" y1="116" x2="222" y2="116" stroke="#1E293B" stroke-width="1.8"/>
  <line x1="112" y1="204" x2="218" y2="204" stroke="#1E293B" stroke-width="1.8"/>
  <line x1="664" y1="120" x2="410" y2="116" stroke="#1E293B" stroke-width="1.8"/>
  <path d="M 664 138 Q 520 226 414 212" fill="none" stroke="#1E293B" stroke-width="1.8"/>
  <line x1="664" y1="156" x2="556" y2="306" stroke="#1E293B" stroke-width="1.8"/>
  <path d="M 614 268 Q 500 248 412 218" fill="none" stroke="#1E293B" stroke-width="1.8"/>
  <text x="390" y="394" text-anchor="middle" font-size="11" fill="{MUTED}">Trace: BK-2026-0418 · Dashed «include» points to reused goal; «extend» points to base use case.</text>"""
    return svg_wrap(w, h, body)


def build_activity_uc02() -> str:
    w, h = 800, 620
    # Lanes ordered Student/Instructor (0..266) | Booking System (266..534) | Coordinator (534..800) -> zero lane crossings
    body = f"""{defs_markers()}
  <text x="400" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Activity Diagram · UC-02 Revise a booking on date change</text>
  <rect x="20" y="42" width="250" height="534" fill="#FFFBEB" stroke="#CBD5E1" stroke-width="1.5"/>
  <rect x="270" y="42" width="260" height="534" fill="{WHITE}" stroke="#CBD5E1" stroke-width="1.5"/>
  <rect x="530" y="42" width="250" height="534" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="145" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#78350F">Instructor &amp; Student</text>
  <text x="400" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#1E5B70">Booking System</text>
  <text x="655" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#4338CA">Coordinator</text>
  <line x1="20" y1="74" x2="780" y2="74" stroke="#CBD5E1" stroke-width="1.5"/>

  <!-- Start -->
  <circle cx="145" cy="96" r="10" fill="{INK}"/>
  <line x1="145" y1="106" x2="145" y2="124" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <rect x="44" y="126" width="202" height="40" rx="14" fill="{WHITE}" stroke="#B45309" stroke-width="1.8"/>
  {text_lines(145, 146, ["Submit BIO-204 date change", "(Instructor)"], size=11.5, weight="600")}
  <line x1="246" y1="146" x2="294" y2="146" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <!-- Merge node before repeated check -->
  <polygon points="310,132 324,146 310,160 296,146" fill="{WHITE}" stroke="{INK}" stroke-width="1.8"/>
  <line x1="324" y1="146" x2="344" y2="146" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <rect x="346" y="124" width="164" height="44" rx="14" fill="#E6F1F5" stroke="#1E5B70" stroke-width="1.8"/>
  {text_lines(428, 146, ["Validate quiet-room &", "extended-time slot"], size=11.5, weight="600")}
  <line x1="428" y1="168" x2="428" y2="192" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <!-- DecisionNode [slotAvailable] -->
  <polygon points="428,194 452,216 428,238 404,216" fill="#FEF3C7" stroke="#B45309" stroke-width="2"/>
  <text x="348" y="210" font-size="11" font-weight="700" fill="#15803D">[slotAvailable]</text>
  <text x="488" y="210" font-size="11" font-weight="700" fill="#B45309">[else]</text>

  <!-- Right branch: Escalate in Coordinator lane -->
  <line x1="452" y1="216" x2="554" y2="216" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <rect x="556" y="194" width="198" height="44" rx="14" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8"/>
  {text_lines(655, 216, ["Mark REVISION_REQUIRED", "& review alternate room"], size=11.5, weight="600")}
  <line x1="655" y1="238" x2="655" y2="262" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <polygon points="655,264 677,284 655,304 633,284" fill="#FEF3C7" stroke="#B45309" stroke-width="2"/>
  <text x="702" y="274" text-anchor="middle" font-size="10.5" font-weight="700" fill="#B45309">[noRoom]</text>
  <!-- Loop back to MergeNode on [altFound] -->
  <path d="M 655 304 L 655 328 L 310 328 L 310 162" fill="none" stroke="#4338CA" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow)"/>
  <text x="580" y="344" font-size="10.5" font-weight="700" fill="#15803D">[altFound]</text>
  <line x1="677" y1="284" x2="730" y2="284" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <!-- Flow final (X) for manual escalation -->
  <circle cx="744" cy="284" r="11" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>
  <line x1="737" y1="277" x2="751" y2="291" stroke="{INK}" stroke-width="2"/>
  <line x1="751" y1="277" x2="737" y2="291" stroke="{INK}" stroke-width="2"/>
  <text x="744" y="308" text-anchor="middle" font-size="10" fill="{MUTED}">Escalate</text>

  <!-- Left branch: Confirm -->
  <line x1="404" y1="216" x2="400" y2="216" stroke="{INK}" stroke-width="1.8"/>
  <line x1="428" y1="238" x2="428" y2="358" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <rect x="336" y="360" width="184" height="40" rx="14" fill="#DCFCE7" stroke="#15803D" stroke-width="1.8"/>
  {text_lines(428, 380, ["Update BK-2026-0418", "status -> CONFIRMED"], size=11.5, weight="700", fill="#0F5328")}

  <!-- Object Flow box -->
  <rect x="556" y="360" width="166" height="40" rx="0" fill="{WHITE}" stroke="#1E293B" stroke-width="1.5"/>
  {text_lines(639, 380, ["Booking [CONFIRMED]", "(Object Flow)"], size=11, fill=INK)}
  <line x1="520" y1="380" x2="554" y2="380" stroke="#1E293B" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>

  <!-- Fork bar -->
  <line x1="428" y1="400" x2="428" y2="420" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <rect x="310" y="422" width="236" height="6" rx="2" fill="{INK}"/>

  <line x1="340" y1="428" x2="145" y2="454" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="505" y1="428" x2="655" y2="454" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <rect x="44" y="456" width="202" height="38" rx="14" fill="{WHITE}" stroke="#B45309" stroke-width="1.6"/>
  {text_lines(145, 475, ["Receive confirmed", "sitting notice (Student)"], size=11.5)}
  <rect x="556" y="456" width="198" height="38" rx="14" fill="{WHITE}" stroke="#4338CA" stroke-width="1.6"/>
  {text_lines(655, 475, ["Lock room schedule", "(Coordinator)"], size=11.5)}

  <!-- Join bar -->
  <line x1="145" y1="494" x2="340" y2="518" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <line x1="655" y1="494" x2="505" y2="518" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <rect x="310" y="520" width="236" height="6" rx="2" fill="{INK}"/>
  <line x1="428" y1="526" x2="428" y2="544" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <!-- Activity Final bullseye -->
  <circle cx="428" cy="558" r="12" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>
  <circle cx="428" cy="558" r="7" fill="{INK}"/>
  <text x="400" y="602" text-anchor="middle" font-size="11" fill="{MUTED}">Trace: BK-2026-0418 · UC-02 · Swimlanes ordered to eliminate crossings; empty diamond merges repeated check.</text>"""
    return svg_wrap(w, h, body)


def class_box(x: int, y: int, w: int, stereo: str, name: str, attrs: list[str], ops: list[str], color: str, light: str) -> str:
    h_head = 44 if stereo else 30
    h_attr = max(24, len(attrs) * 18 + 10)
    h_op = max(24, len(ops) * 18 + 10)
    total_h = h_head + h_attr + h_op
    parts = [
        f'  <rect x="{x}" y="{y}" width="{w}" height="{total_h}" rx="4" fill="{WHITE}" stroke="{color}" stroke-width="1.8"/>',
        f'  <rect x="{x}" y="{y}" width="{w}" height="{h_head}" rx="3" fill="{light}" stroke="{color}" stroke-width="1.5"/>',
    ]
    if stereo:
        parts.append(f'  <text x="{x + w/2}" y="{y + 16}" text-anchor="middle" font-size="10.5" fill="{color}">{esc(stereo)}</text>')
        parts.append(f'  <text x="{x + w/2}" y="{y + 34}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">{esc(name)}</text>')
    else:
        parts.append(f'  <text x="{x + w/2}" y="{y + 20}" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">{esc(name)}</text>')

    ay = y + h_head
    parts.append(f'  <line x1="{x}" y1="{ay}" x2="{x + w}" y2="{ay}" stroke="{color}" stroke-width="1.2"/>')
    for i, a in enumerate(attrs):
        parts.append(f'  <text x="{x + 8}" y="{ay + 16 + i * 18}" font-size="11" font-family="{MONO}" fill="{INK}">{esc(a)}</text>')

    oy = ay + h_attr
    parts.append(f'  <line x1="{x}" y1="{oy}" x2="{x + w}" y2="{oy}" stroke="{color}" stroke-width="1.2"/>')
    for i, o in enumerate(ops):
        parts.append(f'  <text x="{x + 8}" y="{oy + 16 + i * 18}" font-size="11" font-family="{MONO}" fill="{INK}">{esc(o)}</text>')
    return "\n".join(parts)


def build_class_diagram() -> str:
    w, h = 940, 635
    c_b, l_b, _ = STAGE_COLORS[2]
    c_c, l_c, _ = STAGE_COLORS[4]
    c_e, l_e, _ = STAGE_COLORS[1]
    c_en, l_en, _ = STAGE_COLORS[3]

    b1 = class_box(20, 52, 262, "«boundary»", "BookingPortal", ["- activeUserId : String"], ["+ promptRevision(id : String) : void", "+ showStatus(s : BookingStatus) : void"], c_b, l_b)
    b2 = class_box(316, 52, 378, "«control»", "BookingController", ["- activeCalendarSync : Boolean"], ["+ findById(id : String) : Booking", "+ reviseBooking(id : String, dt : DateTime) : BookingStatus"], c_c, l_c)
    b3 = class_box(734, 52, 186, "«enumeration»", "BookingStatus", ["DRAFT", "PENDING_REVIEW", "CONFIRMED", "REVISION_REQUIRED", "CANCELLED"], [], c_en, l_en)

    b4 = class_box(20, 260, 224, "«entity»", "Student", ["- studentId : String", "- fullName : String"], ["+ getBookings() : Booking[*]"], c_e, l_e)
    b5 = class_box(300, 240, 344, "«entity»", "Booking", ["- bookingId : String", "- examDate : DateTime", "- status : BookingStatus"], ["+ submit() : void   + approve() : void", "+ reviseDate(slot : RoomSlot) : BookingStatus", "+ markRevisionRequired() : BookingStatus", "+ confirm() : void  + cancel() : void"], c_e, l_e)
    b6 = class_box(20, 444, 246, "«entity»", "AccommodationProfile", ["- profileId : String", "- extraTimePct : Integer", "- quietRoom : Boolean"], ["+ isEligible() : Boolean"], c_e, l_e)
    b7 = class_box(688, 282, 232, "«entity»", "RoomSlot", ["- slotId : String", "- startsAt : DateTime", "- quietRoomFree : Boolean"], ["+ reserve(id : String) : Boolean"], c_e, l_e)

    rels = f"""  <!-- Portal -> Controller -->
  <line x1="282" y1="100" x2="314" y2="100" stroke="{INK}" stroke-width="1.6" marker-end="url(#open-arrow)"/>
  <text x="298" y="92" text-anchor="middle" font-size="10.5" fill="{MUTED}">calls</text>
  <!-- Controller -> Booking (navigable lookup) -->
  <line x1="472" y1="164" x2="472" y2="238" stroke="{INK}" stroke-width="1.6" marker-end="url(#open-arrow)"/>
  <text x="482" y="206" font-size="10.5" fill="{MUTED}">manages ▶ 0..*</text>
  <!-- Controller -> RoomSlot -->
  <path d="M 694 126 L 712 126 L 712 248 L 804 248 L 804 280" fill="none" stroke="{INK}" stroke-width="1.5" marker-end="url(#open-arrow)"/>
  <!-- Student -> Booking -->
  <line x1="244" y1="316" x2="298" y2="316" stroke="{INK}" stroke-width="1.6"/>
  <text x="252" y="308" font-size="10.5" font-weight="700" fill="{INK}">1</text>
  <text x="278" y="308" font-size="10.5" font-weight="700" fill="{INK}">0..*</text>
  <text x="271" y="334" text-anchor="middle" font-size="10.5" fill="{MUTED}">holds ▶</text>
  <!-- Student *-> AccommodationProfile (composition from Student bottom y=374 to Profile top y=444) -->
  <line x1="132" y1="376" x2="132" y2="442" stroke="{INK}" stroke-width="1.6" marker-start="url(#comp-diamond)"/>
  <text x="142" y="396" font-size="10.5" font-weight="700" fill="{INK}">1</text>
  <text x="142" y="434" font-size="10.5" font-weight="700" fill="{INK}">0..1</text>
  <!-- Booking -> RoomSlot -->
  <line x1="644" y1="340" x2="686" y2="340" stroke="{INK}" stroke-width="1.6"/>
  <text x="650" y="332" font-size="10.5" font-weight="700" fill="{INK}">0..*</text>
  <text x="668" y="356" font-size="10.5" font-weight="700" fill="{INK}">0..1</text>
  <!-- Booking ..> BookingStatus -->
  <path d="M 644 276 L 664 276 L 664 214 L 732 214" fill="none" stroke="#64748B" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>"""

    legend = f"""  <rect x="300" y="492" width="620" height="72" rx="6" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.3"/>
  <text x="316" y="514" font-size="11.5" font-weight="700" fill="{INK}">UML 2.5.1 Notation Key:</text>
  <text x="316" y="534" font-size="11" fill="{MUTED}">- private attribute · + public operation · name : Type · ▶ reading direction</text>
  <text x="316" y="552" font-size="11" fill="{MUTED}">── association · ──&gt; navigable · ◆── composition (lifetime) · ╌╌&gt; dependency · ──▷ generalization</text>"""

    body = f"""{defs_markers()}
  <text x="470" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Domain Class Diagram (BCE) · Accommodated Exam Booking System</text>
{b1}
{b2}
{b3}
{b4}
{b5}
{b6}
{b7}
{rels}
{legend}
  <text x="470" y="612" text-anchor="middle" font-size="11" fill="{MUTED}">Trace: BK-2026-0418 · UC-02 · BookingController.reviseBooking() delegates state change to Booking.reviseDate().</text>"""
    return svg_wrap(w, h, body)


def build_state_machine() -> str:
    w, h = 780, 350
    main, light, dark = STAGE_COLORS[4]
    body = f"""{defs_markers()}
  <text x="390" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Object State Machine · Booking Lifecycle (BookingStatus)</text>
  <circle cx="44" cy="126" r="10" fill="{INK}"/>
  <line x1="54" y1="126" x2="92" y2="126" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>

  <rect x="94" y="102" width="110" height="48" rx="12" fill="{light}" stroke="{main}" stroke-width="2"/>
  {text_lines(149, 126, ["DRAFT"], size=12.5, weight="700", fill=dark)}

  <line x1="204" y1="126" x2="262" y2="126" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <text x="233" y="116" text-anchor="middle" font-size="10.5" fill="{MUTED}">submit()</text>

  <rect x="264" y="102" width="150" height="48" rx="12" fill="{light}" stroke="{main}" stroke-width="2"/>
  {text_lines(339, 126, ["PENDING_REVIEW"], size=12, weight="700", fill=dark)}

  <line x1="414" y1="126" x2="496" y2="126" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <text x="455" y="116" text-anchor="middle" font-size="10.5" fill="{MUTED}">approve()</text>

  <rect x="498" y="102" width="144" height="48" rx="12" fill="#DCFCE7" stroke="#15803D" stroke-width="2"/>
  {text_lines(570, 126, ["CONFIRMED"], size=12.5, weight="700", fill="#0F5328")}

  <!-- Self loop on CONFIRMED -->
  <path d="M 550 102 C 550 64, 594 64, 594 100" fill="none" stroke="#15803D" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="572" y="56" text-anchor="middle" font-size="10.5" fill="#0F5328">reviseDate(slot) [slotAvailable]</text>

  <!-- CONFIRMED <-> REVISION_REQUIRED -->
  <path d="M 530 150 L 530 226" fill="none" stroke="#B45309" stroke-width="1.8" marker-end="url(#arrow)"/>
  <text x="430" y="192" text-anchor="middle" font-size="10.5" fill="#78350F">reviseDate(slot) [!slotAvailable]</text>

  <rect x="470" y="228" width="198" height="48" rx="12" fill="#FEF3C7" stroke="#B45309" stroke-width="2"/>
  {text_lines(569, 252, ["REVISION_REQUIRED"], size=12, weight="700", fill="#78350F")}

  <path d="M 608 228 L 608 152" fill="none" stroke="#15803D" stroke-width="1.8" marker-end="url(#arrow)"/>
  <text x="692" y="192" text-anchor="middle" font-size="10.5" fill="#0F5328">confirm() [altRoomAssigned]</text>

  <!-- CANCELLED + Final -->
  <path d="M 339 150 L 339 252 L 266 252" fill="none" stroke="#64748B" stroke-width="1.6" marker-end="url(#arrow)"/>
  <path d="M 470 252 L 266 252" fill="none" stroke="#64748B" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="368" y="244" text-anchor="middle" font-size="10.5" fill="{MUTED}">cancel()</text>

  <rect x="134" y="228" width="130" height="48" rx="12" fill="#F1F5F9" stroke="#475569" stroke-width="2"/>
  {text_lines(199, 252, ["CANCELLED"], size=12, weight="700", fill=INK)}
  <line x1="134" y1="252" x2="94" y2="252" stroke="{INK}" stroke-width="1.8" marker-end="url(#arrow)"/>
  <circle cx="80" cy="252" r="11" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>
  <circle cx="80" cy="252" r="6.5" fill="{INK}"/>

  <text x="390" y="324" text-anchor="middle" font-size="11" fill="{MUTED}">Trace: BK-2026-0418 · State names match BookingStatus enum (4.1) and transitions match Sequence calls (4.3).</text>"""
    return svg_wrap(w, h, body)


def build_sequence_uc02() -> str:
    w, h = 820, 540
    # Lifelines: Instructor(68), portal:BookingPortal(210), ctrl:BookingController(376), bk:Booking(538), slot:RoomSlot(678), Coordinator(768)
    lx = [68, 210, 376, 538, 678, 768]
    body = f"""{defs_markers()}
  <text x="410" y="26" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">Sequence Diagram · UC-02 Revise a booking on date change</text>

  <!-- Actors & Lifelines -->
  {stick_actor(lx[0], 40, "Instructor", "")}
  <rect x="{lx[1]-64}" y="54" width="128" height="36" rx="5" fill="#E6F4F1" stroke="#0F766E" stroke-width="1.8"/>
  {text_lines(lx[1], 72, ["portal:BookingPortal"], size=11, weight="700")}
  <rect x="{lx[2]-72}" y="54" width="144" height="36" rx="5" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8"/>
  {text_lines(lx[2], 72, ["ctrl:BookingController"], size=11, weight="700")}
  <rect x="{lx[3]-52}" y="54" width="104" height="36" rx="5" fill="#E6F1F5" stroke="#1E5B70" stroke-width="1.8"/>
  {text_lines(lx[3], 72, ["bk:Booking"], size=11, weight="700")}
  <rect x="{lx[4]-52}" y="54" width="104" height="36" rx="5" fill="#E6F1F5" stroke="#1E5B70" stroke-width="1.8"/>
  {text_lines(lx[4], 72, ["slot:RoomSlot"], size=11, weight="700")}
  {stick_actor(lx[5], 40, "Coordinator", "")}

  <line x1="{lx[0]}" y1="132" x2="{lx[0]}" y2="492" stroke="#94A3B8" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="{lx[1]}" y1="90" x2="{lx[1]}" y2="492" stroke="#94A3B8" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="{lx[2]}" y1="90" x2="{lx[2]}" y2="492" stroke="#94A3B8" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="{lx[3]}" y1="90" x2="{lx[3]}" y2="492" stroke="#94A3B8" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="{lx[4]}" y1="90" x2="{lx[4]}" y2="492" stroke="#94A3B8" stroke-width="1.4" stroke-dasharray="5 4"/>
  <line x1="{lx[5]}" y1="132" x2="{lx[5]}" y2="492" stroke="#94A3B8" stroke-width="1.4" stroke-dasharray="5 4"/>

  <!-- Activation bars -->
  <rect x="{lx[1]-5}" y="152" width="10" height="316" fill="{WHITE}" stroke="#0F766E" stroke-width="1.4"/>
  <rect x="{lx[2]-5}" y="176" width="10" height="268" fill="{WHITE}" stroke="#4338CA" stroke-width="1.4"/>
  <rect x="{lx[2]+2}" y="200" width="8" height="26" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.3"/>
  <rect x="{lx[4]-5}" y="246" width="10" height="32" fill="{WHITE}" stroke="#1E5B70" stroke-width="1.4"/>
  <rect x="{lx[3]-5}" y="324" width="10" height="34" fill="{WHITE}" stroke="#1E5B70" stroke-width="1.4"/>
  <rect x="{lx[3]-5}" y="388" width="10" height="32" fill="{WHITE}" stroke="#1E5B70" stroke-width="1.4"/>

  <!-- Sync calls -->
  <line x1="{lx[0]}" y1="154" x2="{lx[1]-6}" y2="154" stroke="{INK}" stroke-width="1.7" marker-end="url(#arrow)"/>
  <text x="138" y="147" text-anchor="middle" font-size="10.5" font-weight="600" fill="{INK}">promptRevision("BK-2026-0418")</text>

  <line x1="{lx[1]+5}" y1="178" x2="{lx[2]-6}" y2="178" stroke="{INK}" stroke-width="1.7" marker-end="url(#arrow)"/>
  <text x="293" y="171" text-anchor="middle" font-size="10.5" font-weight="600" fill="{INK}">reviseBooking(id, newDate)</text>

  <!-- Self-call on BookingController for lookup -->
  <path d="M {lx[2]+5} 196 L {lx[2]+34} 196 L {lx[2]+34} 214 L {lx[2]+11} 214" fill="none" stroke="{INK}" stroke-width="1.6" marker-end="url(#arrow)"/>
  <text x="{lx[2]+40}" y="209" font-size="10.5" fill="{INK}">findById("BK-2026-0418") -> bk : Booking</text>

  <line x1="{lx[2]+5}" y1="248" x2="{lx[4]-6}" y2="248" stroke="{INK}" stroke-width="1.7" marker-end="url(#arrow)"/>
  <text x="526" y="242" text-anchor="middle" font-size="10.5" fill="{INK}">reserve("BK-2026-0418")</text>
  <line x1="{lx[4]-5}" y1="276" x2="{lx[2]+6}" y2="276" stroke="#475569" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="526" y="270" text-anchor="middle" font-size="10" fill="{MUTED}">slotAvailable : Boolean</text>

  <!-- alt Combined Fragment -->
  <rect x="250" y="294" width="548" height="142" fill="none" stroke="#4338CA" stroke-width="1.6"/>
  <polygon points="250,294 294,294 294,308 286,316 250,316" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.6"/>
  <text x="272" y="309" text-anchor="middle" font-size="11" font-weight="700" fill="#4338CA">alt</text>
  <text x="304" y="310" font-size="11" font-weight="700" fill="#15803D">[slotAvailable]</text>

  <line x1="{lx[2]+5}" y1="326" x2="{lx[3]-6}" y2="326" stroke="{INK}" stroke-width="1.7" marker-end="url(#arrow)"/>
  <text x="457" y="320" text-anchor="middle" font-size="10.5" fill="{INK}">reviseDate(slot)</text>
  <line x1="{lx[3]-5}" y1="354" x2="{lx[2]+6}" y2="354" stroke="#475569" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="457" y="348" text-anchor="middle" font-size="10" fill="#0F5328">CONFIRMED</text>

  <line x1="250" y1="366" x2="798" y2="366" stroke="#4338CA" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="304" y="382" font-size="11" font-weight="700" fill="#B45309">[else]</text>

  <line x1="{lx[2]+5}" y1="390" x2="{lx[3]-6}" y2="390" stroke="{INK}" stroke-width="1.7" marker-end="url(#arrow)"/>
  <text x="457" y="384" text-anchor="middle" font-size="10.5" fill="{INK}">markRevisionRequired()</text>
  <line x1="{lx[3]-5}" y1="418" x2="{lx[2]+6}" y2="418" stroke="#475569" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="457" y="412" text-anchor="middle" font-size="10" fill="#78350F">REVISION_REQUIRED</text>

  <!-- Async notify to Coordinator -->
  <line x1="{lx[2]+5}" y1="428" x2="{lx[5]-2}" y2="428" stroke="#B45309" stroke-width="1.6" marker-end="url(#open-arrow)"/>
  <text x="646" y="423" text-anchor="middle" font-size="10" font-weight="600" fill="#78350F">notifyConflictAsync(id)</text>

  <!-- Return to portal & Instructor -->
  <line x1="{lx[2]-5}" y1="448" x2="{lx[1]+6}" y2="448" stroke="#475569" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="293" y="442" text-anchor="middle" font-size="10" fill="{MUTED}">status : BookingStatus</text>
  <line x1="{lx[1]-5}" y1="468" x2="{lx[0]+2}" y2="468" stroke="#475569" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#open-arrow)"/>
  <text x="138" y="462" text-anchor="middle" font-size="10" fill="{MUTED}">statusDisplayed : BookingStatus</text>

  <text x="410" y="522" text-anchor="middle" font-size="11" fill="{MUTED}">Trace: BK-2026-0418 · Filled arrowheads = synchronous call; open arrowhead = async signal; dashed = reply.</text>"""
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

    for st in range(1, 6):
        p = ASSETS / "strips" / f"stage-{st}.svg"
        write_and_validate(p, build_strip(st))
        generated.append(p)

    for code, st, title, secs, recs in MAPS_SPEC:
        p = ASSETS / "maps" / f"{code}.svg"
        write_and_validate(p, build_map(code, st, title, secs, recs))
        generated.append(p)

    diagrams = {
        "golden-thread.svg": build_golden_thread(),
        "problem-flow.svg": build_problem_flow(),
        "scope-boundary.svg": build_scope_boundary(),
        "wbs-deliverables.svg": build_wbs(),
        "gantt-schedule.svg": build_gantt(),
        "use-case-diagram.svg": build_use_case_diagram(),
        "activity-uc02.svg": build_activity_uc02(),
        "class-diagram.svg": build_class_diagram(),
        "state-machine-booking.svg": build_state_machine(),
        "sequence-uc02.svg": build_sequence_uc02(),
    }
    for fname, content in diagrams.items():
        p = ASSETS / "diagrams" / fname
        write_and_validate(p, content)
        generated.append(p)

    print(f"Generated and XML-validated {len(generated)} SVG assets under {ASSETS}")


if __name__ == "__main__":
    main()

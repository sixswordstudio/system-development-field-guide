# Project Field Guide

![Project Field Guide Cover](assets/cover.svg)

## Start here

Keep this guide open beside your active project workspace. Each deliverable produces one concrete engineering artifact, carries forward verified inputs from earlier stages, and locks into a single coherent design package.

### Scope and engineering boundary

This manual covers **Logical Systems Analysis and Object-Oriented Interaction Design** from initial operational problem framing through verified behavioural/structural models and formal handover. Downstream implementation packages—visual UI wireframes, physical database schemas, deployment topology, and automated test suites—build directly on top of this verified specification.

### One-time workspace setup

Set up your project environment once before starting Stage 1:

1. **One document repository:** Create a single versioned folder or shared workspace for prose deliverables and editable diagram sources.
2. **One task tracker:** Create a parent project or epic named **Project Definition and Design Package** with deliverables `1.1` through `5.3` as trackable work items.
3. **One decision and evidence log:** Keep stakeholder confirmations, open questions, and baseline metrics in one shared table so every claim traces to a named source.

### The five-stage roadmap

| Stage | Deliverables | Primary Outcome |
|---|---|---|
| **1. Frame the problem** | [1.1 Business Case & Scope Boundary](#d-1-1) · [1.2 Team Charter & Working Agreement](#d-1-2) · [1.3 System Request & Quality Attributes](#d-1-3) | Bounded problem, agreed governance, funded capabilities, and measurable NFRs |
| **2. Validate & plan** | [2.1 Feasibility & Risk Assessment](#d-2-1) · [2.2 Delivery Plan & Schedule](#d-2-2) | Evidence-backed go/no-go decision, risk register, and rolling-wave schedule |
| **3. Model behaviour** | [3.1 Use Case Diagram & Goal Inventory](#d-3-1) · [3.2 Use Case Narratives](#d-3-2) · [3.3 Activity Diagrams](#d-3-3) | Actor-goal inventory, full interaction flows, and swimlane process logic |
| **4. Design structure & interactions** | [4.1 Domain Class Diagram (BCE)](#d-4-1) · [4.2 Object State Machine](#d-4-2) · [4.3 Sequence Diagrams](#d-4-3) | Encapsulated classes, legal object lifecycles, and 1:1 message choreography |
| **5. Verify & hand over** | [5.1 Cross-Model Verification & Impact Traceability](#d-5-1) · [5.2 Package Assembly & Executive Brief](#d-5-2) · [5.3 Handover & Ownership Transfer](#d-5-3) | Zero-contradiction audit, benefit trace, executive decision brief, and sign-off |

### Deliverable index and effort budget

Priority tiers guide where to invest deepest review energy: **Core** deliverables define the system contract, **Supporting** deliverables coordinate delivery, and **Packaging** deliverables assemble the issued release. Effort estimates cover active drafting and one peer review (excluding calendar wait time). A typical two-use-case package with one stateful entity requires **48–91 hours** of active person-time (`30–58 h` fixed + `8–15 h` per modeled use case + `2–3 h` per stateful entity).

| ID | Deliverable | Tier | Active Effort |
|---|---|---|---:|
| `1.1` | [Business Case & Scope Boundary](#d-1-1) | Core | 3–6 h |
| `1.2` | [Team Charter & Working Agreement](#d-1-2) | Supporting | 2–4 h |
| `1.3` | [System Request & Quality Attributes](#d-1-3) | Core | 4–8 h |
| `2.1` | [Feasibility & Risk Assessment](#d-2-1) | Core | 6–12 h |
| `2.2` | [Delivery Plan & Schedule](#d-2-2) | Supporting | 2.5–5 h |
| `3.1` | [Use Case Diagram & Goal Inventory](#d-3-1) | Core | 3–5 h |
| `3.2` | [Use Case Narratives](#d-3-2) | Core | 3–6 h per use case |
| `3.3` | [Activity Diagrams](#d-3-3) | Core | 2–4 h per use case |
| `4.1` | [Domain Class Diagram (BCE)](#d-4-1) | Core | 4–8 h (+1–2 h per extra complex UC) |
| `4.2` | [Object State Machine](#d-4-2) | Core | 2–3 h per stateful entity |
| `4.3` | [Sequence Diagrams](#d-4-3) | Core | 3–5 h per use case |
| `5.1` | [Cross-Model Verification & Impact Traceability](#d-5-1) | Core | 3–5 h |
| `5.2` | [Package Assembly & Executive Brief](#d-5-2) | Packaging | 1.5–3 h |
| `5.3` | [Handover & Ownership Transfer](#d-5-3) | Core | 1–2 h |

### Unified identifier convention

| Prefix | Meaning | Example |
|---|---|---|
| `1.1`–`5.3` | Guide deliverable procedure IDs | `3.2 Use Case Narratives` |
| `BR-xx` | High-level functional business capability | `BR-02: Revise booking on date change` |
| `NFR-xx` | Measurable non-functional quality attribute | `NFR-01: Role-scoped accommodation privacy` |
| `UC-xx` | Sea-level business goal (verb + noun) | `UC-02: Revise a booking on date change` |
| `BF` / `AF` / `EF` | Narrative Basic, Alternative, and Exception flows | `BF-1..5`, `AF-1`, `EF-1` |
| `RSK-xx` | Logged project risk in Feasibility & Handover | `RSK-01: Calendar API access delay` |
| `obj:Class` | Named instance lifeline in a Sequence Diagram | `bk:Booking`, `ctrl:BookingController` |

### Worked reference case (`BK-2026-0418`)

Every worked example in this guide follows one continuous **Worked Reference Case**: the **Accommodated Exam Booking System** for a campus test centre. It tracks a single live booking record—**`BK-2026-0418`** (student *Maya Lin*, course *BIO-204*, accommodation *+50% extended time, quiet room*)—across two sea-level use cases:

- **`UC-01: Submit a booking request`** (Primary actor: `Student`)
- **`UC-02: Revise a booking on date change`** (Primary actor: `Instructor`; supporting: `Coordinator`, `Student`, `«system» Academic Calendar Service`)

Every model uses the exact same canonical actors (`Student`, `Instructor`, `Coordinator`, `«system» Academic Calendar Service`) and `BookingStatus` states (`DRAFT`, `PENDING_REVIEW`, `CONFIRMED`, `REVISION_REQUIRED`, `CANCELLED`).

![The Golden Thread: 6 Mechanical Invariants](assets/diagrams/golden-thread.svg)

---

<a id="stage-1"></a>
## Stage 1: Frame the problem

![Stage 1 Progress](assets/strips/stage-1.svg)

Begin with an observed operational bottleneck. Document the evidence, bound version 1 cleanly, align your team's decision rules, and translate the need into funded capabilities and measurable quality attributes.

<a id="d-1-1"></a>
### 1.1 Business Case & Scope Boundary

> **Inputs:** Project idea and at least one observed operational occurrence · **Artifact:** Business Case & Scope Statement · **Tier & Effort:** Core · `3–6 h`  
> **Sync upstream when changed:** Update `1.1` first whenever later discovery alters the problem statement or v1 boundary, then refresh [1.3](#d-1-3) and [3.1](#d-3-1).  
> **Done when:**
> - [ ] One concrete occurrence is documented with a named source (interview, observation, or ticket log).
> - [ ] Version 1 in-scope capabilities, external roles/systems, and explicit out-of-scope items are recorded.
> - [ ] Target operational outcomes have a known baseline or a named baseline-collection owner.
> - [ ] At least two response options (including process-only improvement) are compared.

![1.1 Composition Map](assets/maps/1.1.svg)

#### Procedure

1. **Trace one real occurrence:** Follow an actual case from triggering event to final outcome. Interview the person performing the work to capture what information they needed and where delays, handoff gaps, or rework occurred. Log the source reference.
2. **Write the operational problem:** Summarize the current situation, affected roles, and measurable consequence in one crisp paragraph. Keep observed facts distinct from proposed solutions.
3. **Define the v1 boundary:** Name the process start and finish, participating human roles, neighbouring systems, and explicit out-of-scope exclusions. Confirm initial scope priority with the business owner and record any pending authorization questions.
4. **State outcomes and compare options:** Define observable improvements in the work itself (such as fewer conflicting bookings or faster confirmation turnaround). Anchor each outcome to an observed baseline or assign a named owner to collect it. Compare retaining the current process, a non-software workflow fix, and the proposed system.

![Current-State Operational Bottleneck](assets/diagrams/problem-flow.svg)

![System Context and Version 1 Scope Boundary](assets/diagrams/scope-boundary.svg)

#### Copy-ready template: Business Case Summary

```markdown
## 1.1 Business Case & Scope Boundary
- **Observed Occurrence & Source:** BIO-204 exam moved from 2026-10-18 to 2026-10-21 (Interview: Test Centre Coordinator, 2026-09-14).
- **Problem & Consequence:** Separate notices reach Student and Coordinator; booking BK-2026-0418 remains on the old date, causing 3–5 days of manual reconciliation and risk of missed quiet-room seating.
- **v1 In-Scope:** Submit accommodated exam booking requests (UC-01); revise existing bookings on date change (UC-02); role-scoped privacy masking.
- **v1 Out-of-Scope:** Exam grading, course timetabling, student registration, medical documentation intake.
- **Target Outcome & Baseline:** Reduce date-change reconciliation from 3–5 days (baseline: Q3 log) to < 4 hours for 95% of revisions.
- **Options Considered:** (A) Status quo; (B) Shared spreadsheet + email checklist; (C) Integrated Accommodated Exam Booking System [Recommended for Feasibility].
```

---

<a id="d-1-2"></a>
### 1.2 Team Charter & Working Agreement

> **Inputs:** Process boundary and initial business contact from [1.1](#d-1-1) · **Artifact:** Team Charter & Governance Record · **Tier & Effort:** Supporting · `2–4 h`  
> **Sync upstream when changed:** Update `1.2` whenever team membership, reviewer availability, or decision authority shifts.  
> **Done when:**
> - [ ] Every deliverable (`1.1`–`5.3`) has a named owner and an independent reviewer.
> - [ ] Contributor skills, weekly hours, and external wait-time constraints are recorded.
> - [ ] All five governance rules (sources of truth, decision rights, cadence, change control, tie-breaker) are agreed and signed off.

![1.2 Composition Map](assets/maps/1.2.svg)

#### Procedure

1. **Assign deliverable ownership:** List the roles required (analyst, domain expert, peer reviewer, authorizing sponsor) and assign a named owner and reviewer to each deliverable. Keep any unfilled external role explicitly visible with a target confirmation date.
2. **Verify capability and availability:** Map each contributor's actual readiness against concrete outputs (interviews, UML diagrams, narrative writing). Separate active weekly work hours from calendar wait time and reserve learning or review buffer where needed.
3. **Establish the five working rules:**
   - **Sources of truth:** One shared document folder, one issue tracker, one decision log.
   - **Decision rights:** Who approves scope, business rules, and phase gates—and who escalates if blocked past 48 hours.
   - **Review cadence:** Fixed weekly review slot and named backup reviewer.
   - **Change control:** How scope or model edits are proposed, reviewed, and communicated to downstream owners.
   - **Tie-breaker:** Named person who settles deadlocks.
4. **Confirm agreement:** Circulate the charter to everyone named and record who agreed, the date, and the version number.

#### Copy-ready template: Team Governance Table

| Role / Deliverable | Owner | Reviewer | Weekly Capacity | Escalation / Sign-Off |
|---|---|---|---|---|
| Stages 1–2 Framing | Lead Analyst | Coordinator | 12 h/wk | Service Manager (48 h SLA) |
| Stages 3–4 Models | Systems Analyst | Lead Analyst | 15 h/wk | Coordinator (domain rules) |

---

<a id="d-1-3"></a>
### 1.3 System Request & Quality Attributes

> **Inputs:** Problem, boundary, and outcomes from [1.1](#d-1-1); decision authority from [1.2](#d-1-2) · **Artifact:** System Request & NFR Specification · **Tier & Effort:** Core · `4–8 h`  
> **Sync upstream when changed:** Propagate revised problem facts to [1.1](#d-1-1) and updated capabilities/NFRs to [3.1](#d-3-1) and [3.2](#d-3-2).  
> **Done when:**
> - [ ] Project sponsor and integration/funding authorities are named with explicit `Confirmed` or `Pending` status.
> - [ ] Every functional capability has a stable `BR-xx` ID, role, action, and visible result.
> - [ ] Non-functional requirements (`NFR-xx`) cover performance, privacy/security, and WCAG accessibility with testable thresholds.
> - [ ] Tangible/intangible value claims trace directly to `BR-xx` IDs and observed baselines.

![1.3 Composition Map](assets/maps/1.3.svg)

#### Procedure

1. **Confirm the sponsor and authority route:** Record the sponsor's name, role, business unit, and whether sponsorship and external-system integration approvals are `Confirmed` or `Pending`.
2. **State the Business Need:** Condense the operational problem from [1.1](#d-1-1) into a crisp business-facing statement showing the trigger, difficulty, and operational impact, verified with the sponsor.
3. **Define high-level functional capabilities (`BR-xx`):** Assign each required business capability a stable ID, primary role, business action, and visible outcome. Keep capabilities atomic, testable, and free of UI/implementation detail.
4. **Specify measurable Quality Attributes (`NFR-xx`):** Elicit and quantify non-functional requirements across four essential categories:
   - **Performance & Availability:** Response-time targets and peak-window uptime (e.g., midterm exam weeks).
   - **Privacy & Data Protection:** Role-based access control (RBAC) and data minimization (e.g., masking medical diagnoses from instructors).
   - **Accessibility:** Compliance standard (e.g., WCAG 2.1 AA for student booking forms).
   - **Auditability:** Immutable status-change timestamps and actor IDs.
5. **Quantify Business Value and Constraints:** Connect each `BR-xx` to tangible value (cases × time saved, grounded in baseline) and intangible value (shared status confidence). Record fixed deadlines, external interfaces, and open conditions to investigate in Stage 2.

#### Worked example: System Request (`BK-2026-0418` context)

| Section | Specification |
|---|---|
| **Project Sponsor** | Test Centre Service Manager (`Confirmed` for analysis; Academic Calendar API approval `Pending` IT Registrar) |
| **Business Need** | When an exam date changes, separate emails leave Student and Coordinator records out of sync, delaying quiet-room rebooking by 3–5 days. |
| **Capabilities (`BR-xx`)** | `BR-01`: Student submits accommodated booking request and sees `PENDING_REVIEW` status.<br>`BR-02`: Instructor submits exam date change; system re-validates quiet-room capacity and updates booking `BK-2026-0418` atomically. |
| **Quality Attributes (`NFR-xx`)** | `NFR-01` (Privacy): Instructors view required time/room accommodations only; medical records remain masked.<br>`NFR-02` (Performance): Slot-availability check completes in `< 2.0 s` at p95 during midterm peak.<br>`NFR-03` (Accessibility): Student portal meets WCAG 2.1 Level AA.<br>`NFR-04` (Audit): Every `BookingStatus` transition logs actor ID and UTC timestamp. |
| **Business Value** | Tangible: Saves ~45 coordinator hours per year (`180` annual date changes × `15 min` saved). Intangible: Single source of truth for students and staff. |
| **Constraints & Dependencies** | Requires read access to `«system» Academic Calendar Service` (exam ID and revised timestamp); must launch prior to Fall midterm window. |

---

<a id="stage-2"></a>
## Stage 2: Validate and plan

![Stage 2 Progress](assets/strips/stage-2.svg)

Test whether the proposed system is technically, economically, legally, and organizationally viable before committing modeling hours. Build a rolling-wave plan that refines into use-case tasks once Stage 3 inventories the exact goals.

<a id="d-2-1"></a>
### 2.1 Feasibility & Risk Assessment

> **Inputs:** System Request & NFRs from [1.3](#d-1-3); team availability from [1.2](#d-1-2) · **Artifact:** Feasibility Report & Risk Register · **Tier & Effort:** Core · `6–12 h`  
> **Sync upstream when changed:** Adjust scope or open conditions in [1.1](#d-1-1) and [1.3](#d-1-3) whenever feasibility uncovers a blocker or phased cut.  
> **Done when:**
> - [ ] Technical, compatibility/legal, organizational, and economic feasibility are each assessed with named evidence.
> - [ ] Every external interface has a confirmed access owner or an explicit spike/investigation ticket.
> - [ ] Economic feasibility states estimated 3-year TCO, benefit basis, and payback/break-even window.
> - [ ] Top project risks are logged with likelihood, impact, mitigation, and owner, driving a clear Go / Phase / Hold recommendation.

![2.1 Composition Map](assets/maps/2.1.svg)

#### Procedure

1. **Assess process knowledge and technology capability:** Walk through an ordinary case and an edge case with domain staff to verify business rules. For unfamiliar technologies or APIs, run a time-boxed `2–4 h` technical spike or inspect vendor docs and record remaining unknowns.
2. **Verify compatibility, access, and privacy/legal compliance:** Document every external interface (`Source → Destination`, required fields, format, rate limits, and access owner). Confirm privacy/regulatory rules governing sensitive data (such as student disability accommodations under institutional privacy policy). Label any mocked interface clearly while real access remains pending.
3. **Assess organizational readiness:** Walk through proposed role changes with frontline staff and managers. Confirm training needs, operational ownership, and support capacity after launch.
4. **Complete the Economic Feasibility Mini-Ledger:** Compare 3-year Total Cost of Ownership (build/configuration, integration, training, ongoing support) against baseline-backed tangible savings and qualitative value. Compute simple payback or break-even period and state assumptions explicitly.
5. **Compile the Risk Register and Recommendation:** Score top risks (`Likelihood × Impact`), assign a mitigation action and owner, and issue one clear recommendation: **Proceed**, **Proceed with Phased Scope**, **Hold for Spike/Approval**, or **Stop**.

#### Copy-ready templates: External Interface, Economic Ledger & Risk Row

| Handoff / Interface | Source → Destination | Required Data | Access Owner & Status |
|---|---|---|---|
| Calendar Sync | `Academic Calendar Service` → Booking System | `courseId`, `examId`, `revisedDateTime` | IT Registrar (`Pending` API key) |

| Economic Ledger Item | Year 0 (Build) | Years 1–3 (Ops/yr) | Basis / Assumption |
|---|---:|---:|---|
| Delivery & Integration Cost | $10,800 | $3,000 | Internal dev + QA estimate |
| Tangible Coordination Savings | — | $6,750 / yr | 180 changes/yr × 15 min + 250 bookings × 10 min |
| **Simple Payback** | **~2.9 years** | | `$10,800 ÷ ($6,750 - $3,000)` · Break-even in Year 3 |

| Risk ID | Risk Description | L / I | Mitigation & Trigger | Owner |
|---|---|---|---|---|
| `RSK-01` | Calendar API access delayed past Week 3 | Med / High | Build manual CSV import fallback in v1; escalate if unapproved by Day 10 | Lead Analyst |

---

<a id="d-2-2"></a>
### 2.2 Delivery Plan & Schedule

> **Inputs:** Feasibility recommendation & risks from [2.1](#d-2-1); availability from [1.2](#d-1-2) · **Artifact:** Rolling-Wave WBS, Schedule & Decision Log · **Tier & Effort:** Supporting · `2.5–5 h`  
> **Sync upstream when changed:** Update schedule dates and downstream owners whenever [3.1](#d-3-1) adds/removes use cases or [2.1](#d-2-1) risks materialize.  
> **Done when:**
> - [ ] Work breakdown lists action-oriented tasks with owners, reviewers, and inspectable outputs.
> - [ ] Effort (active hours) is separated from calendar duration (including review/approval wait times).
> - [ ] Schedule marks critical-path dependencies, review gates, and provisional dates for open approvals.

![2.2 Composition Map](assets/maps/2.2.svg)

#### Procedure

1. **Build a rolling-wave Work Breakdown Structure (WBS):** Structure Stage 1–5 deliverables as parent items and action-oriented tasks beneath them (`Draft`, `Review`, `Revise`). Keep Stage 3–4 use-case tasks at placeholder level in Stage 2, then expand one set (`3.2`, `3.3`, `4.3`) per modeled use case immediately after [3.1](#d-3-1) locks coverage.
2. **Estimate active effort and calendar duration:** Estimate active hours from comparable work, then map tasks onto calendar dates using real weekly availability and reviewer turnaround. Highlight critical-path handoffs and keep dates marked `Provisional` where an external approval remains open.
3. **Maintain the decision and baseline log:** Record scope, rule, and model changes with date, rationale, affected artifacts, and notified owners. Save dated plan snapshots at stage gates.

![Rolling-Wave Work Breakdown Excerpt](assets/diagrams/wbs-deliverables.svg)

![Milestone Schedule Excerpt](assets/diagrams/gantt-schedule.svg)

#### Copy-ready template: Decision & Scope-Change Log

| Date | Change / Decision | Rationale | Affected Artifacts | Notified Owners |
|---|---|---|---|---|
| `2026-09-22` | Added CSV import fallback (`RSK-01`) | Mitigates pending Academic Calendar API approval | `2.1`, `2.2`, `3.2` (`UC-02`) | Coordinator, Lead Analyst |

---

<a id="stage-3"></a>
## Stage 3: Model behaviour

![Stage 3 Progress](assets/strips/stage-3.svg)

### Modeling primer: use cases and their artifacts

A **use case** is a single sea-level business goal (Elementary Business Process) that an outside primary actor completes in one sitting to achieve a measurable business result. Name each goal with an active **verb + noun** (for example, `UC-02: Revise a booking on date change`). Keep stable goal IDs (`UC-01`, `UC-02`) across all downstream artifacts:

| Artifact | Scope | Example Title |
|---|---|---|
| **Use Case Diagram** (`3.1`) | System-wide actor–goal map | `Use Case Diagram — Accommodated Exam Booking System` |
| **Use Case Narrative** (`3.2`) | Single-goal flows & rules | `Use Case Narrative — UC-02: Revise a booking on date change` |
| **Activity Diagram** (`3.3`) | Single-goal swimlane logic | `Activity Diagram — UC-02: Revise a booking on date change` |
| **Domain Class Diagram** (`4.1`) | System-wide structure (BCE) | `Class Diagram — Accommodated Exam Booking System` |
| **Object State Machine** (`4.2`) | Stateful entity lifecycle | `State Machine — Booking (BookingStatus)` |
| **Sequence Diagram** (`4.3`) | Single-goal object choreography | `Sequence Diagram — UC-02: Revise a booking on date change` |

---

<a id="d-3-1"></a>
### 3.1 Use Case Diagram & Goal Inventory

> **Inputs:** Scope boundary from [1.1](#d-1-1); capabilities (`BR-xx`) & `NFR-xx` from [1.3](#d-1-3) · **Artifact:** UML Use Case Diagram & Traceability Inventory · **Tier & Effort:** Core · `3–5 h`  
> **Sync upstream when changed:** Scope expansions return to [1.1](#d-1-1) and [1.3](#d-1-3); coverage updates trigger [2.2](#d-2-2) schedule expansion.  
> **Done when:**
> - [ ] Every `BR-xx` capability maps to at least one Elementary Business Process (`UC-xx`).
> - [ ] Primary actors sit on the left, supporting actors/external systems on the right, and all goals inside the named boundary.
> - [ ] `«include»` arrows point to the reused use case; `«extend»` arrows point to the base use case with an explicit extension point.
> - [ ] The Use Case Inventory records actors, capabilities, NFRs, artifact links, and modelling status for every in-scope goal.

![3.1 Composition Map](assets/maps/3.1.svg)

#### Procedure

1. **Identify actors relative to the boundary:** List human roles and external systems that initiate goals (primary actors, placed left) or supply data/approvals (supporting actors, placed right). Internal controllers or databases live inside the system boundary and appear later in Stage 4.
2. **Define sea-level goals (`UC-xx`):** Split multi-session workflows along natural actor/time boundaries so each use case represents one complete sitting (e.g., `UC-01 Submit a booking request` by `Student` vs. `UC-02 Revise a booking on date change` by `Instructor`).
3. **Apply `«include»` and `«extend»` cleanly:** Extract shared mandatory sub-behaviour with a dashed `«include»` arrow pointing *to* the included goal (`Verify accommodation profile`). Model conditional optional behaviour with a dashed `«extend»` arrow pointing *to* the base goal (`Escalate capacity conflict` → `UC-02`), naming the extension point.
4. **Build and review the Traceability Inventory:** Populate every in-scope goal in the inventory table below, agree which high-risk goals receive full narrative/activity/sequence models, expand [2.2](#d-2-2) tasks accordingly, and walk the diagram with a domain expert.

![Use Case Diagram — Accommodated Exam Booking System](assets/diagrams/use-case-diagram.svg)

#### Worked example: Full Use Case Traceability Inventory

| UC ID | Use Case Name | Primary / Supporting Actors | `BR` & `NFR` Links | Narrative (`3.2`) | Activity (`3.3`) | Sequence (`4.3`) | Status & Owner |
|---|---|---|---|---|---|---|---|
| `UC-01` | Submit a booking request | **P:** Student · **S:** Coordinator | `BR-01`, `NFR-01`, `NFR-03` | `UC-01 Narrative` | `UC-01 Activity` | `UC-01 Sequence` | Draft · Analyst A |
| `UC-02` | Revise a booking on date change | **P:** Instructor · **S:** Coordinator, Student, `Academic Calendar Service` | `BR-02`, `NFR-01`, `NFR-02`, `NFR-04` | `UC-02 Narrative` | `UC-02 Activity` | `UC-02 Sequence` | Verified · Lead |

---

<a id="d-3-2"></a>
### 3.2 Use Case Narratives

> **Inputs:** Goal row from [3.1](#d-3-1); constraints & `NFR-xx` from [1.3](#d-1-3) · **Artifact:** 11-Section Use Case Narrative per modeled goal · **Tier & Effort:** Core · `3–6 h per use case`  
> **Sync upstream when changed:** Actor or boundary edits update [3.1](#d-3-1); new business rules or data fields sync to [3.3](#d-3-3) and [4.1](#d-4-1).  
> **Done when:**
> - [ ] Trigger, preconditions, and postconditions (success & failure guarantees) are stated explicitly.
> - [ ] Basic Flow steps pair one actor/event action with one clear system response and state any record/status change.
> - [ ] Every Alternative (`AF-x`) and Exception (`EF-x`) flow names its branching step, guard condition, recovery/exit state, and rejoin step.
> - [ ] Relevant `NFR-xx` constraints are linked directly inside the narrative.

![3.2 Composition Map](assets/maps/3.2.svg)

#### Procedure

1. **Complete header and starting conditions:** Copy the exact `UC-xx` ID, name, and actors from [3.1](#d-3-1). Separate **Preconditions** (what must already be true) from the **Trigger** (the initiating actor action or timed/external event). For timed or webhook triggers, state the target record ID and idempotency rule if the event fires twice.
2. **Write the Basic Flow (`BF-1..n`):** Walk the ordinary happy path from trigger to postcondition. Pair one actor action (or system event) with one system response per row, naming key data attributes created or updated.
3. **Write Alternative (`AF-x`) and Exception (`EF-x`) flows:** Branch at explicit `BF` steps. State the guard condition, numbered steps, exact status change (`BookingStatus`), and either the `BF` rejoin step or a clear terminal/escalated state so another person can resume safely.
4. **Lock Postconditions and inline NFRs:** State exact system state and actor notifications for both success and failure endings, and attach applicable `NFR-xx` rules.

#### Self-contained 11-field template & worked example (`UC-02`)

| Field | Worked Specification (`BK-2026-0418` Reference Thread) |
|---|---|
| **1. Use Case ID & Name** | `UC-02: Revise a booking on date change` |
| **2. Description** | Allows an Instructor (or Calendar Service trigger) to move an exam date while atomically re-validating accommodated quiet-room capacity for affected bookings such as `BK-2026-0418`. |
| **3. Actors** | **Primary:** Instructor · **Supporting:** Coordinator, Student, `«system» Academic Calendar Service` |
| **4. Assumptions / Constraints** | `NFR-01` (Instructors see room/time feasibility only; medical details masked); `NFR-02` (`< 2.0 s` slot check); `NFR-04` (audit log required). |
| **5. Preconditions & Trigger** | **Preconditions:** Booking `BK-2026-0418` exists in state `CONFIRMED`. **Trigger:** Instructor submits a revised exam date/time for `BIO-204` (or `Academic Calendar Service` emits a date-change event). |
| **6. Basic Flow (`BF`)** | **BF-1:** Instructor enters `BIO-204` revised date (`2026-10-21 09:00`). → System locates affected bookings (`BK-2026-0418`) and verifies `AccommodationProfile` (`+50% time, quiet room`).<br>**BF-2:** System queries `RoomSlot` availability for the new date/time. *(Branch `AF-1`, `EF-1`)*<br>**BF-3:** System reserves the quiet-room slot, updates `BK-2026-0418.examDate`, keeps status `CONFIRMED`, and writes audit log (`NFR-04`).<br>**BF-4:** System sends confirmed sitting notice to `Student` and updates `Coordinator` room schedule in parallel.<br>**BF-5:** System displays `CONFIRMED` summary to `Instructor`. |
| **7. Alternative Flows (`AF`)** | **AF-1 — Coordinator assigns alternate quiet room** *(Branches at `BF-2` when `[!slotAvailable]` in primary room)*:<br>**AF-1.1:** System marks `BK-2026-0418` as `REVISION_REQUIRED` and notifies `Coordinator`.<br>**AF-1.2:** `Coordinator` selects an alternate quiet room (`[altRoomAssigned]`); system re-checks slot and **rejoins `BF-3`**. |
| **8. Exception Flows (`EF`)** | **EF-1 — No quiet room available (`[noRoom]`)** *(Branches at `AF-1.2`)*:<br>**EF-1.1:** System retains `REVISION_REQUIRED`, logs conflict ticket for `Coordinator` manual escalation, and notifies `Instructor` & `Student` that the sitting requires manual scheduling. Ends in `REVISION_REQUIRED`. |
| **9. Included Use Cases** | `Verify accommodation profile` (invoked at `BF-1`). |
| **10. Postconditions** | **Success:** `BK-2026-0418` holds revised `examDate`, reserved `RoomSlot`, and `CONFIRMED` status; Student and Coordinator notified.<br>**Failure:** `BK-2026-0418` holds `REVISION_REQUIRED` with an active escalation owner; original confirmed slot is released only after reassignment. |
| **11. Open Rules & Author** | **Notes:** Confirm automated cutoff window (e.g., `< 48 h` before exam) with Service Manager. · **Author:** Lead Analyst. |

---

<a id="d-3-3"></a>
### 3.3 Activity Diagrams

> **Inputs:** Basic, Alternative, and Exception flows from [3.2](#d-3-2) · **Artifact:** UML 2.5.1 Swimlane Activity Diagram per modeled goal · **Tier & Effort:** Core · `2–4 h per use case`  
> **Sync upstream when changed:** Update [3.2](#d-3-2) whenever tracing exposes a missing branch, handoff, or exit state.  
> **Done when:**
> - [ ] Swimlanes match declared actors/system in [3.1](#d-3-1) and are ordered to minimize line crossings.
> - [ ] Every DecisionNode has mutually exclusive `[guard]` conditions; every MergeNode is an unlabeled empty diamond (`◇`).
> - [ ] Parallel work uses `Fork/Join` bars; loops have a bounded exit; every narrative path traces to `ActivityFinal` (`◉`) or `FlowFinal` (`⊗`).

![3.3 Composition Map](assets/maps/3.3.svg)

#### Procedure

1. **Map actions to swimlanes:** Extract every action from `BF`, `AF`, and `EF` in [3.2](#d-3-2) and place each in the responsible actor or `Booking System` lane. Order adjacent lanes by handoff frequency (e.g., `Instructor & Student | Booking System | Coordinator`) to avoid crossing lines.
2. **Apply UML 2.5.1 control nodes cleanly:**
   - Start from a single filled `InitialNode` (`●`).
   - Place an **unlabeled empty MergeNode (`◇`)** before any action or check that a loop can re-enter (`DecisionNode` has only one incoming edge).
   - Label every outgoing edge from a `DecisionNode` with bracketed guards (`[slotAvailable]` / `[else]`).
   - Use heavy `Fork` and `Join` bars for genuine concurrent steps (such as notifying `Student` and updating `Coordinator` schedules simultaneously).
   - Show key data handoffs with square-cornered `Object Flow` boxes (`Booking [CONFIRMED]`).
   - End the main process with a bullseye `ActivityFinal` (`◉`), and end isolated sub-branches (such as manual conflict escalation) with a `FlowFinal` (`⊗`).
3. **Trace every narrative step:** Walk `BF-1..5`, `AF-1`, and `EF-1` across the diagram to confirm 100% parity with [3.2](#d-3-2).

![Activity Diagram — UC-02 Revise a booking on date change](assets/diagrams/activity-uc02.svg)

---

<a id="stage-4"></a>
## Stage 4: Design structure and interactions

![Stage 4 Progress](assets/strips/stage-4.svg)

Translate behavioural flows into cohesive object responsibilities, legal state lifecycles, and exact message sequences.

<a id="d-4-1"></a>
### 4.1 Domain Class Diagram (BCE)

> **Inputs:** Narratives from [3.2](#d-3-2) and Activity handoffs from [3.3](#d-3-3) · **Artifact:** UML 2.5.1 Class Diagram (BCE) · **Tier & Effort:** Core · `4–8 h (+1–2 h per extra complex UC)`  
> **Sync upstream when changed:** Missing business attributes/rules sync back to [3.2](#d-3-2); operation signature changes sync immediately with [4.3](#d-4-3).  
> **Done when:**
> - [ ] Classes are cleanly separated into `«boundary»`, `«control»`, and `«entity»` stereotypes using GRASP heuristics.
> - [ ] All attributes are private (`-`), all public operations are (`+`), and every item uses uniform `name : Type` syntax.
> - [ ] Stateful fields use `«enumeration»` types (e.g., `BookingStatus`), and associations carry multiplicities + reading-direction `▶`.
> - [ ] Navigable associations support every object lookup required in [4.3](#d-4-3).

![4.1 Composition Map](assets/maps/4.1.svg)

#### Procedure

1. **Separate Boundary, Control, and Entity (BCE) classes:** Identify persistent domain concepts (`«entity» Booking`, `Student`, `AccommodationProfile`, `RoomSlot`), UI/API entry points (`«boundary» BookingPortal`), and workflow coordinators (`«control» BookingController`).
2. **Assign responsibilities using GRASP heuristics:**
   - **Information Expert:** Place operations on the class that owns the required data (`Booking.reviseDate()`, `AccommodationProfile.isEligible()`).
   - **Controller:** Route external actor requests through a dedicated controller (`BookingController.reviseBooking()`) to keep entities decoupled from UI protocols.
   - **Low Coupling:** Model `BookingStatus` as an explicit `«enumeration»` rather than an unconstrained string.
3. **Define attributes, operations, and relationships uniformly:** Use private `-` visibility on attributes, public `+` visibility on operations, and consistent `name : Type` notation throughout. Read every association in both directions to set exact multiplicities (`1`, `0..1`, `0..*`), add reading-direction triangles (`▶`), use filled-diamond composition (`◆──`) only for strict lifetime ownership (`Student ◆── AccommodationProfile`), and ensure navigable arrows (`──>`) exist wherever a controller must look up an entity (`BookingController ──> Booking`).

![Domain Class Diagram (BCE) — Accommodated Exam Booking System](assets/diagrams/class-diagram.svg)

---

<a id="d-4-2"></a>
### 4.2 Object State Machine

> **Inputs:** Stateful entity classes & `«enumeration»` types from [4.1](#d-4-1); status transitions from [3.2](#d-3-2) · **Artifact:** UML 2.5.1 State Machine Diagram · **Tier & Effort:** Core · `2–3 h per stateful entity`  
> **Sync upstream when changed:** Any newly discovered state or guard updates `BookingStatus` in [4.1](#d-4-1) and `alt` branches in [4.3](#d-4-3).  
> **Done when:**
> - [ ] Every state name matches the `«enumeration»` in [4.1](#d-4-1) 1:1.
> - [ ] Every transition names its triggering operation and `[guard]` condition.
> - [ ] Terminal states (`CANCELLED`) connect cleanly to a `FinalState` (`◉`), and unreachable or dead-end states are resolved.

![4.2 Composition Map](assets/maps/4.2.svg)

#### Procedure

1. **Select stateful entities:** Model a State Machine for each entity whose behaviour depends on its lifecycle state (for the reference case, `Booking`).
2. **Lock states to the Class Diagram enum:** Place one rounded state node for each literal in `BookingStatus` (`DRAFT`, `PENDING_REVIEW`, `CONFIRMED`, `REVISION_REQUIRED`, `CANCELLED`).
3. **Label every transition with `event [guard]`:** Connect states using the exact operation names from [4.1](#d-4-1) (e.g., `submit()`, `approve()`, `reviseDate(slot) [slotAvailable]`, `reviseDate(slot) [!slotAvailable]`, `confirm() [altRoomAssigned]`, `cancel()`).

![Object State Machine — Booking Lifecycle](assets/diagrams/state-machine-booking.svg)

---

<a id="d-4-3"></a>
### 4.3 Sequence Diagrams

> **Inputs:** Narratives from [3.2](#d-3-2); BCE classes & operations from [4.1](#d-4-1); state guards from [4.2](#d-4-2) · **Artifact:** UML 2.5.1 Sequence Diagram per modeled goal · **Tier & Effort:** Core · `3–5 h per use case`  
> **Sync upstream when changed:** Unowned calls go straight to [4.1](#d-4-1); changed business steps update [3.2](#d-3-2) and [3.3](#d-3-3).  
> **Done when:**
> - [ ] Primary/supporting actors are drawn as stick figures; internal objects use `instance:Class` BCE lifelines.
> - [ ] Activation bars show active execution; synchronous calls use filled arrowheads, async signals use open arrowheads, and replies use dashed arrows.
> - [ ] Every called operation exists 1:1 on the receiving class in [4.1](#d-4-1) with navigable lookup visibility.
> - [ ] Conditional (`alt`/`opt`) and repeated (`loop`) paths use UML combined fragments matching [3.2](#d-3-2) and [3.3](#d-3-3).

![4.3 Composition Map](assets/maps/4.3.svg)

#### Procedure

1. **Establish lifelines and lookup table:** List the initiating actor (`Instructor`), `«boundary»` (`portal:BookingPortal`), `«control»` (`ctrl:BookingController`), and `«entity»` instances (`bk:Booking`, `slot:RoomSlot`), plus any notified supporting actor (`Coordinator`).
2. **Trace ordered messages and object lookup:** Start from the narrative trigger (`promptRevision("BK-2026-0418")`). Show explicit entity lookup (`findById("BK-2026-0418")`) before invoking operations on `bk:Booking`.
3. **Add activation bars and Combined Fragments:** Draw vertical activation rectangles during active processing. Wrap conditional paths in an `alt` frame (`[slotAvailable]` vs. `[else]`), optional paths in `opt`, and repetitions in `loop [guard]`. Use filled arrowheads (`▶`) for synchronous calls, open arrowheads (`>`) for asynchronous notifications (`notifyConflictAsync`), and dashed arrows (`<--`) for return values.
4. **Verify Class↔Sequence parity:** Confirm every message signature matches an operation in [4.1](#d-4-1) and every state transition matches [4.2](#d-4-2).

![Sequence Diagram — UC-02 Revise a booking on date change](assets/diagrams/sequence-uc02.svg)

---

<a id="stage-5"></a>
## Stage 5: Verify and hand over

![Stage 5 Progress](assets/strips/stage-5.svg)

Execute the cross-model audit **first** so all contradictions are resolved before assembling the final cover, table of contents, executive brief, and handover record.

<a id="d-5-1"></a>
### 5.1 Cross-Model Verification & Impact Traceability

> **Inputs:** All deliverables from Stages 1–4 (`1.1`–`4.3`) · **Artifact:** 6-Invariant Audit Log & Benefit Trace Matrix · **Tier & Effort:** Core · `3–5 h`  
> **Sync upstream when changed:** Fix any contradiction directly in its owning Stage 1–4 deliverable before moving to [5.2](#d-5-2).  
> **Done when:**
> - [ ] All 6 Mechanical Invariants pass across every modeled use case (`UC-01`, `UC-02`).
> - [ ] Every `BR-xx` capability and `NFR-xx` attribute traces to supporting design mechanisms and target outcomes.
> - [ ] Post-launch evaluation metrics, baselines, owners, and review dates are assigned.

![5.1 Composition Map](assets/maps/5.1.svg)

#### Procedure

1. **Run the 6-Invariant Cross-Model Audit:** Walk one happy path and one exception path (`UC-02` `BF` + `EF-1`) end-to-end across `1.3 → 3.1 → 3.2 → 3.3 → 4.1 → 4.2 → 4.3`:
   - **Invariant 1 (`1.3 ↔ 3.1`):** Every `BR-xx` maps to a named `UC-xx`.
   - **Invariant 2 (`3.1 ↔ 3.3`):** Every Activity swimlane matches a declared actor or system boundary.
   - **Invariant 3 (`3.2 ↔ 3.3`):** Every Narrative `AF`/`EF` aligns 1:1 with a guarded Activity branch and exit state.
   - **Invariant 4 (`4.3 ↔ 4.1`):** Every Sequence call matches a public class operation and navigable association.
   - **Invariant 5 (`4.2 ↔ 4.1/4.3`):** Every status update uses a legal `BookingStatus` literal and guarded transition.
   - **Invariant 6 (`4.x ↔ 1.1/5.1`):** Every core design decision traces forward to an observable operational benefit.
2. **Build the Benefit Traceability Matrix:** Connect each target outcome from [1.1](#d-1-1) and [1.3](#d-1-3) to its exact design mechanism, baseline metric, and post-launch evaluation owner.
3. **Assign remaining in-scope goals:** List any in-scope use cases deferred from detailed Stage 3–4 modelling with the specific trigger or approval required before their design begins.

#### Worked example: Mechanism-to-Benefit Trace Matrix (`BK-2026-0418`)

| Target Outcome (`1.1`/`1.3`) | Supporting Design Mechanism (`3.x`/`4.x`) | Baseline & Target | Evaluation Owner & Date |
|---|---|---|---|
| Eliminate split-notice booking mismatches | Single `bookingId` (`BK-2026-0418`), `Booking.reviseDate()`, parallel `Fork` notifications | Baseline: 3–5 days reconciliation → Target: `< 4 h` (95% of cases) | Test Centre Service Manager · 60 days post-pilot |
| Protect student medical privacy (`NFR-01`) | `AccommodationProfile` masked to time/room attributes on `BookingPortal` | 0 unauthorized medical-field disclosures | Privacy Officer · Pre-launch gate |

---

<a id="d-5-2"></a>
### 5.2 Package Assembly & Executive Brief

> **Inputs:** Audited deliverables from Stages 1–4 and Verification Log from [5.1](#d-5-1); sponsor details from [1.3](#d-1-3) · **Artifact:** Issued Package (Cover, Auto-TOC, Executive Decision Brief) · **Tier & Effort:** Packaging · `1.5–3 h`  
> **Done when:**
> - [ ] Package carries consistent project name, revision tag, issue date, and author/sponsor metadata across all files.
> - [ ] Table of Contents and figure captions are auto-generated from verified headings and inspected in the exported PDF.
> - [ ] One-page Executive Decision Brief states the problem, recommendation, open conditions, and exact decision requested.

![5.2 Composition Map](assets/maps/5.2.svg)

#### Procedure

1. **Assemble the verified package in stage order:** Compile `1.1` through `5.1`, attach editable diagram sources alongside rendered figures, and apply uniform version metadata (`Revision`, `Issue Date`, `Issue Purpose`).
2. **Generate navigation and inspect the export:** Build the Table of Contents and List of Figures automatically from heading styles and figure captions. Open the exported PDF to verify readable labels, intact vector diagrams, and working internal links.
3. **Write the 1-Page Executive Decision Brief:** Address the authorizing sponsor, summarize the business need and expected value, state the feasibility recommendation and remaining open conditions (with owners), and request one explicit decision (such as API approval or Pilot Go-Ahead).

#### Copy-ready template: 1-Page Executive Decision Brief

```markdown
## Executive Decision Brief — Accommodated Exam Booking System (Rev 1.0)
- **To:** Test Centre Service Manager (Sponsor) & IT Registrar · **From:** Lead Systems Analyst · **Date:** 2026-10-01
- **Decision Requested:** Authorize Academic Calendar Service read-API credentials (`RSK-01`) and approve v1 Pilot Build.
- **Problem & Scope:** Eliminate 3–5 day reconciliation delays on exam date changes (e.g., BK-2026-0418) across `UC-01` & `UC-02`.
- **Feasibility & Value:** 2.9-year payback (~45 coordinator hrs/yr saved); all 6 cross-model invariants verified (`5.1`).
- **Open Conditions & Owners:** IT Registrar API key (`Due: Week 3`); 48-hour cutoff policy rule (`Owner: Service Manager`).
```

---

<a id="d-5-3"></a>
### 5.3 Handover & Ownership Transfer

> **Inputs:** Exported package from [5.2](#d-5-2); open-risk owners from [2.1](#d-2-1) and evaluation schedule from [5.1](#d-5-1) · **Artifact:** Signed Handover & Ownership Record · **Tier & Effort:** Core · `1–2 h`  
> **Done when:**
> - [ ] Receiving owner has verified access to both the issued package and editable diagram sources.
> - [ ] Every open condition, risk, and post-launch benefit evaluation has a named owner and due date.
> - [ ] Delivery status (`Accepted`, `Accepted with Conditions`, or `Revisions Requested`) is signed and dated.

![5.3 Composition Map](assets/maps/5.3.svg)

#### Procedure

1. **Verify access and conduct a live walkthrough:** Confirm the receiving lead can open the issued PDF, Markdown/document files, and editable diagram sources. Walk through scope boundaries, `UC-01`/`UC-02` flows, NFR constraints, and open conditions.
2. **Transfer open items and evaluation ownership:** Confirm named owners and target dates for every unresolved risk (`RSK-01`), pending approval, and post-launch benefit review (`5.1`).
3. **Record formal sign-off:** Log the delivered revision, recipient, date, and explicit acceptance status, and update the delivery plan ([2.2](#d-2-2)) with the next-phase owner.

#### Copy-ready template: Handover Sign-Off Record

| Item | Recorded Value |
|---|---|
| **Package & Revision** | Accommodated Exam Booking System — Definition & Design Package `Rev 1.0` |
| **Delivered By / To** | Lead Systems Analyst → Test Centre Service Manager & Implementation Lead |
| **Editable Sources Verified** | Yes (`Exam_Booking_Design_Package.md`, `assets/diagrams/*.svg`, tracker snapshot) |
| **Open Owners Confirmed** | `RSK-01` API Key (IT Registrar) · 60-Day Benefit Review (Service Manager) |
| **Acceptance Status & Date** | `Accepted with Conditions (API key pending Week 3)` · `2026-10-01` |

---

<a id="reference-standards"></a>
## Reference standards and further reading

- **Dennis, A., Wixom, B. H., & Tegarden, D.** *Systems Analysis and Design: An Object-Oriented Approach with UML* (8th ed., Wiley) — System Request, Feasibility Dimensions, Use Case, Activity, Class, and Sequence modeling: https://www.wiley.com/en-us/Systems+Analysis+and+Design%3A+An+Object-Oriented+Approach+with+UML%2C+8th+Edition-p-9781119803782
- **Object Management Group (OMG).** *Unified Modeling Language (UML) Specification v2.5.1* — Formal notation for Use Case, Activity, Class, State Machine, and Sequence diagrams: https://www.omg.org/spec/UML/2.5.1/
- **Cockburn, A.** *Writing Effective Use Cases* (Addison-Wesley) — Sea-level Elementary Business Process granularity, preconditions, triggers, and extension flows: https://alistair.cockburn.us/writing-effective-use-cases/
- **Larman, C.** *Applying UML and Patterns* (3rd ed., Prentice Hall) — Boundary–Control–Entity (BCE) layering and GRASP responsibility assignment: https://www.craiglarman.com/wiki/index.php?title=Book_Applying_UML_and_Patterns
- **IEEE.** *ISO/IEC/IEEE 29148:2018 Systems and Software Engineering — Requirements Engineering* — Atomic, testable functional and non-functional requirement quality criteria: https://standards.ieee.org/ieee/29148/6937/
- **IIBA.** *A Guide to the Business Analysis Body of Knowledge (BABOK v3)* — Business case framing, elicitation, and requirements traceability: https://www.iiba.org/career-resources/a-business-analysis-body-of-knowledge-babok-guide/
- **W3C.** *Web Content Accessibility Guidelines (WCAG) 2.1* — Accessibility compliance standards for user-facing systems: https://www.w3.org/TR/WCAG21/
- **Association for Project Management (APM).** *APM Body of Knowledge & Glossary* — Business case, scope management, WBS, effort vs. duration, benefits management, and project handover: https://www.apm.org.uk/resources/glossary/
- **Project Management Institute (PMI).** *Project Sponsor Responsibilities & Communications Guidance* — Sponsor authority and stakeholder governance: https://www.pmi.org/learning/library/duties-effective-project-sponsor-responsibilities-4469

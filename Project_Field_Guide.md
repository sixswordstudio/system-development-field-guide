# Project Field Guide

![Project Field Guide Cover](assets/cover.svg)

## Start here

Keep this guide open beside your project files. Each deliverable fits cleanly on one or two pages, builds on what you already wrote, and moves your project forward one calm step at a time.

### What this guide covers

This guide walks you through **Systems Analysis and Object-Oriented Design**—from framing an operational problem to handing over a verified design package. You bound your project to **no more than 6 use cases** and **no more than 6 classes** so your team stays focused and finishes cleanly. Visual UI screens, database tables, and code implementation follow in their own later phase.

### Set up your workspace once

Prepare three simple places before you begin Stage 1:

1. **One shared folder:** Store your written deliverables and editable diagram files in one place.
2. **One task list:** Track deliverables `1.1` through `5.3` with owners and target dates.
3. **One notes log:** Keep stakeholder answers, open questions, and baseline facts together so every claim points to a real source.

### The five stages at a glance

| Stage | Deliverables | What you produce |
|---|---|---|
| **1. Frame the problem** | [1.1 Business Case](#d-1-1) · [1.2 Team Charter](#d-1-2) · [1.3 System Request](#d-1-3) | A clear problem, team rules, and a five-part System Request |
| **2. Validate and plan** | [2.1 Feasibility Analysis](#d-2-1) · [2.2 Project Plan](#d-2-2) | A five-area feasibility check, risk list, and realistic schedule |
| **3. Model behaviour** | [3.1 Use Case Diagram](#d-3-1) · [3.2 Use Case Narrative](#d-3-2) · [3.3 Activity Diagram](#d-3-3) | Up to 6 use cases, full narrative flows, and swimlane activities |
| **4. Design structure** | [4.1 Class Diagram](#d-4-1) · [4.2 State Machine](#d-4-2) · [4.3 Sequence Diagram](#d-4-3) | CRC cards, up to 6 classes, object states, and sequence messages |
| **5. Verify and hand over** | [5.1 Verify & Impact](#d-5-1) · [5.2 Package & Intro Memo](#d-5-2) · [5.3 Final Report & Handover](#d-5-3) | Aligned models, KPI impact trace, intro memo, and signed handover |

### Deliverable index and effort guide

Use priority tiers to pace your energy: **Core** deliverables define the system, **Supporting** deliverables coordinate your team, and **Packaging** deliverables prepare the final handoff. Effort ranges cover active drafting and one review (excluding calendar wait time). A typical package takes **44–84 hours** of active work (`30–56 h` fixed + `7–14 h` per modeled use case).

| ID | Deliverable | Tier | Active Effort |
|---|---|---|---:|
| `1.1` | [Business Case & Scope Boundary](#d-1-1) | Core | 3–6 h |
| `1.2` | [Team Charter & Working Agreement](#d-1-2) | Supporting | 2–4 h |
| `1.3` | [System Request](#d-1-3) | Core | 4–8 h |
| `2.1` | [Feasibility Analysis](#d-2-1) | Core | 5–10 h |
| `2.2` | [Project Plan](#d-2-2) | Supporting | 2–4 h |
| `3.1` | [Use Case Diagram & Inventory](#d-3-1) | Core | 3–5 h |
| `3.2` | [Use Case Narrative](#d-3-2) | Core | 3–6 h per use case |
| `3.3` | [Activity Diagram](#d-3-3) | Core | 2–4 h per use case |
| `4.1` | [Class Diagram (CRC to UML)](#d-4-1) | Core | 4–7 h |
| `4.2` | [State Machine Diagram](#d-4-2) | Core | 2–3 h |
| `4.3` | [Sequence Diagram](#d-4-3) | Core | 2–4 h per use case |
| `5.1` | [Verify Alignment & Impact](#d-5-1) | Core | 2.5–4 h |
| `5.2` | [Package Assembly & Intro Memo](#d-5-2) | Packaging | 1.5–3 h |
| `5.3` | [Final Report & Handover](#d-5-3) | Core | 1–2 h |

### Identifier cheat sheet

| Prefix | Meaning | Example |
|---|---|---|
| `1.1`–`5.3` | Deliverable section in this guide | `3.2 Use Case Narrative` |
| `BR-xx` | Business requirement (functional) | `BR-03: Bulk-accept or update test details` |
| `NFR-xx` | Non-functional requirement | `NFR-01: Role-scoped accommodation privacy` |
| `UC-xx` | Use case goal (verb + noun) | `UC-03: Update or Bulk-Accept Test Details` |
| `BF` / `AF` / `EF` | Narrative Basic, Alternative, and Exception flows | `BF-1..5`, `AF-1`, `EF-1` |
| `RSK-xx` | Risk entry in Feasibility & Handover | `RSK-01: DC Connect READ access delay` |
| `obj:Class` | Object lifeline in a Sequence Diagram | `bk:TestBooking` |

### Worked reference case: Happy Path Test Centre Automator

Every worked example in this guide follows one connected case: the **Happy Path Test Centre Automator**. Today, students with accommodations must remember each test and manually trigger a booking, which creates avoidable stress and keeps Test Centre use low. Happy Path flips the default: it enrolls eligible students automatically (with an opt-out option), pulls test rosters nightly from **DC Connect**, checks accommodation rules from **ASC**, and treats **non-action as the positive confirmation trigger**.

The system stays calm and bounded with **5 use cases** (`UC-01` to `UC-05`) and **6 domain classes** (`Student`, `AccommodationProfile`, `CourseTest`, `TestBooking`, `Professor`, `TestCentreRoom`).

![How the Pieces Fit Together](assets/diagrams/document-map.svg)

---

<a id="stage-1"></a>
## Stage 1: Frame the problem

Start with a real problem you can observe. Write down the facts, set a clear version 1 boundary, agree how your team works together, and capture the need in a five-part System Request.

<a id="d-1-1"></a>
### 1.1 Business Case & Scope Boundary

![Position: 1.1](assets/strips/1.1.svg)

> **Inputs:** Project idea and one observed occurrence · **Artifact:** Business Case & Scope Statement · **Tier & Effort:** Core · `3–6 h`  
> **Keep in sync:** Update `1.1` first whenever discovery changes the problem or boundary, then update [1.3](#d-1-3) and [3.1](#d-3-1).  
> **Done when:**
> - [ ] You documented one real occurrence with a named interview, observation, or log source.
> - [ ] You listed what version 1 includes, what it excludes, and which roles or systems take part.
> - [ ] You stated target outcomes with a known baseline or a named person to collect it.
> - [ ] You compared at least two response options, including a process-only option.

![1.1 Composition Map](assets/maps/1.1.svg)

#### Steps

1. **Follow one real occurrence:** Ask someone who does the work to walk you through a single case from start to finish. Record what information they needed and where they waited or repeated steps.
2. **Describe the operational problem:** Explain the current difficulty, who it affects, and why it matters in one plain paragraph. Separate observed facts from solution ideas.
3. **Set the version 1 boundary:** Name the start and end of the process, the people and external systems involved, and what stays out of scope for now. Confirm scope priority with your business contact.
4. **Define outcomes and compare options:** State the improvement in plain operational terms (such as higher student use or fewer missed bookings). Compare keeping the current process, changing the workflow without software, and building the proposed system.

![Current Friction vs. Happy Path Default](assets/diagrams/problem-flow.svg)

![System Context and Version 1 Scope Boundary](assets/diagrams/scope-boundary.svg)

#### Copy-ready template: Business Case Summary

```markdown
## 1.1 Business Case & Scope Boundary
- **Observed Occurrence & Source:** Students with executive-function accommodations miss Test Centre booking windows when they must manually initiate every request (Coordinator interview).
- **Operational Problem:** Manual triggers keep Test Centre usage low and add administrative load on students and professors.
- **v1 In-Scope:** Auto-schedule tests from DC Connect (`UC-01`), opt-out confirmation (`UC-02`), professor bulk-accept and date updates (`UC-03`), check-in (`UC-04`), role-scoped status view (`UC-05`).
- **v1 Out-of-Scope:** Exam grading, course timetabling, and medical documentation intake (handled by ASC).
- **Target Outcome & Baseline:** Increase eligible student Test Centre bookings over current term baseline (owner: Test Centre Coordinator).
- **Options Compared:** (A) Status quo; (B) Email reminder checklist; (C) Happy Path Test Centre Automator [Recommended].
```

---

<a id="d-1-2"></a>
### 1.2 Team Charter & Working Agreement

![Position: 1.2](assets/strips/1.2.svg)

> **Inputs:** Scope boundary and initial contact from [1.1](#d-1-1) · **Artifact:** Team Charter & Working Agreement · **Tier & Effort:** Supporting · `2–4 h`  
> **Keep in sync:** Update `1.2` whenever team roles, availability, or decision routes change.  
> **Done when:**
> - [ ] You assigned a named owner and reviewer to every deliverable (`1.1`–`5.3`).
> - [ ] You recorded each person's skills, weekly hours, and external wait constraints.
> - [ ] Everyone named agreed to the five working rules and recorded the date.

![1.2 Composition Map](assets/maps/1.2.svg)

#### Steps

1. **Assign owners and reviewers:** List who drafts, who answers business questions, who reviews, and who approves. Log any unfilled external role in the governance table with a target date.
2. **Check capability and time:** Match tasks to each contributor's real skills and weekly hours. Separate active work hours from calendar wait time for outside replies.
3. **Agree on five working rules:**
   - **Sources of truth:** One shared folder, one task list, one notes log.
   - **Decision route:** Who approves scope and business rules, and who unblocks delays over 48 hours.
   - **Review rhythm:** One weekly check-in slot and a backup reviewer.
   - **Change handling:** How you record edits and tell downstream owners.
   - **Tie-breaker:** One named person who settles deadlocks.
4. **Record agreement:** Share the charter with everyone named and log who agreed, when, and which version they reviewed.

#### Copy-ready template: Team Governance Table

| Deliverable Area | Owner | Reviewer | Weekly Time | Decision / Escalation |
|---|---|---|---|---|
| Stages 1–2 Framing | Lead Analyst | Coordinator | 10 h/wk | Department Sponsor |
| Stages 3–5 Models & Handover | Systems Analyst | Lead Analyst | 12 h/wk | Coordinator (rules) |

---

<a id="d-1-3"></a>
### 1.3 System Request

![Position: 1.3](assets/strips/1.3.svg)

> **Inputs:** Problem, boundary, and outcomes from [1.1](#d-1-1); decision route from [1.2](#d-1-2) · **Artifact:** Five-Part System Request · **Tier & Effort:** Core · `4–8 h`  
> **Keep in sync:** Fix factual problem changes in [1.1](#d-1-1) first, then carry updated requirements into [3.1](#d-3-1) and [3.2](#d-3-2).  
> **Done when:**
> - [ ] You named the Project Sponsor and marked sponsorship and approvals as `Confirmed` or `Pending`.
> - [ ] You wrote a business-facing Business Need that the sponsor recognizes.
> - [ ] Every Functional Requirement answers the five testable questions and every Non-Functional Requirement states a clear quality rule.
> - [ ] You explained both Tangible and Intangible Business Value and listed Special Issues & Constraints.

![1.3 Composition Map](assets/maps/1.3.svg)

#### Steps

1. **Project Sponsor:** Name the person whose business decision the request represents. State whether sponsorship and outside approvals are `Confirmed` or `Pending`, and name who approves scope cuts if separate.
2. **Business Need:** Write a short paragraph from the business perspective showing why the change matters and what friction it removes.
3. **Business Requirements (Functional & Non-Functional):**
   - **Functional Requirements (`BR-xx`):** Make every requirement testable by answering five questions: *(1) Who is the actor or trigger? (2) What action does the system take? (3) What object or data returns? (4) What is the result? (5) What conditions apply?* Keep separate concerns in separate requirements.
   - **Non-Functional Requirements (`NFR-xx`):** State clear rules for privacy, accessibility, speed, and reliability (for example: *"Just in time, just enough, just for me"*).
4. **Business Value (Tangible & Intangible):** List measurable savings (such as fewer manual hours) as **Tangible Value**, and list confidence, equity, student success, and reduced stress as **Intangible Value**.
5. **Special Issues & Constraints:** Record fixed deadlines, external data sources (`DC Connect`, `ASC`), and open questions for Stage 2.

#### Worked example: Happy Path System Request

| Section | Worked Specification |
|---|---|
| **1. Project Sponsor** | Test Centre Lead (`Confirmed` for analysis); Department of Accessibility & IT Delivery approvals (`Pending`) |
| **2. Business Need** | Manual booking steps keep Test Centre usage low and overload students with executive-function exceptionalities. Automating defaults lets eligible students receive passive accommodation support while keeping full control to adjust or opt out. |
| **3. Business Requirements** | **Functional:**<br>`BR-01`: System pulls enrolled tests nightly from `DC Connect` and creates `Auto-Scheduled` bookings.<br>`BR-02`: Student opts out before the deadline, or non-action confirms the booking.<br>`BR-03`: Professor bulk-accepts a class or updates a test date, and the system re-checks room seats.<br>**Non-Functional:**<br>`NFR-01` (Privacy): Professors see accommodation time/room needs only; medical details stay hidden.<br>`NFR-02` (UX & Accessibility): Student and professor views follow *"Just in time, just enough, just for me"* and meet accessibility standards. |
| **4. Business Value** | **Tangible:** Reduces manual booking actions for students, professors, and Test Centre staff.<br>**Intangible:** Increases equitable access, reduces student anxiety, and strengthens institutional support for accommodations. |
| **5. Special Issues & Constraints** | Requires READ access to `DC Connect` for test dates/rosters and `ASC` for valid accommodation rules; nightly sync must avoid duplicate bookings when professors toggle dates. |

---

<a id="stage-2"></a>
## Stage 2: Validate and plan

Check whether the proposal is practical across all five feasibility areas before you invest heavy modelling time. Then turn what you know into a realistic plan.

<a id="d-2-1"></a>
### 2.1 Feasibility Analysis

![Position: 2.1](assets/strips/2.1.svg)

> **Inputs:** System Request from [1.3](#d-1-3); team skills and time from [1.2](#d-1-2) · **Artifact:** Five-Area Feasibility Analysis & Risk List · **Tier & Effort:** Core · `5–10 h`  
> **Keep in sync:** Update scope or open conditions in [1.1](#d-1-1) and [1.3](#d-1-3) whenever feasibility reveals a limit or phased option.  
> **Done when:**
> - [ ] You assessed all five feasibility areas with concrete evidence and named owners for open gaps.
> - [ ] You checked every external system connection and separated verified access from mocks.
> - [ ] You compared honest cost, effort, and value using observed baselines and documented estimates.
> - [ ] You logged top risks with mitigations and issued one clear recommendation.

![2.1 Composition Map](assets/maps/2.1.svg)

#### Steps

1. **Knowledge of the Service Process:** Walk through an ordinary case and a hard case with the people who run the service. Log any unclear rules (such as opt-out deadlines) and name who will confirm them.
2. **Technology Capability:** List the technologies and interfaces your proposal uses, and check who on the team knows them. Run a small `2–4 h` check on any unfamiliar piece.
3. **Size & Complexity:** Keep the design bounded to **no more than 6 use cases** and **no more than 6 classes**. Compare that size against your team's available hours and note what you could phase if time tightens.
4. **Compatibility & Access:** Check every external handoff (`Source → Destination`, required data, interface format, and access owner). Separate verified access from simulated formats while approvals are pending.
5. **Organizational Use & Support:** Confirm with staff and managers what work shifts, what training is needed, and who owns daily operation after launch.
6. **Cost, Value, Risks & Recommendation:** Compare expected effort/cost against tangible and intangible value using only evidence you actually have, log key risks, and recommend **Proceed**, **Phase Scope**, **Investigate First**, or **Stop**.

#### Worked examples: Compatibility Handoff & Risk Row

| Handoff | Source → Destination | Required Data | Access Status |
|---|---|---|---|
| Nightly Roster & Test Sync | `DC Connect` → Happy Path | `studentId`, `courseCode`, `testId`, `testDate` | READ API (`Pending` IT approval; mock JSON used for design) |
| Accommodation Rules | `ASC DB` → Happy Path | `profileId`, `extraTimePct`, `quietRoom` | READ view (`Pending` ASC sign-off) |

| Risk ID | Risk | Likelihood / Impact | Mitigation & Owner |
|---|---|---|---|
| `RSK-01` | `DC Connect` READ access takes longer than planned | Med / High | Design against a documented CSV/JSON export fallback; IT Liaison follows up weekly |

---

<a id="d-2-2"></a>
### 2.2 Project Plan

![Position: 2.2](assets/strips/2.2.svg)

> **Inputs:** Feasibility recommendation from [2.1](#d-2-1); team availability from [1.2](#d-1-2) · **Artifact:** Work List, Schedule & Decision Log · **Tier & Effort:** Supporting · `2–4 h`  
> **Keep in sync:** Update the work list and dates whenever [3.1](#d-3-1) locks your use case list or a decision changes scope.  
> **Done when:**
> - [ ] You broke deliverables into action-oriented tasks (`Write`, `Draw`, `Review`, `Revise`) with named owners.
> - [ ] You separated active effort hours from calendar duration and review wait time.
> - [ ] You logged decisions and scope changes with dates, reasons, and notified owners.

![2.2 Composition Map](assets/maps/2.2.svg)

#### Steps

1. **Create the work list:** List deliverables `1.1` through `5.3` as parent items and add `Draft`, `Review`, and `Revise` tasks beneath them. Once [3.1](#d-3-1) confirms your use cases (up to 6), add one `3.2` Narrative, `3.3` Activity, and `4.3` Sequence task set per modeled use case.
2. **Estimate and schedule:** Estimate active hours for each task, then place them on calendar dates using real availability and dependency order. Mark dates `Provisional` where an external approval is still open.
3. **Maintain the plan and decision log:** Update progress from actual saved files and record every rule or scope change in a short log.

![Work Breakdown Excerpt](assets/diagrams/wbs-deliverables.svg)

![Sample Milestone Schedule](assets/diagrams/gantt-schedule.svg)

#### Copy-ready template: Decision & Change Log

| Date | Decision / Change | Reason | Affected Deliverables | Notified |
|---|---|---|---|---|
| `2026-11-04` | Use `DC Connect` nightly pull as single source of truth | Avoids duplicate bookings when professors toggle dates | `1.3`, `2.1`, `3.2` (`UC-01`, `UC-03`) | Coordinator, Analyst |

---

<a id="stage-3"></a>
## Stage 3: Model behaviour

### Modelling primer: use cases and their artifacts

A **use case** is one business goal that an outside actor completes in one sitting to reach a useful result. Name each use case with an **active verb + noun** (for example, `UC-03: Update or Bulk-Accept Test Details`), and keep the same `UC-xx` ID on every matching artifact:

| Artifact | What it shows | Example Title |
|---|---|---|
| **Use Case Diagram** (`3.1`) | Outside actors and all in-scope goals (≤ 6) | `Use Case Diagram — Happy Path Test Centre Automator` |
| **Use Case Narrative** (`3.2`) | Step-by-step flows, branches, and outcomes for one goal | `Use Case Narrative — UC-03: Update or Bulk-Accept Test Details` |
| **Activity Diagram** (`3.3`) | Actions, swimlanes, decisions, and endings for that goal | `Activity Diagram — UC-03: Update or Bulk-Accept Test Details` |
| **Class Diagram** (`4.1`) | Domain classes (≤ 6), attributes, operations, and relationships | `Class Diagram — Happy Path Test Centre Automator` |
| **State Machine** (`4.2`) | Lifetime states and events of a key object | `State Machine — TestBooking` |
| **Sequence Diagram** (`4.3`) | Time-ordered messages between actors and objects for one goal | `Sequence Diagram — UC-03: Update or Bulk-Accept Test Details` |

<a id="d-3-1"></a>
### 3.1 Use Case Diagram & Inventory

![Position: 3.1](assets/strips/3.1.svg)

> **Inputs:** Scope boundary from [1.1](#d-1-1); requirements from [1.3](#d-1-3) · **Artifact:** Use Case Diagram & Goal Inventory · **Tier & Effort:** Core · `3–5 h`  
> **Keep in sync:** Send boundary changes back to [1.1](#d-1-1) and [1.3](#d-1-3); expand [2.2](#d-2-2) tasks once you agree which use cases get full models.  
> **Done when:**
> - [ ] You named the system boundary and kept the diagram to **no more than 6 core use cases**.
> - [ ] You placed primary actors on the left, supporting actors and external systems on the right, and all goals inside the box.
> - [ ] You used `«include»` pointing to reused sub-goals and `«extend»` pointing to the base use case.
> - [ ] You recorded every goal, actor, requirement link, and artifact status in the Use Case Inventory.

![3.1 Composition Map](assets/maps/3.1.svg)

#### Steps

1. **Identify actors outside the boundary:** Name the human roles (`Student`, `Professor`, `Test Centre Staff`) and external systems (`DC Connect`, `ASC DB`) that interact with the system.
2. **Name up to 6 user-level goals:** Write each use case as an active verb + noun goal that maps to your Business Requirements (`BR-xx`).
3. **Add `«include»` and `«extend»` only where helpful:** Point `«include»` to mandatory shared steps (`Verify Accommodation Profile`), and point `«extend»` to the base use case for conditional branches (`Resolve Room Conflict` → `UC-03`).
4. **Build and walk the inventory:** Fill the inventory table below and walk through one normal and one hard case with a domain expert.

![Use Case Diagram — Happy Path Test Centre Automator](assets/diagrams/use-case-diagram.svg)

#### Worked example: Use Case Inventory

| UC ID | Use Case Name | Actors | `BR` / `NFR` | Narrative (`3.2`) | Activity (`3.3`) | Sequence (`4.3`) | Status |
|---|---|---|---|---|---|---|---|
| `UC-01` | Auto-Schedule Accommodated Tests | `DC Connect`, `ASC DB` | `BR-01` | Planned | Planned | Planned | In scope |
| `UC-02` | Confirm or Opt Out of Test Booking | `Student` | `BR-02`, `NFR-02` | Planned | Planned | Planned | In scope |
| `UC-03` | Update or Bulk-Accept Test Details | `Professor`, `Test Centre Staff` | `BR-03`, `NFR-01` | Complete | Complete | Complete | Modeled |
| `UC-04` | Manage Test Check-In & Seating | `Test Centre Staff` | `BR-03` | In scope | — | — | Inventory |
| `UC-05` | View Status & Accommodations | `Student`, `Professor` | `NFR-01`, `NFR-02` | In scope | — | — | Inventory |

---

<a id="d-3-2"></a>
### 3.2 Use Case Narrative

![Position: 3.2](assets/strips/3.2.svg)

> **Inputs:** Goal row from [3.1](#d-3-1); rules and constraints from [1.3](#d-1-3) · **Artifact:** 11-Section Use Case Narrative · **Tier & Effort:** Core · `3–6 h per use case`  
> **Keep in sync:** Update [3.1](#d-3-1) if actors or goals change; update [3.3](#d-3-3) and [4.1](#d-4-1) if new rules or fields emerge.  
> **Done when:**
> - [ ] You stated Preconditions separately from the Trigger.
> - [ ] You wrote numbered Basic Flow rows pairing one actor/event action with one system response.
> - [ ] You gave every Alternative (`AF-x`) and Exception (`EF-x`) flow its branch step, condition, state change, and rejoin or exit.
> - [ ] You matched Postconditions to every success and failure ending.

![3.2 Composition Map](assets/maps/3.2.svg)

#### Steps

1. **Fill the opening fields:** Copy the exact `UC-xx` ID, name, and actors from [3.1](#d-3-1). State what must already be true (**Preconditions**) separately from what starts the flow (**Trigger**).
2. **Write the Basic Flow (`BF`):** Trace one ordinary successful run step by step. Pair each actor action (or timed system event) with the system response and note which data or status changes.
3. **Write Alternative (`AF`) and Exception (`EF`) flows:** Mark where a valid variation or failure branches off (`BF-2`), state the exact condition, write the steps, and state where it rejoins or ends so someone else can resume the case safely.
4. **Finish closing fields:** List any `"Includes"` use cases, write Postconditions for both success and failure endings, and log open questions in Notes.

#### Self-contained 11-field template & worked example (`UC-03`)

| Field | Worked Example (`UC-03: Update or Bulk-Accept Test Details`) |
|---|---|
| **1. Use Case Name** | `UC-03: Update or Bulk-Accept Test Details` |
| **2. Description** | Lets a Professor bulk-accept accommodated bookings for a class or update a test date while the system re-validates quiet-room seating automatically. |
| **3. Actors** | Primary: `Professor` · Supporting: `Test Centre Staff`, `Student` (notified) |
| **4. Assumptions / Constraints** | `NFR-01`: Professor sees accommodation time/room needs only; medical details stay hidden. |
| **5. Pre-Conditions & Trigger** | **Pre-Conditions:** `CourseTest` and `TestBooking` records exist from `UC-01` nightly sync. **Trigger:** Professor submits a date change or clicks *Bulk Accept Class*. |
| **6. Basic Flow (`BF`)** | **BF-1:** Professor updates test date (`dt`) or selects *Bulk Accept Class*. → System locates matching `CourseTest` and `TestBooking` records.<br>**BF-2:** System checks `TestCentreRoom` quiet-zone capacity for `dt`. *(Branch `AF-1`, `EF-1`)*<br>**BF-3:** System assigns the quiet-room seat and sets `TestBooking` status to `Confirmed`.<br>**BF-4:** System notifies `Student` and updates `Test Centre Staff` room schedule in parallel.<br>**BF-5:** System shows updated `Confirmed` status summary to `Professor`. |
| **7. Alternative Flows (`AF`)** | **AF-1 — Staff assigns alternate room** *(Branches at `BF-2` when `[noRoom]` in primary room)*:<br>**AF-1.1:** System marks booking `Needs Review` and flags `Test Centre Staff`.<br>**AF-1.2:** Staff selects an alternate room (`[altFound]`); system re-checks capacity and **rejoins `BF-3`**. |
| **8. Exception Flows (`EF`)** | **EF-1 — No room available (`[noRoom]`)** *(Branches at `AF-1.2`)*:<br>**EF-1.1:** System keeps status `Needs Review`, opens a conflict escalation for `Test Centre Staff`, and notifies `Professor` that manual scheduling is underway. |
| **9. "Includes" Use-Cases** | None (relies on `AccommodationProfile` already verified in `UC-01`). |
| **10. Post-Condition** | **Success:** `TestBooking` holds revised date, assigned `TestCentreRoom`, and `Confirmed` status.<br>**Failure:** `TestBooking` holds `Needs Review` with an active `Test Centre Staff` conflict owner. |
| **11. Notes & Created By** | **Notes:** Confirm nightly `DC Connect` sync cutoff so toggled dates sync once per night. · **Created by:** Lead Analyst. |

---

<a id="d-3-3"></a>
### 3.3 Activity Diagram

![Position: 3.3](assets/strips/3.3.svg)

> **Inputs:** Basic, Alternative, and Exception flows from [3.2](#d-3-2) · **Artifact:** Activity Diagram · **Tier & Effort:** Core · `2–4 h per use case`  
> **Keep in sync:** Update [3.2](#d-3-2) if drawing exposes a missing branch, handoff, or ending.  
> **Done when:**
> - [ ] Swimlanes match the actors in [3.1](#d-3-1) and order adjacent handoffs cleanly.
> - [ ] Every Decision diamond labels outgoing branches with `[guard]` conditions, and every Merge diamond is empty (`◇`).
> - [ ] Parallel steps use `Fork/Join` bars, loops have a clear exit, and every path reaches `ActivityFinal` (`◉`) or `FlowFinal` (`⊗`).

![3.3 Composition Map](assets/maps/3.3.svg)

#### Steps

1. **Map actions to swimlanes:** Pull every action from [3.2](#d-3-2) and place it in the responsible lane (`Professor & Student | Happy Path System | Test Centre Staff`).
2. **Draw control flow cleanly:**
   - Start from one filled circle (`●`).
   - Place an **empty merge diamond (`◇`)** before any check that a loop can re-enter.
   - Label decision branches with bracketed guards (`[roomFree]` / `[else]`).
   - Use heavy `Fork` and `Join` bars for parallel notifications, and show key passed records in square-cornered `Object Flow` boxes (`TestBooking [Confirmed]`).
   - End the main process with a bullseye (`◉`) and isolated exception exits with a circled X (`⊗`).
3. **Trace every narrative path:** Walk `BF-1..5`, `AF-1`, and `EF-1` across the drawing to confirm complete agreement with [3.2](#d-3-2).

![Activity Diagram — UC-03 Update or Bulk-Accept Test Details](assets/diagrams/activity-uc03.svg)

---

<a id="stage-4"></a>
## Stage 4: Design structure

Turn your use cases into **no more than 6 plain domain classes** using CRC cards, model how key objects change state over their lifetime, and verify every message in a Sequence Diagram.

<a id="d-4-1"></a>
### 4.1 Class Diagram (CRC to UML)

![Position: 4.1](assets/strips/4.1.svg)

> **Inputs:** Narratives from [3.2](#d-3-2) and Activity handoffs from [3.3](#d-3-3) · **Artifact:** CRC Cards & UML Class Diagram (≤ 6 Classes) · **Tier & Effort:** Core · `4–7 h`  
> **Keep in sync:** Resolve missing data rules in [3.2](#d-3-2), and keep operation names identical with [4.3](#d-4-3).  
> **Done when:**
> - [ ] You drafted CRC cards (Responsibilities, Attributes, Collaborators) for up to 6 domain classes.
> - [ ] Every class shows `-` private attributes, `+` public operations, and uniform `name : Type` syntax.
> - [ ] Relationships show clear multiplicities (`1`, `0..1`, `0..*`, `1..*`) and accurate UML connectors (Association, Inheritance, Aggregation, or Composition).

![4.1 Composition Map](assets/maps/4.1.svg)

#### Steps

1. **Draft CRC Cards (Class–Responsibility–Collaborators):** Read your narratives and group related data into **no more than 6 classes**. Write each class's **Responsibilities** (what it does), **Attributes** (what it knows), and **Collaborators** (which classes it talks to).
2. **Draw classes and visibility:** Draw each class with three compartments (Name, Attributes, Operations). Mark attributes private (`-`) and public methods (`+`), plus `#` protected or `~` package when needed. Keep `name : Type` consistent everywhere.
3. **Add relationships and multiplicities:** Connect collaborating classes with solid **Association** lines and read multiplicities in both directions (from A to B and B to A). Use hollow triangle **Inheritance** for *is-a* subtypes, hollow diamond **Aggregation** for loose groups, and filled diamond **Composition** when the parent owns the part's lifetime (`Student ◆── AccommodationProfile`).

#### Worked example: Sample CRC Card (`TestBooking`)

| Class: `TestBooking` | Collaborators |
|---|---|
| **Responsibilities:** Track booking status; auto-confirm when deadline passes without opt-out; reschedule or cancel; record check-in. | `Student`, `CourseTest`, `TestCentreRoom` |
| **Attributes:** `bookingId : String`, `status : BookingStatus`, `confirmBy : DateTime` | |

![Class Diagram — Happy Path Test Centre Automator (6 Domain Classes)](assets/diagrams/class-diagram.svg)

---

<a id="d-4-2"></a>
### 4.2 State Machine Diagram

![Position: 4.2](assets/strips/4.2.svg)

> **Inputs:** Stateful classes & `BookingStatus` enum from [4.1](#d-4-1); status transitions from [3.2](#d-3-2) · **Artifact:** UML State Machine Diagram · **Tier & Effort:** Core · `2–3 h`  
> **Keep in sync:** Any new state or guard updates `BookingStatus` in [4.1](#d-4-1) and `alt` branches in [4.3](#d-4-3).  
> **Done when:**
> - [ ] You followed the three steps: identify the object, identify its states, and identify the events that change state.
> - [ ] Every state name maps 1:1 to `BookingStatus` in [4.1](#d-4-1) (e.g., `Auto-Scheduled` ↔ `AUTO_SCHEDULED`).
> - [ ] Terminal states (`Completed`, `Cancelled`) reach a `FinalState` (`◉`).

![4.2 Composition Map](assets/maps/4.2.svg)

#### Steps

1. **Identify the object:** Choose the core object whose behaviour changes across its lifetime (`TestBooking`).
2. **Identify its states:** Place one rounded box for each state in `BookingStatus` (`Auto-Scheduled`, `Confirmed`, `Needs Review`, `Cancelled`, `Completed`).
3. **Identify the events:** Draw arrows showing which external or internal event moves the object from creation to termination (`autoConfirm() [deadline passed]`, `reschedule() [roomFree]`, `reschedule() [noRoom]`, `assignSeat() [altFound]`, `cancel()`, `checkIn()`).

![State Machine Diagram — TestBooking Lifetime](assets/diagrams/state-machine-booking.svg)

---

<a id="d-4-3"></a>
### 4.3 Sequence Diagram

![Position: 4.3](assets/strips/4.3.svg)

> **Inputs:** Narratives from [3.2](#d-3-2); classes & operations from [4.1](#d-4-1); state guards from [4.2](#d-4-2) · **Artifact:** UML Sequence Diagram · **Tier & Effort:** Core · `2–4 h per use case`  
> **Keep in sync:** Add any newly discovered operation to [4.1](#d-4-1) immediately and keep branch logic aligned with [3.3](#d-3-3).  
> **Done when:**
> - [ ] Actors appear as stick figures and objects appear as `instance:Class` boxes using your 6 domain classes.
> - [ ] Activation bars show active work; solid filled arrows show synchronous calls, open arrows show async notices, and dashed arrows show replies.
> - [ ] Every message calls an operation that exists in [4.1](#d-4-1), and conditional/repeated blocks use `alt`, `opt`, or `loop` frames.

![4.3 Composition Map](assets/maps/4.3.svg)

#### Steps

1. **Place participants across the top:** Put the initiating actor on the left (`Professor`), followed by the collaborating domain objects (`test:CourseTest`, `bk:TestBooking`, `room:TestCentreRoom`) and any notified actor (`Test Centre Staff`).
2. **Draw ordered messages and activation bars:** Read events top to bottom. Draw vertical activation bars while an object executes a call, and show dashed return replies where values return.
3. **Frame branches and repeats:** Use an `alt` frame for mutually exclusive paths (`[roomFree]` vs. `[else]`), `opt` for an optional path, and `loop` with a clear stop condition for repeated steps.
4. **Check 1:1 parity:** Verify every call name and parameter matches [4.1](#d-4-1) and every status outcome matches [4.2](#d-4-2).

![Sequence Diagram — UC-03 Update or Bulk-Accept Test Details](assets/diagrams/sequence-uc03.svg)

---

<a id="stage-5"></a>
## Stage 5: Verify and hand over

Check that every model agrees **before** you assemble the cover, table of contents, introductory memo, and final handover record.

<a id="d-5-1"></a>
### 5.1 Verify Alignment & Impact

![Position: 5.1](assets/strips/5.1.svg)

> **Inputs:** Deliverables `1.1` through `4.3` · **Artifact:** Alignment Check & KPI Impact Table · **Tier & Effort:** Core · `2.5–4 h`  
> **Keep in sync:** Fix every contradiction in its owning Stage 1–4 deliverable before moving to [5.2](#d-5-2).  
> **Done when:**
> - [ ] You walked one normal path and one exception path from `1.3` through `4.3` with zero contradictions.
> - [ ] Every target outcome in `1.1` / `1.3` links to a concrete design feature and a measurable KPI.
> - [ ] You named who will measure each outcome after launch and when.

![5.1 Composition Map](assets/maps/5.1.svg)

#### Steps

1. **Walk models end-to-end:** Follow `UC-03` (`BF` + `EF-1`) across [1.3](#d-1-3) → [3.1](#d-3-1) → [3.2](#d-3-2) → [3.3](#d-3-3) → [4.1](#d-4-1) → [4.2](#d-4-2) → [4.3](#d-4-3). Confirm matching actor names, branch conditions, class operations, and `BookingStatus` states.
2. **Trace design to KPIs (and optional SDG tie-in):** Link each operational goal to the design mechanism that supports it, state the KPI and baseline, and connect to an impact framework such as UN Sustainable Development Goal (SDG) 8.2 (reducing administrative burden) where relevant.
3. **Assign evaluation owners:** Record who measures post-launch results and when review occurs.

#### Worked example: Outcome & KPI Trace Table

| Goal (`1.1` / `1.3`) | Design Feature (`3.x` / `4.x`) | KPI & Baseline | Owner & Timing |
|---|---|---|---|
| Increase eligible student Test Centre use | `UC-01` nightly auto-schedule + `UC-02` non-action confirmation | % of eligible accommodated tests booked vs. prior term baseline | Test Centre Coordinator · End of first term |
| Keep room schedules synced on date changes | `UC-03` `TestBooking.reschedule()` + `alt [roomFree]` check | Count of un-synced date-change conflicts (target: 0) | Test Centre Staff · Monthly review |

---

<a id="d-5-2"></a>
### 5.2 Package Assembly & Intro Memo

![Position: 5.2](assets/strips/5.2.svg)

> **Inputs:** Verified deliverables `1.1`–`5.1`; sponsor details from [1.3](#d-1-3) · **Artifact:** Cover Page, Auto-TOC & 1-Page Introductory Memo · **Tier & Effort:** Packaging · `1.5–3 h`  
> **Done when:**
> - [ ] Cover Page lists project name, revision number, date, owner, and issue purpose.
> - [ ] Table of Contents and figure captions generate cleanly from headings and match the exported PDF.
> - [ ] Introductory Memo states what is proposed, open conditions, and the exact decision requested.

![5.2 Composition Map](assets/maps/5.2.svg)

#### Steps

1. **Create the Cover Page:** Put the project name, sponsor area, accountable owner, revision tag, and issue date at the front of the package.
2. **Generate the Table of Contents:** Use heading styles across all deliverables and modeled use cases so navigation and figure captions update automatically, then inspect the exported PDF.
3. **Write the Introductory Memo:** Summarize the business need, feasibility recommendation, and open approvals (`DC Connect` & `ASC` read access), and ask the sponsor for one clear decision.

#### Copy-ready template: 1-Page Introductory Memo

```markdown
## Introductory Memo — Happy Path Test Centre Automator (Rev 1.0)
- **To:** Test Centre Lead & Department of Accessibility · **From:** Lead Systems Analyst · **Date:** 2026-12-01
- **Decision Requested:** Approve read-only `DC Connect` and `ASC` integration access (`RSK-01`) to begin v1 implementation.
- **Summary:** Automates test scheduling from `DC Connect` (`UC-01`–`UC-05`, 6 domain classes), flipping the default so eligible students confirm passively and retain full opt-out control.
- **Open Conditions:** `DC Connect` API credentials (IT Delivery); `ASC` accommodation view sign-off (Accessibility Lead).
```

---

<a id="d-5-3"></a>
### 5.3 Final Report & Handover

![Position: 5.3](assets/strips/5.3.svg)

> **Inputs:** Assembled package from [5.2](#d-5-2); open risks from [2.1](#d-2-1); KPI owners from [5.1](#d-5-1) · **Artifact:** Signed Handover Record · **Tier & Effort:** Core · `1–2 h`  
> **Done when:**
> - [ ] You verified with the receiving person that they can open the final PDF, written deliverables, and editable diagram files.
> - [ ] Every open risk, pending approval, and KPI review has a named owner.
> - [ ] The recipient signed and dated the acceptance status.

![5.3 Composition Map](assets/maps/5.3.svg)

#### Steps

1. **Walk through the package:** Confirm the recipient can open every file and editable diagram source. Review the scope boundary, key use cases, and open conditions together.
2. **Confirm open owners:** Hand over ownership of `RSK-01`, pending approvals, and the first-term KPI review.
3. **Record sign-off:** Log the revision, recipient, date, and acceptance status (`Accepted`, `Accepted with Conditions`, or `Returned for Changes`), then update [2.2](#d-2-2) with the next-phase owner.

#### Copy-ready template: Handover Sign-Off Record

| Item | Recorded Value |
|---|---|
| **Package & Revision** | Happy Path Test Centre Automator — Definition & Design Package `Rev 1.0` |
| **Delivered By / To** | Lead Systems Analyst → Test Centre Lead & IT Delivery Lead |
| **Editable Sources Verified** | Yes (`Happy_Path_Design_Package.md`, `assets/diagrams/*.svg`, task list) |
| **Open Owners Confirmed** | `RSK-01` `DC Connect` API (IT Delivery) · End-of-Term KPI Review (Test Centre Coordinator) |
| **Status & Date** | `Accepted with Conditions (API access pending)` · `2026-12-01` |

---

<a id="reference-standards"></a>
## Reference standards and further reading

- **Dennis, A., Wixom, B. H., & Tegarden, D.** *Systems Analysis and Design: An Object-Oriented Approach with UML* (8th ed., Wiley): https://www.wiley.com/en-us/Systems+Analysis+and+Design%3A+An+Object-Oriented+Approach+with+UML%2C+8th+Edition-p-9781119803782
- **Object Management Group (OMG).** *Unified Modeling Language (UML) Specification v2.5.1*: https://www.omg.org/spec/UML/2.5.1/
- **Cockburn, A.** *Writing Effective Use Cases* (Addison-Wesley): https://alistair.cockburn.us/writing-effective-use-cases/
- **IEEE.** *ISO/IEC/IEEE 29148:2018 Requirements Engineering*: https://standards.ieee.org/ieee/29148/6937/
- **W3C.** *Web Content Accessibility Guidelines (WCAG) 2.1*: https://www.w3.org/TR/WCAG21/
- **Association for Project Management (APM).** *APM Body of Knowledge & Glossary*: https://www.apm.org.uk/resources/glossary/
- **Project Management Institute (PMI).** *Duties of the Effective Project Sponsor*: https://www.pmi.org/learning/library/duties-effective-project-sponsor-responsibilities-4469

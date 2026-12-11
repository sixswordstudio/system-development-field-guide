# Project Field Guide

![Project Field Guide cover](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/guide-cover.png)

## Start here

Keep this guide open beside your own project files. Follow the tasks in order and put the results in the named deliverables. The guide supplies the procedure; the documents and tracker hold your project work.

### Spin up the project

1. Create a working project folder and a main project document, or separate files for the deliverables below. Give the project one consistent name.
2. Create an epic named **Create the project definition and design package**. Use the deliverable headings as parent issues and their numbered components as child issues. Assign people and dates in your tracker.
3. Start with **Business Case Selection and Justification (HP-04)**. Follow its tasks, then move through the five stages. A usable draft can supply the next task; later review may send a correction back.
4. When you reach **[Use Case Diagram (HP-09)](#hp-09)**, name the actor-goal use cases. Record which narratives and diagrams describe each goal in **[Link use cases to their narratives and diagrams (HP-09.02)](#hp-09-02)**. Keep the real use case ID and name on each artifact.

This package defines and designs a proposed system through review and handover. Implementation, deployment and operational support require their own agreed work. Happy Path booking examples are illustrative, not verified Test Centre rules.

Issue IDs remain stable across revisions. Follow the stage order and Contents rather than sorting IDs numerically. Each example carries the ID of the issue it belongs to.

**Location maps:** The page outline identifies the deliverable. Matching colours, IDs and positions connect each child issue to its contribution. Numbered markers identify actions. Click a footer icon to open its deliverable. Icons fill as the guide covers each deliverable. Record project completion in your own tracker.

### The working rotation

| Stage | Deliverables |
|---|---|
| 1. Frame the problem | **[Business Case Selection and Justification (HP-04)](#hp-04)**; **[Group Charter (HP-05)](#hp-05)**; **[System Request (HP-06)](#hp-06)** |
| 2. Validate the approach and plan the work | **[Feasibility Analysis (HP-07)](#hp-07)**; **[Project Plan (HP-08)](#hp-08)** |
| 3. Model Use Cases | **[Use Case Diagram (HP-09)](#hp-09)**; **[Use Case Narrative (HP-10)](#hp-10)**; **[Activity Diagram (HP-11)](#hp-11)** |
| 4. Design objects and interactions | **[Class Diagram (HP-14)](#hp-14)**; **[Sequence Diagram (HP-15)](#hp-15)** |
| 5. Review and hand over | Reflection on Project Impact (HP-17); Cover Page (HP-01); Table of Contents (HP-02); Introductory Memo (HP-03); Final Report and Handover (HP-18) |

Importance scores are relative planning estimates out of 100, rounded to five points. They consider business consequence, dependency reach, rework and coordination. Effort is estimated active person-time for a draft and one review; exclude waiting, and revise estimates for your project. Parent estimates include their children.

## Deliverable index

| Deliverable | Importance | Effort |
|---|---:|---|
| [Business Case Selection and Justification (HP-04)](#hp-04) | 95/100 | 4-8 h |
| [Group Charter (HP-05)](#hp-05) | 65/100 | 2 h 45 min-5 h 30 min |
| [System Request (HP-06)](#hp-06) | 95/100 | 5.5-10 h |
| [Feasibility Analysis (HP-07)](#hp-07) | 95/100 | 7-14 h |
| [Project Plan (HP-08)](#hp-08) | 75/100 | 2.5-5 h setup including one update; allow more for later updates |
| [Use Case Diagram (HP-09)](#hp-09) | 85/100 | 3.5-6 h |
| [Use Case Narrative (HP-10)](#hp-10) | 90/100 | 5.5-10 h per use case |
| [Activity Diagram (HP-11)](#hp-11) | 80/100 | 3-5 h per use case |
| [Class Diagram (HP-14)](#hp-14) | 90/100 | 5-9 h |
| [Sequence Diagram (HP-15)](#hp-15) | 80/100 | 5-8 h per use case |
| [Reflection on Project Impact (HP-17)](#hp-17) | 60/100 | 2-4 h |
| [Cover Page (HP-01)](#hp-01) | 20/100 | 30-60 min |
| [Table of Contents (HP-02)](#hp-02) | 20/100 | 15-30 min |
| [Introductory Memo (HP-03)](#hp-03) | 50/100 | 1-2 h |
| [Final Report and Handover (HP-18)](#hp-18) | 90/100 | 3.5-7 h |

<a id="model-names"></a>
## Use cases and their artifacts

A use case is a business goal that an outside actor needs the system to support. Name the goal with a verb and object, such as Request a booking. The artifact type says which view you are creating of that goal or of the system.

| Artifact type | What it describes | Example project title |
|---|---|---|
| Use Case Diagram | Shows which outside actors need which business goals within the system boundary. | Use Case Diagram - Booking System |
| Use Case Narrative (Use Case Description) | Describes one goal's starting conditions, actor/system exchanges, alternative and exception paths, and resulting states. | Use Case Narrative - Request a booking |
| Activity Diagram | Shows how actions, decisions and responsibilities lead to the possible endings of that same use case. | Activity Diagram - Request a booking |
| Class Diagram | Defines object types, their attributes, operations and relationships needed across the use cases. | Class Diagram - Booking System |
| Sequence Diagram | Shows the messages between participating actors and objects while carrying out that same use case. | Sequence Diagram - Request a booking |

UC-04 is the example project ID for the goal Request a booking. Keep that goal ID and name on its Use Case Narrative, Activity Diagram and Sequence Diagram. This guide gives each modelling procedure once; repeat it for every goal that needs that artifact. HP IDs identify reusable work instructions, and Basic Flow step numbers order actions within a narrative.

Keep the real use case ID, name and artifact links in the existing Use Case Diagram inventory, using **[Link use cases to their narratives and diagrams (HP-09.02)](#hp-09-02)**. Read that row when returning to any related artifact. Later changes update the links and matching artifacts while preserving goal IDs and earlier revisions.

---

## Stage 1: Frame the problem

Begin with a situation you want to change. Establish the problem and the boundary, agree who will help make decisions, and turn that thinking into a System Request. Write in your own project files as you follow these steps.

<a id="hp-04"></a>
## HP-04 Business Case Selection and Justification

**Parent:** Create the project definition and design package  
**Stage:** 1 - Frame the problem  
**Importance:** 95/100 | **Effort:** 4-8 h  
**Start with:** Your project idea and one observed or reported occurrence of the problem. This is where the first problem statement, scope boundary and expected outcomes are created.

The business case gives the reason to spend time or resources on the idea. Start with a short working case: the difficulty, the people affected, the outcome worth pursuing and the boundary of this version. Add detail as evidence becomes available; keep untested expectations visible as assumptions.

![The problem, agreed boundary, intended outcomes and response options form one working business case.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-04-composition.png)

The problem, agreed boundary, intended outcomes and response options form one working business case.

<a id="hp-04-01"></a>
### HP-04.01 Describe the operational problem

**Parent:** Business Case Selection and Justification | **Importance:** 95/100 | **Effort:** 2-4 h

![HP-04.01 location: Problem and consequence; Interview, observation or document references.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-04-01-location.png)

1. Choose one actual occurrence of the situation. Follow it from the event that started the work to its outcome. Ask the person doing the work to describe what they did, what information they needed and where they had to wait, repeat work or improvise. Retain the interview, observation or document reference.
2. In the business-case document, explain the current situation and its consequence in a short paragraph. Identify the affected roles and the concrete difficulty. Separate what someone reported from your own interpretation; an idea for an improvement can wait until the problem is clear.
3. If you have only a personal idea, write a provisional problem statement and identify what observation or conversation could test it. Keep it provisional until you have evidence. This paragraph later supplies the Business Need in the System Request.

**Change at the source:** Correct the evidence and problem paragraph here, then update **[Write the business need (HP-06.02)](#hp-06-02)**.

**HP-04.01 Describe the operational problem - Problem sketch**

```mermaid
flowchart TD
    C["Assessment date changes"]
    T["Separate message to teaching staff"]
    S["Separate message to Test Centre staff"]
    U["Current booking arrangement is unclear"]
    C --> T
    C --> S
    T --> U
    S --> U
```

*A proposed case: separate changed-date messages reach teaching staff and Test Centre staff, leaving the shared booking arrangement unclear. This is an unverified example.*

<a id="hp-04-02"></a>
### HP-04.02 Set the scope and obtain sponsor agreement

**Parent:** Business Case Selection and Justification | **Importance:** 95/100 | **Effort:** 1-2 h

![HP-04.02 location: Scope boundary and agreement.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-04-02-location.png)

**Bring forward:** Use the affected roles, difficulty and evidence from **[Describe the operational problem (HP-04.01)](#hp-04-01)**. Decide this version's boundary with the business owner or proposed contact.

1. Name the process this version will address and its start and finish. List the people and neighbouring systems that take part. Include the outcome the project must support, then name relevant work that will remain outside the boundary.
2. Discuss this boundary with the business owner or proposed sponsor. Resolve which outcome matters first and what would make the proposal too large. Record the agreed boundary, decision-maker and date in the business case. If agreement is pending, record that status and the question awaiting a decision.
3. Use this boundary when selecting capabilities and use cases. When a later idea falls outside it, record the proposed change and obtain the appropriate decision before treating it as promised work.

**Change at the source:** If the boundary addresses a different problem, return to **[Describe the operational problem (HP-04.01)](#hp-04-01)**. Confirm the proposed contact's authority in **[Identify and confirm the sponsor (HP-06.01)](#hp-06-01)**.

**HP-04.02 Set the scope and obtain sponsor agreement - Scope map**

```mermaid
flowchart TD
    subgraph S["Accommodated test-booking system"]
        R["Requests for test bookings"]
        D["Date changes to bookings"]
    end
```

*The example scope covers requests and date changes for accommodated test bookings.*

<a id="hp-04-03"></a>
### HP-04.03 Define outcomes and compare responses

**Parent:** Business Case Selection and Justification | **Importance:** 65/100 | **Effort:** 1-2 h

![HP-04.03 location: Outcomes, baseline and measures; Response options and initial justification.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-04-03-location.png)

**Bring forward:** Use the problem from **[Describe the operational problem (HP-04.01)](#hp-04-01)** and the boundary from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**. Define outcomes and response options here.

1. For each problem in the case, describe the improvement that would make the project worthwhile to the affected people. State the outcome in their work: fewer unresolved bookings, less repeated coordination or another benefit they can recognize.
2. Identify how you could observe that improvement. Record the present baseline if it is known, or name the data and person needed to establish it. Set a target only when there is a basis for it. When preparing the System Request, reuse these outcomes in its Business Value section.
3. Compare plausible responses to the problem, including retaining the current process and making a process change without new software. State why the proposed response deserves investigation. During Feasibility Analysis, refine this comparison using cost, benefit and risk; this initial working case does not settle those unknowns.
4. If the sponsor uses an impact framework such as the Sustainable Development Goals, connect the relevant outcome to that framework here. Keep the local outcome and measure explicit so the framework does not substitute for explaining the benefit.

**Deliverable complete:** You have a working explanation of the problem, a recorded boundary and outcomes worth investigating. Unverified claims and pending decisions are identifiable. Use these notes to prepare the System Request.

Source basis: F03, C-SD1, F10, F07.

<a id="hp-05"></a>
## HP-05 Group Charter

**Parent:** Create the project definition and design package  
**Stage:** 1 - Frame the problem  
**Importance:** 65/100 | **Effort:** 2 h 45 min-5 h 30 min  
**Start with:** Bring the process boundary and proposed business contact from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**. Use this guide's deliverable names to assign responsibilities; the detailed work list comes later.

Establish how the people doing and reviewing the work will cooperate. Keep this record proportionate to the project. Its purpose is to make responsibility and decision-making usable when work gets busy or someone is unavailable.

![Roles, availability and coordination arrangements form the charter. Agreement confirms that whole working arrangement.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-05-composition.png)

Roles, availability and coordination arrangements form the charter. Agreement confirms that whole working arrangement.

<a id="hp-05-01"></a>
### HP-05.01 Name the team and assign responsibilities

**Parent:** Group Charter | **Importance:** 65/100 | **Effort:** 1-2 h

![HP-05.01 location: Roles and deliverable responsibilities.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-05-01-location.png)

**Bring forward:** Use the process boundary and proposed contact from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**. Use this guide's deliverable names when assigning owners and reviewers.

1. List the work roles the project needs: the person preparing the analysis, the person answering business questions, the people reviewing the analysis and the person deciding whether the project may proceed. Identify where a single person holds more than one role.
2. Assign a named owner to each deliverable and a reviewer who can challenge its content. Write the owner, reviewer and decision responsibility in the team record or tracker. Being the author does not automatically give someone authority to approve organizational commitments.
3. For a solo project, record your own responsibilities and identify where outside feedback or authorization will be needed. Keep any unfilled role visible rather than inventing a team member.

<a id="hp-05-02"></a>
### HP-05.02 Check capability and availability

**Parent:** Group Charter | **Importance:** 55/100 | **Effort:** 30-60 min

![HP-05.02 location: Capability and availability.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-05-02-location.png)

**Bring forward:** Use the named contributors and responsibilities from **[Name the team and assign responsibilities (HP-05.01)](#hp-05-01)**. Check their actual capability and availability here.

1. Ask each contributor which relevant work they can already perform and what they need to learn or obtain help with. Relate the answer to actual outputs such as conducting an interview, writing a narrative or drawing a Class Diagram.
2. Record available work time and known restrictions. Distinguish time spent working from calendar time waiting for access, responses or review. Note any dependency on someone outside the delivery team.
3. Use these findings in the project-size assessment and work plan. Assign work to available capability and reserve learning or review time where a gap remains.

<a id="hp-05-03"></a>
### HP-05.03 Agree how the work will be coordinated

**Parent:** Group Charter | **Importance:** 60/100 | **Effort:** 1-2 h

![HP-05.03 location: Communication, decisions and changes.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-05-03-location.png)

**Bring forward:** Use owners, reviewers and decision responsibilities from **[Name the team and assign responsibilities (HP-05.01)](#hp-05-01)**, plus availability limits from **[Check capability and availability (HP-05.02)](#hp-05-02)**. Reuse your existing folder and tracker.

1. Choose one authoritative location for the working project documents and one place to track tasks. With the contributors named in the Group Charter, agree how contributors will raise questions and request decisions. Name who will answer questions, who can make each kind of decision, who will record the answers and decisions, and who will notify people whose work a decision affects. Agree where the person recording answers and decisions will keep them.
2. Agree a practical review rhythm and a response when a required contributor is unavailable. Name the person who can resolve a blocked decision and the route for raising it. Record these arrangements in the team working agreement.
3. Agree with the team who will review proposed changes and how the reviewers will conduct that review. Agree who will resolve disagreements and how contributors will raise a disagreement with that person. Make the process usable by the actual team; a small project may need only a short shared record and a regular check-in.

<a id="hp-05-04"></a>
### HP-05.04 Record agreement to the working arrangement

**Parent:** Group Charter | **Importance:** 40/100 | **Effort:** 15-30 min

![HP-05.04 location: Who agreed, when and to which version.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-05-04-location.png)

**Bring forward:** Use the draft **[Group Charter (HP-05)](#hp-05)**, assembled in **[HP-05.01](#hp-05-01)**-**[HP-05.03](#hp-05-03)**. Confirm that version with the people it names.

1. Circulate the working agreement to the people it names. Ask them to confirm their responsibilities, availability and decision route, and resolve objections before relying on those commitments in the schedule.
2. Record who agreed, when, and which version they reviewed. Keep any unresolved responsibility or missing agreement beside the affected task. Update the agreement when the team or its responsibilities change.

**Deliverable complete:** The people doing, reviewing and authorizing work are identified, with an agreed route for questions and changes. Their capability and availability can now inform feasibility and scheduling.

Source basis: F08, F02, F05, F11.

<a id="hp-06"></a>
## HP-06 System Request

**Parent:** Create the project definition and design package  
**Stage:** 1 - Frame the problem  
**Importance:** 95/100 | **Effort:** 5.5-10 h  
**Start with:** Bring the problem paragraph and evidence from **[Describe the operational problem (HP-04.01)](#hp-04-01)**, the boundary and proposed contact from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**, and the intended outcomes from **[Define outcomes and compare responses (HP-04.03)](#hp-04-03)**.

The System Request is a short proposal explaining the business reason for a system and its expected value. Use the familiar five sections: Project Sponsor, Business Need, Business Requirements, Business Value, and Special Issues or Constraints. In this template, Business Requirements means high-level capabilities. Reuse the evidence and scope already established in the business case.

![Each child contributes to one of the five System Request fields; source evidence and authority records remain in their existing locations.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-06-composition.png)

Each child contributes to one of the five System Request fields; source evidence and authority records remain in their existing locations.

<a id="hp-06-01"></a>
### HP-06.01 Identify and confirm the sponsor

**Parent:** System Request | **Importance:** 80/100 | **Effort:** 30-60 min

![HP-06.01 location: Project Sponsor.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-06-01-location.png)

**Bring forward:** Use the proposed contact from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)** and the responsibility record from **[Name the team and assign responsibilities (HP-05.01)](#hp-05-01)**. Establish whether the proposed contact accepts sponsorship and which decisions that contact can make.

1. Start with the proposed contact named in **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**. Keep the recorded confirmed or pending status attached to the scope agreement. Establish whether that person or the group's named contact will bring forward the change and act as the primary business contact; confirm sponsorship separately. Their connection to the process or outcome identifies whose business direction the request represents.
2. For a real organizational project, discuss the proposal with that person. Explain the problem and intended outcome, then confirm whether they will support it, answer business questions and help obtain the necessary decisions or resources. Agree how to contact them and raise decisions that exceed your authority.
3. Clarify who can authorize investigation, funding, access and later scope changes. The sponsor and the approving body may be different. In Project Sponsor, write the name, role, business area and whether sponsorship is confirmed or proposed; keep the decision route with the working agreement.
4. If the idea is still your own proposal, identify yourself as its requester and decision owner. State whether any outside sponsorship, permission or organizational approval is needed for the work you intend to do. For a hypothetical design, name a suitable proposed role and keep its agreement unconfirmed.

**Change at the source:** Update the contact in **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)** and the responsibility record in **[Name the team and assign responsibilities (HP-05.01)](#hp-05-01)** if identity or authority changes.

**HP-06.01 Identify and confirm the sponsor - Sponsor example**

| Field | Example |
|---|---|
| Proposed contact | Test Centre service manager |
| Business role | Contact for the proposed booking-service change |
| Sponsorship | Unconfirmed |
| Integration approval authority | Unconfirmed |

*The Test Centre service manager is the proposed business contact. Sponsorship and institutional-integration approval authority are still unconfirmed.*

<a id="hp-06-02"></a>
### HP-06.02 Write the business need

**Parent:** System Request | **Importance:** 95/100 | **Effort:** 1-2 h

![HP-06.02 location: Business Need.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-06-02-location.png)

**Bring forward:** Use the problem paragraph and evidence from **[Describe the operational problem (HP-04.01)](#hp-04-01)**, plus the business contact from **[Identify and confirm the sponsor (HP-06.01)](#hp-06-01)**. Reuse that situation in Business Need.

1. Open **[Describe the operational problem](#hp-04-01)** in the business case. Use its evidence to explain the situation that prompts change and why that situation matters to the organization or service. Resolve missing facts with the business contact identified in the sponsor step.
2. Write the Business Need as a short business-facing explanation. Show the problem or opportunity and its effect on the work. Keep technology choices and detailed screen behaviour for later analysis and design.
3. Read it back with the sponsor or business representative. They should be able to recognize the situation and intended improvement. Keep a reference to the evidence or confirmation so a later feature proposal can be checked against this reason for the project.

**Change at the source:** If discussion changes the factual problem or consequence, correct **[Describe the operational problem (HP-04.01)](#hp-04-01)** and its evidence first, then update Business Need here.

**HP-06.02 Write the business need - Business-need example**

| Part of the need | Example |
|---|---|
| Situation | An assessment date changes. |
| Current difficulty | Staff may hold conflicting booking information. |
| Consequence | The revised sitting cannot be coordinated confidently. |
| Evidence status | Delay and repeated contact have not yet been established. |

*The working need concerns conflicting booking information after a date change and uncertainty about the revised sitting; its frequency and impact remain unverified.*

<a id="hp-06-03"></a>
### HP-06.03 State the high-level capabilities

**Parent:** System Request | **Importance:** 95/100 | **Effort:** 2-3 h

![HP-06.03 location: Business Requirements.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-06-03-location.png)

**Bring forward:** Use Business Need from **[Write the business need (HP-06.02)](#hp-06-02)** and the boundary from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**. Create the capability list and identifiers here.

1. Ask what the business must be able to do for the stated need to be addressed. In the Business Requirements section, give each capability a stable identifier and describe the role, the business action and the useful outcome.
2. Phrase these as capabilities, such as finding the current booking or processing a date change against it. Leave detailed branches, field validation and internal methods for the use-case narratives and design. When preparing those narratives and design artifacts, explain how the capabilities work.
3. Check the list against the scope and Business Need with the business representative. Remove an unsupported capability or record it as a proposed scope change. The agreed list supplies the actor goals in the Use Case Diagram.

**Change at the source:** For a changed boundary, return to **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**. For a different problem, revisit **[Write the business need (HP-06.02)](#hp-06-02)**.

**HP-06.03 State the high-level capabilities - Capability example**

| Capability field | Example |
|---|---|
| Identifier | BR-02 |
| Role | Test Centre staff |
| Capability | Revise the arrangement for an existing assessment |
| Visible result | The resulting booking status |

*BR-02 describes the staff capability to revise an existing assessment arrangement and see the resulting booking status.*

<a id="hp-06-04"></a>
### HP-06.04 Explain tangible and intangible value

**Parent:** System Request | **Importance:** 65/100 | **Effort:** 1-2 h

![HP-06.04 location: Business Value.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-06-04-location.png)

**Bring forward:** Use outcomes and baseline information from **[Define outcomes and compare responses (HP-04.03)](#hp-04-03)**, plus capability identifiers from **[State the high-level capabilities (HP-06.03)](#hp-06-03)**. Connect each value claim to those records.

1. Use the intended outcomes from the business case to explain why the organization should care about the proposed capabilities. Identify who receives each benefit and which capability is expected to produce it.
2. For a tangible benefit, state a quantity and its basis. For example, estimate affected cases multiplied by coordination time saved, with the assumptions visible. If the baseline is unknown, carry forward the data and person needed to establish it from **[Define outcomes and compare responses (HP-04.03)](#hp-04-03)**, and record who will obtain the baseline and how instead of presenting an unsupported saving as established value.
3. For an intangible benefit, explain the expected improvement and the mechanism behind it, such as greater confidence because people can see the same current status. Record it as an expected benefit to evaluate. Put both kinds of value in Business Value; later benefit review returns to these claims.

<a id="hp-06-05"></a>
### HP-06.05 Record constraints and open conditions

**Parent:** System Request | **Importance:** 95/100 | **Effort:** 1-2 h

![HP-06.05 location: Special Issues or Constraints.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-06-05-location.png)

**Bring forward:** Use the boundary from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**, authority questions from **[Identify and confirm the sponsor (HP-06.01)](#hp-06-01)**, and limits from **[Check capability and availability (HP-05.02)](#hp-05-02)**.

1. Identify conditions that could determine whether the proposal can proceed or what it may include. Ask about fixed deadlines, existing systems, required access, available people and rules governing the information involved.
2. In Special Issues or Constraints, state each condition and its effect on the proposal. Cite a confirmed source where one exists. For an assumption or unanswered question, name the person or evidence needed to resolve it and identify the affected capability.
3. Carry these conditions into feasibility. They are inputs to investigating the proposal, not promises that an integration, permission or resource is already available.

**Change at the source:** Correct the source boundary, authority or availability record (**[HP-04.02](#hp-04-02)**, **[HP-06.01](#hp-06-01)** or **[HP-05.02](#hp-05-02)**). Revise any affected capability in **[State the high-level capabilities (HP-06.03)](#hp-06-03)**.

**HP-06.05 Record constraints and open conditions - Dependency example**

| Dependency field | Example |
|---|---|
| Source | Existing assessment system |
| Required information | Assessment identity and changed date |
| Access | Unconfirmed |
| Available interface | Unconfirmed |

*The proposed design relies on assessment-date changes from an existing system. Access and the interface remain open conditions.*

**Deliverable complete:** The five sections describe one bounded proposal. The business contact and decision route are identified, expected value has a stated basis, and open conditions are visible. Take this request into Feasibility Analysis; record any decision to authorize that investigation.

Source basis: F01, F02, C-SD1, C-UC, F07, F10.

---

## Stage 2: Validate the approach and plan the work

Use the System Request to investigate what could prevent the proposal from working. Build a draft work list alongside this assessment, then use the findings to make a credible plan. A draft is enough to investigate a dependency; later review can change it.

<a id="hp-07"></a>
## HP-07 Feasibility Analysis

**Parent:** Create the project definition and design package  
**Stage:** 2 - Validate the approach and plan the work  
**Importance:** 95/100 | **Effort:** 7-14 h  
**Start with:** Bring **[System Request (HP-06)](#hp-06)**, the response options in **[Define outcomes and compare responses (HP-04.03)](#hp-04-03)**, and the team's capability and availability from **[Check capability and availability (HP-05.02)](#hp-05-02)**. A draft work list from **[Create the project work list (HP-08.01)](#hp-08-01)** can be prepared alongside this assessment.

Feasibility asks whether the proposed response is practicable and worthwhile. Investigate technical uncertainty, organizational use and the cost/value of the available options. Write an assessment with evidence and conditions, rather than treating enthusiasm or a planned diagram as proof that the system can be delivered.

![Four technical investigations, organizational use, and the options-and-recommendation work contribute to one Feasibility Analysis.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-composition.png)

Four technical investigations, organizational use, and the options-and-recommendation work contribute to one Feasibility Analysis.

<a id="hp-07-01"></a>
### HP-07.01 Assess knowledge of the service process

**Parent:** Feasibility Analysis | **Importance:** 75/100 | **Effort:** 1-2 h

![HP-07.01 location: Process knowledge.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-01-location.png)

**Bring forward:** Use Business Need from **[Write the business need (HP-06.02)](#hp-06-02)**, the list from **[State the high-level capabilities (HP-06.03)](#hp-06-03)**, and skills recorded in **[Check capability and availability (HP-05.02)](#hp-05-02)**.

1. Read the need and capabilities in the System Request. Identify the business decisions the proposed system must support and the rules the team must understand to describe them correctly.
2. Compare the business decisions and rules the system must support with the team's actual knowledge. Ask the people who perform the process to demonstrate an ordinary case and a difficult one. Verify an uncertain rule in its governing document or ask the person responsible for that rule to confirm it.
3. In the technical-feasibility section, record each important knowledge gap and its effect on the proposal. State what the team will do to resolve the gap and name the person responsible for that work; if no person has accepted responsibility, record that responsibility as unconfirmed. For example, an unclear rule about rescheduling can invalidate a whole use case even when the technology is familiar.

<a id="hp-07-02"></a>
### HP-07.02 Assess technology capability

**Parent:** Feasibility Analysis | **Importance:** 60/100 | **Effort:** 30-60 min

![HP-07.02 location: Technology capability.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-02-location.png)

**Bring forward:** Use integration and access questions from **[Record constraints and open conditions (HP-06.05)](#hp-06-05)**, plus relevant experience from **[Check capability and availability (HP-05.02)](#hp-05-02)**. A technology choice remains proposed unless a recorded constraint requires it.

1. Identify the technologies and interfaces the proposal would depend on, then establish who has relevant experience with them. Keep a proposed technology separate from an existing organizational requirement.
2. For a significant unknown, choose a small investigation that could answer it: inspect current vendor documentation, consult a responsible specialist or try a limited proof of the uncertain interaction. State what result would reduce the risk. An investigation is not a commitment to build the whole system.
3. Record the uncertainty, evidence, investigation owner and remaining limitation in technical feasibility. Where specialist support is needed, make its availability and cost a condition rather than assuming it exists.

<a id="hp-07-03"></a>
### HP-07.03 Assess size and complexity

**Parent:** Feasibility Analysis | **Importance:** 75/100 | **Effort:** 30-60 min

![HP-07.03 location: Size and complexity.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-03-location.png)

**Bring forward:** Use the scope from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)** and the list from **[State the high-level capabilities (HP-06.03)](#hp-06-03)**. Draft **[Create the project work list (HP-08.01)](#hp-08-01)** alongside this assessment.

1. Use the capability list and scope to identify what makes the proposed system large or difficult: the number of functions, participating roles, interfaces, data involved and places where work must be coordinated. Judge the proposed solution, not merely the number of pages in its design package.
2. Compare the system's complexity with the capability and resources expected to build and operate it. Where implementation resources or effort are unknown, record that uncertainty and obtain a suitable specialist's initial assessment before treating delivery as feasible.
3. Check capacity for this analysis and design package separately. Use the team's availability and draft project work list to judge whether the team can prepare and review the package.
4. Record which part could be reduced, phased or investigated first and what useful outcome that smaller version would still provide. Carry a scope change back to the business case and request before scheduling it as agreed work.

<a id="hp-07-04"></a>
### HP-07.04 Check compatibility and access

**Parent:** Feasibility Analysis | **Importance:** 100/100 | **Effort:** 2-4 h

![HP-07.04 location: Compatibility and access.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-04-location.png)

**Bring forward:** Use each required connection and open access question from **[Record constraints and open conditions (HP-06.05)](#hp-06-05)**, with its capability identifier from **[State the high-level capabilities (HP-06.03)](#hp-06-03)**. Investigate the real source here.

1. List the existing systems, devices and information sources the proposal must work with. For each connection, state the information needed, its source, its destination and who owns access to it.
2. Check the available interface, supported format and relevant operating limits with the owner or current documentation. Ask the access owner identified for that connection whether the team may use the interface, and record any permission that remains unconfirmed. Separate a demonstrated connection from a design assumption.
3. Record an unavailable or unconfirmed dependency with its effect and next investigation. If an interface must be simulated for the design, label the simulation and leave the real access question open.

**Change at the source:** Update the connection condition in **[Record constraints and open conditions (HP-06.05)](#hp-06-05)**. Send changed required behaviour back to **[State the high-level capabilities (HP-06.03)](#hp-06-03)**.

**HP-07.04 Check compatibility and access - Information-handoff example**

| Handoff field | Example |
|---|---|
| Source | Existing assessment system |
| Destination | Proposed booking system |
| Required data | Dependable assessment identifier and changed date |
| Mock demonstration | Proposed notification format only |
| Real-source access | Unconfirmed |

*The handoff requires a dependable assessment identifier and changed date. A mock demonstrates the proposed format while real-source availability remains unconfirmed.*

<a id="hp-07-05"></a>
### HP-07.05 Assess organizational use and support

**Parent:** Feasibility Analysis | **Importance:** 90/100 | **Effort:** 2-4 h

![HP-07.05 location: Organizational use and support.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-05-location.png)

**Bring forward:** Use the sponsor and authority route from **[Identify and confirm the sponsor (HP-06.01)](#hp-06-01)**, plus roles and capabilities already recorded in **[Business Case Selection and Justification (HP-04)](#hp-04)** and **[System Request (HP-06)](#hp-06)**.

1. Identify the sponsor, affected managers and people who would use or support the process. Ask how the proposal fits the business objective and what work it would add, remove or transfer between roles.
2. Walk a proposed ordinary case and an exception with those people. Ask who would own each decision and what would make the process impractical. Record actual support, concerns and disagreement separately from your expectations.
3. In organizational feasibility, state the changes needed for adoption: role agreement, training, operating ownership or another specific action. Agree with the people involved who will resolve each outstanding condition; if no person has accepted responsibility, record the owner as unconfirmed. Sponsor interest alone does not demonstrate that the service can operate the change.

<a id="hp-07-06"></a>
### HP-07.06 Recommend whether and how to proceed

**Parent:** Feasibility Analysis | **Importance:** 95/100 | **Effort:** 1-2 h

![HP-07.06 location: Options, cost and value; Recommendation, conditions and decision route.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-06-location.png)

**Bring forward:** Use the Feasibility Analysis findings (**[HP-07.01](#hp-07-01)**-**[HP-07.05](#hp-07-05)**), options from **[Define outcomes and compare responses (HP-04.03)](#hp-04-03)**, and value from **[Explain tangible and intangible value (HP-06.04)](#hp-06-04)**.

1. Compare the proposed response with the alternatives recorded in the business case, including continuing the present process. Consider expected benefit, likely delivery and operating cost, significant risks and the evidence still missing. Include access, learning, transition and support costs where they affect the decision.
2. Use estimates at the precision the evidence supports. A small project may need a simple cost/benefit comparison; a larger investment may require the organization's financial appraisal. Identify assumptions and the additional investigation needed instead of inventing a return on investment.
3. Recommend proceeding, reducing or phasing the scope, investigating a condition first, or not proceeding. Explain which findings drive that recommendation and who must decide. Update the business case and System Request when the recommended boundary or expected value changes.

**Deliverable complete:** You have a reasoned recommendation, the conditions attached to it and a named decision route. Use the accepted assumptions and boundary to schedule the work; keep unresolved conditions visible as risks or investigation tasks.

Source basis: F03, F01, C-ACT, F05, F10, F02, C-UC, F07.

<a id="hp-08"></a>
## HP-08 Project Plan

**Parent:** Create the project definition and design package  
**Stage:** 2 - Validate the approach and plan the work  
**Importance:** 75/100 | **Effort:** 2.5-5 h setup including one update; allow more for later updates  
**Start with:** Bring the boundary from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**, the people and availability from **[Group Charter (HP-05)](#hp-05)**, and the recommendation and open decisions from **[Recommend whether and how to proceed (HP-07.06)](#hp-07-06)**. Drafting the work list may begin while feasibility is still being investigated.

The deliverable hierarchy says what the package contains. The work plan says who will produce it, how much effort it needs and when work can happen given its inputs and people's availability. Keep those views connected while allowing investigation and review to revise an earlier decision.

![The work list and schedule are two views of one plan. Progress and decision records keep those views current.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-08-composition.png)

The work list and schedule are two views of one plan. Progress and decision records keep those views current.

<a id="hp-08-01"></a>
### HP-08.01 Create the project work list

**Parent:** Project Plan | **Importance:** 65/100 | **Effort:** 1-2 h

![HP-08.01 location: Work list, owners and reviews.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-08-01-location.png)

**Bring forward:** Use this guide's artifact titles, the boundary from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**, and owners from **[Name the team and assign responsibilities (HP-05.01)](#hp-05-01)**. Add use case coverage when recorded.

**HP-08.01 - Work breakdown: deliverables and their component tasks**

```mermaid
flowchart TD
    P["Project definition and design package - excerpt"]
    A["HP-11 Activity Diagram"]
    S["HP-15 Sequence Diagram"]
    A1["HP-11.01 Action map"]
    A2["HP-11.02 Drawing"]
    S1["HP-15.01 Participants"]
    S2["HP-15.02 Branching"]
    S3["HP-15.03 Drawing"]
    P --- A
    P --- S
    A --- A1
    A --- A2
    S --- S1
    S --- S2
    S --- S3
```

Read down from the package to a deliverable and then to the tasks that produce it. The lines mean belongs to, not happens before. This excerpt shows two deliverables; use the full issue list for the complete package.

Guide example. Abbreviated box labels refer to the existing child issues; notation follows the work-breakdown guidance in F06.

1. Create an epic for the project package and use the artifact titles in this guide as parent issues. Copy their child tasks beneath them. Create a separate set of narrative, activity and sequence tasks for each use case that needs detailed modelling, reusing **[Use Case Narrative (HP-10)](#hp-10)**, **[Activity Diagram (HP-11)](#hp-11)** and **[Sequence Diagram (HP-15)](#hp-15)**. Copy the actual use case IDs and names from **[Link use cases to their narratives and diagrams (HP-09.02)](#hp-09-02)** into those tasks.
2. For each output, include the work to gather its inputs, prepare a draft, review it and make corrections. Name an owner and reviewer. Write tasks as actions producing something inspectable, such as an agreed scope paragraph or a sequence drawing.
3. Use a work-breakdown view to check that the necessary work is covered. Put dependencies in a separate field or schedule: being below the same parent does not tell you which task can start first. Use this first list in the size assessment, then refine it when feasibility changes the scope.

<a id="hp-08-02"></a>
### HP-08.02 Estimate and schedule the work

**Parent:** Project Plan | **Importance:** 75/100 | **Effort:** 1-2 h

![HP-08.02 location: Estimates, dependencies and dates.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-08-02-location.png)

**Bring forward:** Use **[Create the project work list (HP-08.01)](#hp-08-01)**, availability from **[Check capability and availability (HP-05.02)](#hp-05-02)**, and the recommendation, conditions and decision status from **[Recommend whether and how to proceed (HP-07.06)](#hp-07-06)**.

**HP-08.02 - Gantt schedule: work placed on dates**

```mermaid
gantt
    title Illustrative schedule - January 2027
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    excludes weekends
    Draft narrative :n1, 2027-01-04, 2d
    Draw activity :a1, after n1, 1d
    Draft Class Diagram :c1, after n1, 2d
    Draw sequence :s1, after c1 a1, 2d
```

Each row is a task; each bar shows its planned dates. The activity and class drafts can overlap after the narrative is available. Sequence work follows those drafts. These dates illustrate placement and overlap, not effort estimates for your project.

Guide example. A short schedule excerpt, using the planning and estimation principles in F05 and F11. Keep owners, review time and dependency details in the work plan.

1. Estimate the active work needed for each task using a small comparable task, a breakdown of its parts or advice from the person doing it. Record a range where uncertainty is material and identify the assumption behind it.
2. Distinguish effort from duration. Two hours of work may take several calendar days if the next hour depends on a business response or reviewer. Use real availability, required inputs and review time to place tasks in order.
3. Apply the recommendation and its recorded decision status from **[Recommend whether and how to proceed (HP-07.06)](#hp-07-06)** before making commitments. Keep dates provisional where investigation or authorization remains open. Reserve learning and review time. In the schedule, show output, owner, reviewer, dependencies, planned dates and estimate basis.

<a id="hp-08-03"></a>
### HP-08.03 Maintain the plan and decision history

**Parent:** Project Plan | **Importance:** 55/100 | **Effort:** 30-60 min per update

![HP-08.03 location: Progress, changed decisions and dated snapshots.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-08-03-location.png)

**Bring forward:** Use the current list from **[Create the project work list (HP-08.01)](#hp-08-01)**, dates from **[Estimate and schedule the work (HP-08.02)](#hp-08-02)**, and actual saved outputs, reviews and decisions since the last update.

1. As work happens, update actual progress from the saved output and review result. Record the change made, the person responsible and the version or issue that demonstrates it. Use actual dates rather than filling a plan with assumed history.
2. When a decision changes scope, a rule or a model, record the reason and update the affected tasks and documents. Tell the people whose work depends on the changed information. Keep a named unresolved decision attached to the task it blocks.
3. Review the next available work at each check-in and keep a dated plan snapshot with the package at handover. This is a recurring task; its effort allowance is per update, not a promise that all planning ends after the first schedule.

**Deliverable complete:** The next tasks have owners, usable inputs and realistic time allowances. The plan is a working record: maintain it while moving into use case analysis.

Source basis: F05, F06, F11, F08.

---

## Stage 3: Model Use Cases

Create the Use Case Diagram to identify the system boundary, actors and business goals. Record which use cases the narrative and diagram deliverables will describe, then write each Use Case Narrative and its matching Activity Diagram. The Class Diagram and Sequence Diagrams use those same named goals and business rules.

<a id="hp-09"></a>
## HP-09 Use Case Diagram

**Parent:** Create the project definition and design package  
**Stage:** 3 - Model Use Cases  
**Importance:** 85/100 | **Effort:** 3.5-6 h  
**Start with:** Bring the agreed version boundary from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)** and the capability list from **[State the high-level capabilities (HP-06.03)](#hp-06-03)**.

A Use Case Diagram shows the business goals that outside actors need the system to support. Each use case names one goal, such as Request a booking. Establish the system boundary, then identify the actors and their goals. The diagram shows participation; the Use Case Narrative describes the steps and results of one goal.

![The Use Case Diagram shows actors and goals. Its companion inventory keeps stable goal identities and the links to detailed artifacts.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-09-composition.png)

The Use Case Diagram shows actors and goals. Its companion inventory keeps stable goal identities and the links to detailed artifacts.

<a id="hp-09-01"></a>
### HP-09.01 Identify roles and the goals they bring

**Parent:** Use Case Diagram | **Importance:** 85/100 | **Effort:** 2-3 h

![HP-09.01 location: Goal IDs, names, actors, outcomes and capabilities.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-09-01-location.png)

**Bring forward:** Use the boundary from **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)** and capabilities from **[State the high-level capabilities (HP-06.03)](#hp-06-03)**. Establish roles and goal names here.

1. Read the agreed scope and high-level capabilities. Write a boundary statement naming what this system is responsible for. For each interaction, identify the outside role that supplies information, requests an outcome or receives a result.
2. Treat an actor as a role relative to that boundary. The same person can perform different roles, and an outside system can be an actor. An internal controller or database is part of the design, not an outside actor merely because it performs work. Record a timed starting event as an event; show a scheduling-service actor only if an actual outside service interacts.
3. Ask what useful result each actor needs. Name each use case with a verb and object, such as Request a booking.
4. In the use case inventory accompanying the Use Case Diagram, give each goal a stable project ID and record its actor, outcome and capability reference. This ID identifies the business goal; HP IDs identify work in this manual. Keep the goal ID when wording or models are revised.

**Change at the source:** Change an expanded system boundary in **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**, then update **[State the high-level capabilities (HP-06.03)](#hp-06-03)**.

<a id="hp-09-02"></a>
### HP-09.02 Link use cases to their narratives and diagrams

**Parent:** Use Case Diagram | **Importance:** 85/100 | **Effort:** 30-60 min

![HP-09.02 location: Narrative, activity and sequence links; coverage and changes.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-09-02-location.png)

1. Open the use case inventory from **[Identify roles and the goals they bring (HP-09.01)](#hp-09-01)**. Identify business-specific goals whose decisions, handoffs or exception paths need explanation, and agree the modelling coverage with the business representative. Routine account actions are poor examples when they do not explain the business problem.
2. In the same inventory, add columns for Use Case Narrative, Activity Diagram and Sequence Diagram. For each goal that needs these models, create its own artifact files using **[Use Case Narrative (HP-10)](#hp-10)**, **[Activity Diagram (HP-11)](#hp-11)** and **[Sequence Diagram (HP-15)](#hp-15)**. Link the goal's stable ID and name to those files. Record who agreed to this coverage and when.
3. Keep every other in-scope use case in the inventory and Use Case Diagram. Record which narratives and diagrams exist, are in progress or remain to be prepared. Each artifact describes the goal named on it; the remaining business goals still need the analysis appropriate to the project.
4. If different use cases need detailed models later, first compare that proposed change with the agreed scope and capabilities. If modelling different use cases would change the boundary or a promised capability, review the boundary with the business owner or proposed sponsor in **[Set the scope and obtain sponsor agreement (HP-04.02)](#hp-04-02)**, and check the capability list with the business representative in **[State the high-level capabilities (HP-06.03)](#hp-06-03)**. Obtain the affected agreement through the recorded decision route before treating the changed promise as agreed work.
5. When changing which use cases have detailed models, update the artifact links in the inventory and record the date and reason. Keep an old goal and its ID in the inventory if it remains in scope. A different goal keeps its own ID; the earlier goal ID is not reassigned to it.
6. Retain earlier model revisions when modelling coverage changes. Update the artifacts for a changed goal or create a separate narrative, activity and sequence for a new goal, keeping the goal ID and name consistent across its files. Then update **[Project Plan (HP-08)](#hp-08)**.

**HP-09.02 - Example links from use cases to artifacts**

| Use case ID | Use case name | Use Case Narrative | Activity Diagram | Sequence Diagram |
|---|---|---|---|---|
| UC-04 | Request a booking | Request a booking (**[HP-10](#hp-10)**) | Request a booking (**[HP-11](#hp-11)**) | Request a booking (**[HP-15](#hp-15)**) |
| UC-07 | Revise a booking | Revise a booking (**[HP-10](#hp-10)**) | Revise a booking (**[HP-11](#hp-11)**) | Revise a booking (**[HP-15](#hp-15)**) |

*Each row identifies a separate goal and its own artifact set. The goal names here illustrate file titles; HP IDs point to the reusable instructions in this guide. Keep actual artifact links in your project inventory.*

<a id="hp-09-03"></a>
### HP-09.03 Draw and review the Use Case Diagram

**Parent:** Use Case Diagram | **Importance:** 75/100 | **Effort:** 1-2 h

![HP-09.03 location: Whole Use Case Diagram.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-09-03-location.png)

**Bring forward:** Use the boundary, actors and goal inventory from **[Identify roles and the goals they bring (HP-09.01)](#hp-09-01)**. Include all in-scope use cases, whether or not detailed narratives and diagrams are available.

**HP-09.03 - Use-case diagram: outside roles and their goals**

![Use-case diagram: outside roles and their goals](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/HP-09-use-case.png)

The stick figures are actor roles outside the system boundary; the ovals are business goals with stable use case IDs. Staff participate in both example goals. Lines show participation, not step order. The complete project diagram also retains any other in-scope goals.

Guide example using C-UC notation. The overview keeps both example goals; the detailed examples follow Request a booking (UC-04).

1. Draw the named system boundary. Put the actor roles outside it and the goal-named use cases inside it. Connect each actor to the goals in which it participates with solid association lines. These lines show participation, not the order of events.
2. Use include when required behaviour has genuinely been extracted into a reusable use case; its dashed arrow points to the included case. Use extend for a conditional optional addition; its arrow points to the base case being extended. Keep simple goals as simple goals when neither relationship helps explain them.
3. Walk the overview with someone who knows the service. Follow an ordinary and a difficult case verbally, checking missing goals, actor participation, scope and consistent names. Record corrections and change the drawing and use-case list together. Keep the editable diagram and identify its figure in the project package.

**Deliverable complete:** The Use Case Diagram and inventory identify the system boundary, outside actors and in-scope goals. The use case inventory states which use case each narrative, activity and sequence will describe; other in-scope goals remain visible.

Source basis: C-UC, C-NAR.

<a id="hp-10"></a>
## HP-10 Use Case Narrative

**Parent:** Create the project definition and design package  
**Stage:** 3 - Model Use Cases  
**Importance:** 90/100 | **Effort:** 5.5-10 h per use case  
**Start with:** Use the inventory in **[Link use cases to their narratives and diagrams (HP-09.02)](#hp-09-02)** to identify the goal ID, name, actor, result and artifact file for this narrative. Follow the modelling work scheduled in **[Project Plan (HP-08)](#hp-08)**, and repeat this procedure for each goal in the agreed coverage. **[Use Case Diagram (HP-09)](#hp-09)** supplies its actor-goal connections.

A Use Case Narrative is the written description of one business goal: its actors, starting conditions, normal and alternative paths, exceptions and end states. Repeat these tasks for each goal in the agreed modelling coverage, keeping a separate narrative for each goal. Its actual ID and name also identify the matching Activity Diagram and Sequence Diagram. The booking story below is a worked example.

![One narrative uses the supplied template: the opening fields, three kinds of flow, and the closing reference, outcome and author fields.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-10-composition.png)

One narrative uses the supplied template: the opening fields, three kinds of flow, and the closing reference, outcome and author fields.

<a id="hp-10-01"></a>
### HP-10.01 Define the goal and starting conditions

**Parent:** Use Case Narrative | **Importance:** 85/100 | **Effort:** 1-2 h per use case

![HP-10.01 location: Use Case Name; Description; Actors; Assumptions / Constraints; Pre-Conditions.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-10-01-location.png)

1. From **[Link use cases to their narratives and diagrams (HP-09.02)](#hp-09-02)**, open the inventory row for the goal whose narrative you are preparing. Copy its stable ID, exact name, actor and intended result into the narrative. In Description, state the goal and successful completion; in Actors, name the participating outside roles. Internal classes are defined later in **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**.
2. In Assumptions / Constraints, reuse relevant limits from **[Record constraints and open conditions (HP-06.05)](#hp-06-05)** and separate unverified assumptions from established rules.
3. In Pre-Conditions, state what must already be true. State the trigger separately: the event that starts the use case. The narrative template places them in one box, but they answer different questions.
4. Review the goal, actors, assumptions, constraints, preconditions and trigger with the business representative before relying on them. For a timed start or date change, specify the assessment or booking identity and the time condition. Within that timed or date-change process, describe what happens if a check repeats: name the role or system that performs the check and explain what the check does. If the same process updates an existing case, name the role or system that makes the update and describe the update. Keep an undecided rule in Notes with the person or evidence needed to resolve it.

**Change at the source:** Correct a goal or actor in **[Identify roles and the goals they bring (HP-09.01)](#hp-09-01)**, then update the use case inventory in **[Link use cases to their narratives and diagrams (HP-09.02)](#hp-09-02)**.

<a id="hp-10-02"></a>
### HP-10.02 Write the normal sequence of work

**Parent:** Use Case Narrative | **Importance:** 90/100 | **Effort:** 2-3 h per use case

![HP-10.02 location: Basic Flow.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-10-02-location.png)

**Bring forward:** Use the goal ID and name, actors, preconditions and trigger recorded in **[Define the goal and starting conditions (HP-10.01)](#hp-10-01)**. Write the Basic Flow for that same use case.

1. Walk one ordinary successful occurrence with the person who performs or owns the process. Begin at the trigger and proceed to the successful result. Give this Basic Flow an identifier and brief name.
2. Number the rows. Put one user action beside the system response that follows it. Where the result depends on information that an action or response creates or changes, state that information in the row. Split a row when it hides several exchanges or a separate decision. Keep the business behaviour understandable before choosing internal classes.
3. For a timed or system-initiated step, identify the starting event and describe the system action explicitly; do not invent a human action merely to fill the template's User Action column.
4. Mark the steps at which another permitted path or an error may arise; do not insert every branch into the normal sequence. You will describe those paths in the next two tasks. Keep the numbered normal flow as their common reference.

**Change at the source:** Correct the trigger or successful result in **[Define the goal and starting conditions (HP-10.01)](#hp-10-01)**. A different goal returns to **[Link use cases to their narratives and diagrams (HP-09.02)](#hp-09-02)**.

**HP-10.02 - Use Case Narrative: Request a booking (UC-04), Basic Flow excerpt**

| Step | User action | System response |
|---|---|---|
| 2 | Student submits the assessment and request details. | System stores a request awaiting staff review. |

*Step 2 stores an initial request awaiting staff review. A confirmed booking occurs only after the later agreed checks succeed.*

<a id="hp-10-03"></a>
### HP-10.03 Write the allowed alternative paths

**Parent:** Use Case Narrative | **Importance:** 80/100 | **Effort:** 1-2 h per use case

![HP-10.03 location: Alternative Flows.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-10-03-location.png)

**Bring forward:** Use the numbered Basic Flow from **[Write the normal sequence of work (HP-10.02)](#hp-10-02)**. Each alternative retains its starting step, condition and exact rejoin or separate ending.

1. Review each decision in the normal flow and ask which other allowed outcome the process supports. These are alternative flows in the provided template. Give each one an ID and state the normal step and condition from which it branches.
2. Write the changed user actions and system responses as numbered rows. Then state the exact normal step it rejoins or the distinct result with which it ends. A reader should be able to follow the path without guessing where the main sequence resumes.
3. Check the path with the business representative. Where the rule is uncertain, record the question instead of choosing the convenient branch. Keep any record update and notification aligned with the alternative's actual result.

**Change at the source:** Correct a missing decision or rejoin point in **[Write the normal sequence of work (HP-10.02)](#hp-10-02)**. Change the success definition in **[Define the goal and starting conditions (HP-10.01)](#hp-10-01)**.

**HP-10.03 - Activity Diagram: Request a booking (UC-04), alternative path**

```mermaid
flowchart TD
    D{"Use another allowed arrangement?"}
    N("Staff keep the normal arrangement")
    A("Staff choose another allowed arrangement")
    M{"Rejoin"}
    C("System confirms the booking - normal flow")
    D -->|no| N
    D -->|yes| A
    N --> M
    A --> M
    M --> C
```

*Staff can keep the normal arrangement or choose another allowed one. The lower diamond merges either path back into the same confirmation step.*

<a id="hp-10-04"></a>
### HP-10.04 Write failure and recovery paths

**Parent:** Use Case Narrative | **Importance:** 90/100 | **Effort:** 1-2 h per use case

![HP-10.04 location: Exception Flows.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-10-04-location.png)

**Bring forward:** Use **[Write the normal sequence of work (HP-10.02)](#hp-10-02)** and **[Write the allowed alternative paths (HP-10.03)](#hp-10-03)**, retaining their step references, record identities and information already captured.

1. Inspect the normal flow and any alternatives already drafted for failures that matter to the business: missing information, rejected work, unavailable resources or an exchange that fails. These are Exception Flows in the provided template, rather than programming exception statements.
2. For each failure, give its ID, originating step and condition. State what the system reports, what information it keeps or changes, and who acts next. Write the recovery steps or the blocked ending. Make the resulting status clear enough that another person can resume the case safely.
3. Check whether the failure could leave a misleading success state or lose the existing record. Resolve that behaviour in the narrative before drawing it. When more alternative paths are added, revisit their possible failures.

**Change at the source:** Correct missing inputs in the affected path in **[Use Case Narrative (HP-10)](#hp-10)**. Repeat the failure result in **[Finish the end conditions and narrative record (HP-10.05)](#hp-10-05)**.

**HP-10.04 - Activity Diagram: Request a booking (UC-04), exception and recovery**

```mermaid
flowchart TD
    D{"Request details complete?"}
    N("System continues the normal flow")
    P("System marks request: Awaiting details")
    C("Contact obtains the missing details")
    D -->|yes| N
    D -->|no| P
    P --> C
    C -->|details supplied| D
```

*The system keeps an incomplete request awaiting details. A contact obtains the missing details; the completeness check then repeats before the normal flow continues.*

<a id="hp-10-05"></a>
### HP-10.05 Finish the end conditions and narrative record

**Parent:** Use Case Narrative | **Importance:** 85/100 | **Effort:** 30-60 min per use case

![HP-10.05 location: “Includes” Use-Cases; Post-Condition; Comments/Concerns/Issues/Notes; Created by.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-10-05-location.png)

**Bring forward:** Use the normal, alternative and failure endings already written in **[Use Case Narrative (HP-10)](#hp-10)**. Match reused goals against **[Draw and review the Use Case Diagram (HP-09.03)](#hp-09-03)**.

1. In Includes Use-Cases, list only the required reused behaviour actually referenced in the flows, or state that none is used. Match the names and include relationships in the overview.
2. In Post-Condition, state the information, record status and outputs at every distinct ending: ordinary success, alternative success and failure or blocked work. Read each flow through to its end and check that the Post-Condition field describes what that path actually achieved.
3. In Comments / Concerns / Issues / Notes, keep unresolved rules with a responsible person or source to consult. Add the actual author and date in Created by. Use this narrative as the input for **[Activity Diagram (HP-11)](#hp-11)**. If drawing that activity diagram reveals a correction, update both the narrative and the activity diagram.

**Deliverable complete:** The goal, participants, start, numbered paths and end states describe the same occurrence. Open the matching activity task and turn those paths into actions and decisions; keep unresolved rules identifiable.

Source basis: C-NAR, C-ACT.

<a id="hp-11"></a>
## HP-11 Activity Diagram

**Parent:** Create the project definition and design package  
**Stage:** 3 - Model Use Cases  
**Importance:** 80/100 | **Effort:** 3-5 h per use case  
**Start with:** **[Use Case Narrative (HP-10)](#hp-10)**: its actual use case ID and name, trigger, numbered paths, conditions, responsibility changes and end states. Activity Diagram describes this same use case.

The activity diagram shows the paths of work in **[Use Case Narrative (HP-10)](#hp-10)**, including decisions, responsibility changes and endings. Use the written flows as its input. Its main question is what happens next under each condition; object-to-object messages are the later sequence diagram's job.

![A working list extracts actions and conditions from the narrative. The drawing and trace task turns those inputs into one Activity Diagram.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-11-composition.png)

A working list extracts actions and conditions from the narrative. The drawing and trace task turns those inputs into one Activity Diagram.

<a id="hp-11-01"></a>
### HP-11.01 Map actions, decisions and responsibility

**Parent:** Activity Diagram | **Importance:** 75/100 | **Effort:** 1-2 h per use case

![HP-11.01 location: Actions, responsibilities, conditions and narrative-step references.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-11-01-location.png)

1. Open **[Use Case Narrative (HP-10)](#hp-10)** and mark its trigger and each ending. Extract the normal actions, then add the actions that appear only in alternative and exception flows. Keep the numbered narrative step beside each item in a working list.
2. Identify the role or system responsible for each action. Group actions into responsibility lanes when the handoff matters. For each decision, write the conditions selecting its outgoing paths, and note the stated rejoin or ending.
3. Identify any work that genuinely proceeds in parallel and any important information passed between actions. This preparation determines the control nodes and information flows you will need; it also exposes a missing decision or handoff in the narrative.

<a id="hp-11-02"></a>
### HP-11.02 Draw and trace the activity diagram

**Parent:** Activity Diagram | **Importance:** 80/100 | **Effort:** 2-3 h per use case

![HP-11.02 location: Whole Activity Diagram.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-11-02-location.png)

**Bring forward:** Use actions, roles, branch conditions and narrative step references from **[Map actions, decisions and responsibility (HP-11.01)](#hp-11-01)**. Carry forward the actual use case ID and name from **[Use Case Narrative (HP-10)](#hp-10)**.

**HP-11.02 - Activity Diagram - Request a booking (UC-04)**

```mermaid
flowchart TD
    start((" "))
    submit("Student: submit request")
    store("System: store request awaiting review")
    check("Staff: check arrangement")
    available{"Arrangement available?"}
    confirm("System: confirm booking")
    pending("System: keep request awaiting review")
    finish((("End")))
    start --> submit --> store --> check --> available
    available -->|yes| confirm
    available -->|no| pending
    confirm --> finish
    pending --> finish
    style start fill:#172B30,stroke:#172B30
    style finish fill:#ffffff,stroke:#172B30,color:#172B30
```

Follow the arrows from the filled start circle. The lanes identify Student, Staff and System actions. Staff check whether an arrangement is available; the yes and no paths lead to different recorded statuses. The ringed ending closes the activity.

Guide example using C-ACT notation. Your narrative supplies the actual checks and additional paths.

1. Place the start and draw the normal action path with arrows in execution order. Put each action in its responsible lane where lanes are used. Add a decision diamond where a condition chooses the next path and label those outgoing paths so the choice is explicit.
2. Bring alternative paths together with a merge diamond when only one path was taken; a merge does not wait for all inputs.
3. Use fork and join bars for real parallel work: a join synchronizes the incoming work, so do not use one to wait for mutually exclusive alternatives.
4. If an action or check repeats, draw a loop back to it.
5. Use an activity-final, a filled circle inside a ring, to end the whole activity. Use a flow-final, a circle containing an X, when that path ends while other activity work may continue.
6. If the process needs to show an important item of information passed between actions, show that item as a named, square-cornered object rectangle on an object flow between the actions producing and using it.
7. Trace every narrative path through the completed drawing. Compare the condition, responsible role, changed information and ending. Correct missing branches and contradictory results in both the narrative and drawing. Keep the editable source with a descriptive caption in the project package.

**Change at the source:** Correct drawing omissions here. If you change a business path, update **[Use Case Narrative (HP-10)](#hp-10)**. If you change an ending, also update **[Finish the end conditions and narrative record (HP-10.05)](#hp-10-05)**.

**Deliverable complete:** Every relevant written path can be followed through the drawing to a compatible result. Keep this activity beside its narrative when assigning responsibilities to classes and designing messages.

Source basis: C-ACT, C-NAR.

---

## Stage 4: Design objects and interactions

Use **[Class Diagram (HP-14)](#hp-14)** to define object types and their responsibilities. Prepare a Sequence Diagram for the use case described in each Use Case Narrative. Compare the messages with class operations; correct the narrative too when a design question exposes an unresolved business rule.

<a id="hp-14"></a>
## HP-14 Class Diagram

**Parent:** Create the project definition and design package  
**Stage:** 4 - Design objects and interactions  
**Importance:** 90/100 | **Effort:** 5-9 h  
**Start with:** Bring the narratives prepared using **[Use Case Narrative (HP-10)](#hp-10)**, including their record identities, retained information and end states. Compare the matching Activity Diagrams, prepared using **[Activity Diagram (HP-11)](#hp-11)**, to check handoffs.

A Class Diagram describes the kinds of objects the system needs, their attributes, operations and relationships. A Booking is a class; request:Booking and booking42:Booking are individual objects used in sequence examples. Use the business information and behaviour in the project's Use Case Narratives to decide which classes are needed and what each supports.

![Class names, attributes, operations and relationships combine in one shared Class Diagram. Drawing and reconciliation review that same figure.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-14-composition.png)

Class names, attributes, operations and relationships combine in one shared Class Diagram. Drawing and reconciliation review that same figure.

<a id="hp-14-01"></a>
### HP-14.01 Define classes and their responsibilities

**Parent:** Class Diagram | **Importance:** 90/100 | **Effort:** 2-4 h

![HP-14.01 location: Class names and responsibilities; Attributes and types; Operations, parameters and results; Candidate classes and supporting use-case steps.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-14-01-location.png)

**Bring forward:** Use the narratives prepared using **[Use Case Narrative (HP-10)](#hp-10)**: record identities, retained information and end states. Choose class names and operation owners here.

1. Read each narrative in the agreed modelling coverage for information that must be distinguished, retained or changed. Group related information into candidate business objects. For each candidate, explain its responsibility and name the use case step that needs it; a noun in the narrative is a candidate to investigate, not an automatic class.
2. List each required attribute with its name, type and meaning. Include the identity and status information that the use cases depend on. An actor role and a stored record about a person are different modelling decisions, so establish why the system needs that record.
3. List the operations each class must support, including the information received and result or state change. Assign responsibility deliberately. If later sequence work reveals an unowned action, return here to decide which class should perform it.

**Change at the source:** Resolve a missing business fact in the affected narrative path. If later sequence work exposes an unowned call, assign its responsibility here in **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**.

**HP-14.01 Define classes and their responsibilities - Class diagram excerpt**

```mermaid
classDiagram
    class Booking {
        +String bookingId
        +String status
        +confirm() String
    }
```

*Booking keeps its identifier and status. The confirm operation changes the status without replacing the record identity.*

<a id="hp-14-02"></a>
### HP-14.02 Define relationships and allowed counts

**Parent:** Class Diagram | **Importance:** 90/100 | **Effort:** 1-2 h

![HP-14.02 location: Relationships, role labels and multiplicities; Relationship sentences and counts in both directions.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-14-02-location.png)

**Bring forward:** Use candidate classes and meanings from **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**. Check the relevant narrative for the actual relationship and allowed counts; resolve missing rules here.

1. Write a sentence describing each needed relationship between classes. Read it in both directions: for one instance of A, how many B instances may or must be related, and for one B, how many A instances? Confirm the rule with the use case and business evidence.
2. Translate those answers into multiplicities at the relationship ends. For example, 0..1 allows an optional single instance, 1 requires one, and 0..* allows zero or more. The number near Booking states how many bookings one instance at the opposite end may have.
3. Use generalization only for a genuine specialized kind of the general class; the open triangle points to the general class. Use a whole-part relationship only when its ownership and lifetime meaning has been established. The notation alone does not prescribe database deletion behaviour.

**Change at the source:** Clarify a class in **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**. Resolve an unconfirmed relationship rule with the business representative and update the relevant narrative Notes before finalizing its multiplicity.

**HP-14.02 Define relationships and allowed counts - Class diagram relationship excerpt**

```mermaid
classDiagram
    class Student
    class Booking
    Student "1" -- "0..*" Booking : has bookings
```

*In these example rules, each Booking belongs to one Student and a Student may have zero or more Bookings. The number at each end describes the allowed count at that end.*

<a id="hp-14-03"></a>
### HP-14.03 Draw and reconcile the Class Diagram

**Parent:** Class Diagram | **Importance:** 80/100 | **Effort:** 2-3 h

![HP-14.03 location: Whole Class Diagram.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-14-03-location.png)

**Bring forward:** Use names, attributes and operations from **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**, plus relationships and counts from **[Define relationships and allowed counts (HP-14.02)](#hp-14-02)**.

**HP-14.03 - Class Diagram: a minimal confirmation excerpt**

```mermaid
classDiagram
    class Student {
        +String studentId
    }
    class Booking {
        +String bookingId
        +String status
        +confirm() String
    }
    class BookingDesk {
        +confirmBooking(bookingId: String) String
    }
    Student "1" -- "0..*" Booking : has bookings
    BookingDesk ..> Booking : uses
```

Student and Booking show the association and its allowed counts. Booking keeps its identifier and status. BookingDesk calls Booking.confirm(); these same operations appear in the sequence example.

Guide example using R-CLASS and R-ASSOC.

1. Draw each class with its name, attributes and operations in separate compartments. Use a consistent notation for attribute types and operation parameters and results, so a reader can tell what information is stored and what action can be requested.
2. Add the relationships, meaningful role labels and allowed counts established above. Use the number of classes the use cases need. Check that each narrative ending can be represented by the model, including an unresolved request or proposed change that has not become a confirmed arrangement.
3. As sequence drafts become available, compare the operation calls with the receiving classes. Add, reassign or correct a responsibility when necessary and update both models. Keep the editable diagram and its descriptive caption with the design package.

**Change at the source:** Return an unowned operation to **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**, or a disputed count to **[Define relationships and allowed counts (HP-14.02)](#hp-14-02)**. Update affected sequence calls.

**Deliverable complete:** The chosen classes can represent the use cases' information and outcomes. Use these responsibility decisions to select sequence participants, then reconcile the model as interactions expose missing or misplaced work.

Source basis: R-CLASS, R-OPER, R-ATTR, C-SEQ, R-ASSOC, R-UML, P-CLASS.

<a id="hp-15"></a>
## HP-15 Sequence Diagram

**Parent:** Create the project definition and design package  
**Stage:** 4 - Design objects and interactions  
**Importance:** 80/100 | **Effort:** 5-8 h per use case  
**Start with:** **[Use Case Narrative (HP-10)](#hp-10)** for the use case ID, trigger, paths and end states; **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)** for assigned operations. Compare **[Activity Diagram (HP-11)](#hp-11)** as its draft becomes available.

A Sequence Diagram shows the object and actor messages that carry out the use case described in **[Use Case Narrative (HP-10)](#hp-10)**. Keep that use case's ID and name on this diagram. Each lifeline represents one participant. Read events down its lifeline and follow messages from sender to receiver. Vertical spacing does not measure duration or impose an order on unrelated work. **[Class Diagram (HP-14)](#hp-14)** supplies the object types and operation responsibilities.

![Participant and interaction records supply one Sequence Diagram. Conditional/repeated paths extend that figure; drawing and checking review the whole interaction.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-15-composition.png)

Participant and interaction records supply one Sequence Diagram. Conditional/repeated paths extend that figure; drawing and checking review the whole interaction.

<a id="hp-15-01"></a>
### HP-15.01 List participants and ordered messages

**Parent:** Sequence Diagram | **Importance:** 80/100 | **Effort:** 2-3 h per use case

![HP-15.01 location: Participants and ordered exchanges with narrative-step references.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-15-01-location.png)

1. Open **[Use Case Narrative (HP-10)](#hp-10)** and keep its actual use case ID, name, starting actor, trigger, numbered paths and end states. Use the class names and assigned operations from **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)** to choose participants. Include the starting outside role or actual timed event; add a scheduling-service actor only if a real outside service interacts.
2. Name each object participant as an individual instance and its class, such as request:Booking. If a screen or coordinating object is needed, state its responsibility explicitly. Do not introduce an unexplained object merely to give an arrow somewhere to land.
3. For each exchange, record the originating narrative step, sender, receiver, requested operation or message, information passed and result. Split a system response into separate interactions when different responsibilities are involved. These ordered records become the message arrows.

**Change at the source:** Correct missing business exchanges in **[Write the normal sequence of work (HP-10.02)](#hp-10-02)**. Assign unowned operations in **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**, then repeat their exact names here.

**HP-15.01 - Ordered interaction records: successful confirmation**

| Step | From | To | Message |
|---|---|---|---|
| 1 | Staff | desk:BookingDesk | confirmBooking(bookingId) |
| 2 | desk:BookingDesk | request:Booking | confirm() |
| 3 | request:Booking | desk:BookingDesk | Confirmed (reply) |
| 4 | desk:BookingDesk | Staff | Confirmed (reply) |

*Example path after Staff find an available arrangement. These four records become the four messages in the Sequence Diagram.*

<a id="hp-15-02"></a>
### HP-15.02 Specify conditional and repeated interactions

**Parent:** Sequence Diagram | **Importance:** 80/100 | **Effort:** 1-2 h per use case

![HP-15.02 location: Alternative, failure and repeated interactions and their results.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-15-02-location.png)

**Bring forward:** Use participants and messages from **[List participants and ordered messages (HP-15.01)](#hp-15-01)**, plus alternative and failure conditions, retained records and endings from **[Use Case Narrative (HP-10)](#hp-10)**.

1. Read the narrative's alternative and exception flows and locate where their interactions depart from the normal messages. For each condition, list the changed messages and their results, then identify where the normal interaction resumes or ends. Preserve a failure's retained information and resulting status. If this use case has no alternative, failure or repeated interactions, continue to **[Draw and check the sequence diagram (HP-15.03)](#hp-15-03)**.
2. Use an alt frame for a choice between interaction paths and an opt frame for one optional path. Label each path with its condition, such as [arrangement available] and [else].
3. Use a loop frame for messages that repeat. State what is checked before another repetition, such as [more requests to process], so its stopping point is clear.
4. Keep business timing and duplicate-prevention rules explicit in the narrative and model. A loop frame by itself does not establish a seven-day trigger, reliable message delivery or exactly-once initiation. Identify the record or decision that makes a repeated request safe where the use case requires it.

<a id="hp-15-03"></a>
### HP-15.03 Draw and check the sequence diagram

**Parent:** Sequence Diagram | **Importance:** 70/100 | **Effort:** 2-3 h per use case

![HP-15.03 location: Whole Sequence Diagram.](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-15-03-location.png)

**Bring forward:** Use **[List participants and ordered messages (HP-15.01)](#hp-15-01)** and **[Specify conditional and repeated interactions (HP-15.02)](#hp-15-02)**. Compare the matching **[Activity Diagram (HP-11)](#hp-11)** and **[Class Diagram (HP-14)](#hp-14)**.

**HP-15.03 - Sequence Diagram - Request a booking (UC-04), successful confirmation**

```mermaid
sequenceDiagram
    actor Staff
    participant Desk as desk:BookingDesk
    participant Request as request:Booking
    Staff->>Desk: confirmBooking(bookingId)
    Desk->>Request: confirm()
    Request-->>Desk: Confirmed
    Desk-->>Staff: Confirmed
```

Staff have already found an available arrangement. Read the four messages from top to bottom: Staff ask BookingDesk to confirm the booking; Booking changes its status and returns Confirmed. Solid arrows are calls; dashed arrows are replies.

Guide example using R-SEQ and R-MSG. This is one successful path after the arrangement checks.

1. Place the participating role and object lifelines across the top. Draw each message from its sender to its receiver in the established order, with the information needed to understand the request. Show relevant replies and results.
2. For a synchronous call, the sender waits for the called work to finish before continuing. An asynchronous message lets the sender continue without waiting. Show whichever behaviour the design requires with the matching message notation.
3. Add the conditional or repeated interaction groups from the previous task. For a call invoking behaviour on a typed object, check that the receiving class supplies the operation. Replies and signals are different message kinds; do not invent methods merely to make every arrow look like a call.
4. When drafts of **[Activity Diagram (HP-11)](#hp-11)** and **[Class Diagram (HP-14)](#hp-14)** are available, compare **[Sequence Diagram (HP-15)](#hp-15)** with the activity diagram and the supporting classes for the same use case path. Check that the activity and sequence agree on the condition, responsible role or object, changed record and final result, and that the classes support the required information and operations. Record a missing input or correct all affected artifacts when they conflict; keep the editable drawing and its caption in the package.

**Change at the source:** Correct business behaviour in **[Use Case Narrative (HP-10)](#hp-10)**, operation ownership in **[Define classes and their responsibilities (HP-14.01)](#hp-14-01)**, or drawing-only errors in **[Activity Diagram (HP-11)](#hp-11)**; align affected views.

**Deliverable complete:** Each important message has a sender, receiver and understandable purpose; calls have responsible operations, and branch outcomes agree with the narrative and activity. Take the aligned models into the package review.

Source basis: C-SEQ, R-SEQ, R-MSG, R-LIFE, R-FRAG, P-SEQ, R-OPER.

---

## Stage 5: Review and hand over

Review what the design actually supports, identify the package clearly and prepare the decision and handover. Use the business case as the reason for the work and the models as evidence of what has been defined. Record remaining work instead of implying that a design package has already delivered operational benefits.

<a id="hp-17"></a>
## HP-17 Reflection on Project Impact

**Parent:** Create the project definition and design package  
**Stage:** 5 - Review and hand over  
**Importance:** 60/100 | **Effort:** 2-4 h  
**Start with:** Bring the outcomes and measures from Define outcomes and compare responses ([HP-04.03](#hp-04-03)), the value claims from Explain tangible and intangible value ([HP-06.04](#hp-06-04)), and the current narratives and models as evidence.

Return to the outcomes that justified the project. At this point, evaluate whether the design provides a credible way to pursue them and how the eventual result will be checked. A finished document is an output; the business benefit normally depends on the service being implemented and used.

<a id="hp-17-01"></a>
### HP-17.01 Connect intended outcomes to design decisions

**Parent:** Reflection on Project Impact | **Importance:** 65/100 | **Effort:** 1-2 h

**Bring forward:** Reuse outcomes from Define outcomes and compare responses ([HP-04.03](#hp-04-03)) and value claims from Explain tangible and intangible value ([HP-06.04](#hp-06-04)). Find the actual narrative or model element supporting each claim.

1. Open the intended outcomes in the business case and Business Value in the System Request. For each important benefit, find the capability and specific narrative step, rule or model element intended to support it.
2. Explain the link in the benefits review: what changes in the work, who benefits and why that change could produce the outcome. Cite the actual section or figure, rather than simply repeating that the system will improve the service.
3. Identify a promised benefit that the design does not yet support, or a design choice that undermines it. Correct the affected design or qualify the claim. If a sponsor-selected impact framework is used, connect it to this same concrete outcome.

**Change at the source:** Qualify unsupported claims in Explain tangible and intangible value ([HP-06.04](#hp-06-04)), or correct the identified design element. Change the intended outcome in Define outcomes and compare responses ([HP-04.03](#hp-04-03)).

**HP-17.01 Connect intended outcomes to design decisions - Benefit trace example**

| Connection | Example |
|---|---|
| Design decision | Confirmation updates the existing request record. |
| Behaviour | The system changes that request status to Confirmed. |
| Information | Booking.bookingId stays the same; Booking.status changes. |
| Intended benefit | Fewer mismatched booking records; benefit not yet demonstrated. |

*The same identifier connects the request, the status change and the confirmation response. The benefit remains a claim to evaluate.*

<a id="hp-17-02"></a>
### HP-17.02 State how the outcome will be evaluated

**Parent:** Reflection on Project Impact | **Importance:** 50/100 | **Effort:** 1-2 h

**Bring forward:** Reuse measures and baseline evidence from Define outcomes and compare responses ([HP-04.03](#hp-04-03)), plus supported benefits and limits from Connect intended outcomes to design decisions ([HP-17.01](#hp-17-01)).

1. Reuse or refine the measure and baseline from Define outcomes and compare responses ([HP-04.03](#hp-04-03)); define a measure here only where one is still missing. Name who will obtain the result and when comparison makes sense after implementation or a pilot. If the baseline is unknown, make collecting it an explicit next action.
2. Record limitations and tradeoffs that could prevent the benefit: inaccurate source information, an unavailable interface, work shifted to another role or an unresolved operating rule. Link each significant condition to the decision or owner handling it.
3. Write the review as a statement of supported expectations and remaining uncertainty. Report an achieved benefit only when actual evaluation evidence exists. Include the evaluation owner and planned review point in the handover.

**Deliverable complete:** The expected benefits are connected to actual design choices, with measures, owners and limits. Use this review to support the Introductory Memo and the next-stage recommendation.

Source basis: F07, R-OPER, F09.

<a id="hp-01"></a>
## HP-01 Cover Page

**Parent:** Create the project definition and design package  
**Stage:** 5 - Review and hand over  
**Importance:** 20/100 | **Effort:** 30-60 min  
**Start with:** Reuse the project name from the project setup and the business and owner identities from Identify and confirm the sponsor ([HP-06.01](#hp-06-01)) and Name the team and assign responsibilities ([HP-05.01](#hp-05-01)). Establish the issued revision here.

A reviewer needs to know which proposal and revision a comment or decision concerns. Identify the package so documents and editable diagrams can be kept together as the same issued version.

<a id="hp-01-01"></a>
### HP-01.01 Identify the package and its revision

**Parent:** Cover Page | **Importance:** 20/100 | **Effort:** 30-60 min

**Bring forward:** Reuse the project name and identities recorded in Identify and confirm the sponsor ([HP-06.01](#hp-06-01)) and Name the team and assign responsibilities ([HP-05.01](#hp-05-01)). Establish revision, date and issue purpose here.

1. Put the project name, client or business area, accountable project owner and document owner at the front of the package. Identify the purpose of the issue, such as working draft or sponsor review.
2. Give the package a revision and issue date. Use the same identification on its memo, figure sources and handover record. When an issued version changes, retain enough version history to distinguish the revised proposal from the one previously reviewed.

**Deliverable complete:** The recipient can identify the package and the exact version being reviewed.

Source basis: F09.

<a id="hp-02"></a>
## HP-02 Table of Contents

**Parent:** Create the project definition and design package  
**Stage:** 5 - Review and hand over  
**Importance:** 20/100 | **Effort:** 15-30 min  
**Start with:** Use the current deliverable headings and the use case names recorded in Link use cases to their narratives and diagrams ([HP-09.02](#hp-09-02)), plus the actual captions on the editable diagrams.

Make the package usable by someone who needs to locate one decision, use case or figure. Build navigation from the document's structure and use descriptive names that also appear in the issue tracker.

<a id="hp-02-01"></a>
### HP-02.01 Create the Table of Contents

**Parent:** Table of Contents | **Importance:** 20/100 | **Effort:** 15-30 min

**Bring forward:** Use existing artifact headings and figure captions, carrying forward the actual use case IDs and names in Link use cases to their narratives and diagrams ([HP-09.02](#hp-09-02)). Generate navigation from the document headings.

1. Use heading styles to mark the deliverables and the two named use cases. In Word, generate the automatic contents table from those headings; in another authoring tool, use its equivalent linked heading navigation.
2. Give every diagram a descriptive caption and refer to that figure where it supports a decision or explanation. Refresh contents and page references after final layout changes, and inspect the exported package rather than relying only on the editable file.

**Deliverable complete:** A reader can move from the contents or a figure reference to the intended part of the issued package.

Source basis: F09.

<a id="hp-03"></a>
## HP-03 Introductory Memo

**Parent:** Create the project definition and design package  
**Stage:** 5 - Review and hand over  
**Importance:** 50/100 | **Effort:** 1-2 h  
**Start with:** Bring the current System Request ([HP-06](#hp-06)), the recommendation from Recommend whether and how to proceed ([HP-07.06](#hp-07-06)), Reflection on Project Impact ([HP-17](#hp-17)), and the package revision from Identify the package and its revision ([HP-01.01](#hp-01-01)).

Tell the recipient why the package is being presented and what decision is needed. Write this after the substantive sections exist, so it describes the actual proposal and its unresolved conditions.

<a id="hp-03-01"></a>
### HP-03.01 Write the Introductory Memo

**Parent:** Introductory Memo | **Importance:** 50/100 | **Effort:** 1-2 h

**Bring forward:** Bring System Request ([HP-06](#hp-06)), Recommend whether and how to proceed ([HP-07.06](#hp-07-06)), Reflection on Project Impact ([HP-17](#hp-17)), and the revision from Identify the package and its revision ([HP-01.01](#hp-01-01)).

1. Address the person or group responsible for the next decision and identify the package revision. Use the System Request to state the problem, proposed scope and expected value in a short opening.
2. Use the feasibility recommendation and benefit review to explain the proposed next action and the evidence supporting it. State a material condition or unresolved decision that could change that recommendation, with its owner or required investigation.
3. Ask for a definite decision or direction, such as authority to investigate an interface, acceptance of the proposed boundary or a decision to proceed to the next agreed phase. Add the actual author and date. Update the memo if the final package review changes the recommendation.

**Deliverable complete:** The recipient can tell what is proposed, why it is worth considering and what decision is being requested.

Source basis: F03, F02, F09.

<a id="hp-18"></a>
## HP-18 Final Report and Handover

**Parent:** Create the project definition and design package  
**Stage:** 5 - Review and hand over  
**Importance:** 90/100 | **Effort:** 3.5-7 h  
**Start with:** Bring the working package, its unresolved questions and earlier review feedback. Use the shared use case names, record identities, conditions and operation names already recorded in the narratives, activities, Class Diagram ([HP-14](#hp-14)) and sequences.

Review the connected design, close or assign its open questions, and give the receiving person the information needed for the next stage. Completion means the defined package has been handed over with its limitations understood; it does not imply that an application has been built or deployed.

<a id="hp-18-01"></a>
### HP-18.01 Resolve feedback and model contradictions

**Parent:** Final Report and Handover | **Importance:** 90/100 | **Effort:** 2-4 h

**Bring forward:** Bring System Request ([HP-06](#hp-06)), the narratives and Activity Diagrams, Class Diagram ([HP-14](#hp-14)), the Sequence Diagrams and earlier feedback. Follow the same use case occurrence, retaining its identity, conditions and expected result.

1. Walk one ordinary case and one meaningful alternative or failure across the request, narrative, activity, class and sequence models. At each handoff, compare the role, condition, record identity, requested operation and resulting state. Use a person familiar with the service to challenge the business behaviour.
2. Record each contradiction and the artifacts it affects. Correct both sides, such as a sequence call with no responsible operation or a narrative failure that the activity shows as success. Give an unresolved decision a named owner and identify the work it prevents.
3. Address earlier review feedback and identify in-scope use cases that still lack detailed models. The use cases already modelled do not establish the design of every capability. Keep the remaining goals in the Use Case Diagram inventory and state what analysis or decision is needed before their work proceeds.

<a id="hp-18-02"></a>
### HP-18.02 Assemble and check the issued package

**Parent:** Final Report and Handover | **Importance:** 50/100 | **Effort:** 1-2 h

**Bring forward:** Bring corrections and unresolved-question owners from Resolve feedback and model contradictions ([HP-18.01](#hp-18-01)), plus Cover Page ([HP-01](#hp-01)), Table of Contents ([HP-02](#hp-02)) and Introductory Memo ([HP-03](#hp-03)).

1. Bring together the Business Case Selection and Justification, team agreement, System Request, feasibility recommendation, dated work plan, Use Case Diagram, the narratives and Activity Diagrams, Class Diagram, the Sequence Diagrams and benefit review. Add Cover Page, navigation and the Introductory Memo.
2. Apply the corrections from the review and make the unresolved decisions easy to find. Update figure references, contents and the memo to describe the issued revision. Keep the editable diagram sources with the related documents.
3. Export the form the recipient will use and open that copy. Check the parts that can obstruct use: missing or clipped figures, labels too small to read, broken navigation or obsolete references. Confirm that its version matches the editable sources.

<a id="hp-18-03"></a>
### HP-18.03 Hand over and record the next responsibility

**Parent:** Final Report and Handover | **Importance:** 65/100 | **Effort:** 30-60 min

**Bring forward:** Bring checked files from Assemble and check the issued package ([HP-18.02](#hp-18-02)), unresolved-question owners from Resolve feedback and model contradictions ([HP-18.01](#hp-18-01)), and evaluation responsibility from State how the outcome will be evaluated ([HP-17.02](#hp-17-02)).

1. Agree with the receiving person what files, explanations and decision records they need. Identify who will maintain the package, who owns each unresolved question and who will evaluate the intended benefits. Arrange any access needed to read the documents and editable sources.
2. Walk the recipient through the proposed scope, key use cases, significant constraints and open decisions. Ask them to locate and open the material they will actually use. Resolve missing information or record an agreed follow-up with a responsible person.
3. Record the delivered revision, recipient and date, then record the decision status separately, such as received for review, accepted, accepted with conditions or returned for changes. Update the project plan with remaining work and the owner of the next phase. Close the handover task when its agreed conditions are met, leaving any pending acceptance or approval assigned.

**Deliverable complete:** The receiving person has a usable, identified package and understands the decision, limitations and next responsibilities. The project can continue from that recorded state.

Source basis: F09, C-UC, C-ACT, C-SEQ, F07.

[![Business Case Selection and Justification](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-04-footer-link.png)](#hp-04)[![Group Charter](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-05-footer-link.png)](#hp-05)[![System Request](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-06-footer-link.png)](#hp-06)[![Feasibility Analysis](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-07-footer-link.png)](#hp-07)[![Project Plan](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-08-footer-link.png)](#hp-08)[![Use Case Diagram](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-09-footer-link.png)](#hp-09)[![Use Case Narrative](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-10-footer-link.png)](#hp-10)[![Activity Diagram](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-11-footer-link.png)](#hp-11)[![Class Diagram](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-14-footer-link.png)](#hp-14)[![Sequence Diagram](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-15-footer-link.png)](#hp-15)[![Reflection on Project Impact](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-17-footer-link.png)](#hp-17)[![Cover Page](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-01-footer-link.png)](#hp-01)[![Table of Contents](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-02-footer-link.png)](#hp-02)[![Introductory Memo](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-03-footer-link.png)](#hp-03)[![Final Report and Handover](sandbox:/C:/Users/4myp4/Documents/Codex/2026-12-06/new-chat/output/project_field_guide/assets/tracker/HP-18-footer-link.png)](#hp-18)

---

## Source basis

Actual course slides, the supplied narrative template and the modelling assignment were read where available. The original Systems Development 1 source pack and its assigned textbook edition were not recovered. The verified Wiley eighth-edition excerpt and named professional references supplement those gaps. Definitions and notation were checked against these sources; the operating steps are applied instructions written for this reusable guide.

The operating instructions are included here. The sources below let you check or extend the guidance.

Artifact names follow the MGMT2107 Major Project brief. It calls the written artifact Use Case Narrative in the milestone instructions and Use Case Description in the final checklist; these are the same supplied template. Reflection on Project Impact broadens Reflection on SDG Impact for a business project. Final Report and Handover includes the ongoing responsibility transfer used in this guide. The course brief requests two narratives, two activities and two sequences; this reusable guide gives each procedure once so you can repeat it for each required use case.

- **C-PROJECT:** [MGMT2107 Major Project - OFFICIAL Final Project Instructions.docx](https://docs.google.com/document/d/11RNsCv8RoUy6ohoxMKtvLL4gszwyn3_B/edit). Key Deliverable Requirements, Deliverables 2-5; Final Report / Solution Presentation. Source for artifact names and the relationships among the paired narratives, activities and sequences.
- **F03:** [What is a business case?](https://www.apm.org.uk/resources/what-is-project-management/what-is-a-business-case/). 
- **C-SD1:** [MGMT 1223 full-course study guide (derived notes)](https://drive.google.com/file/d/1yGRLYxV2Ry5fK8F1TtpgTpU9TszEhPHp/view). Used to check continuity with the five request headings and evidence-first reasoning. Original SD1 source pack and assigned textbook edition were not available.
- **F10:** [What is scope management?](https://www.apm.org.uk/resources/what-is-project-management/what-is-scope-management/). 
- **F07:** [What is benefits management and project success?](https://www.apm.org.uk/resources/what-is-project-management/what-is-benefits-management-and-project-success/). 
- **F08:** [Requirements for effective project communications: differences and similarities in virtual and traditional project environments](https://www.pmi.org/learning/library/requirements-effective-project-communications-8261). 
- **F02:** [Duties of the effective project sponsor](https://www.pmi.org/learning/library/duties-effective-project-sponsor-responsibilities-4469). 
- **F05:** [What is project planning?](https://www.apm.org.uk/resources/what-is-project-management/what-is-planning/). 
- **F11:** [APM glossary of project management terms](https://www.apm.org.uk/resources/glossary/). Charter, extracted line 178; Duration, extracted line 357; Effort and Effort-driven activity, extracted lines 373-374; Estimate and Estimating, extracted lines 396-402; Analogous and Analytical estimating, extracted lines 77-78; Bottom-up estimating, line 121
- **F01:** [Systems Analysis and Design, eighth edition: Chapter 1 publisher excerpt](https://catalogimages.wiley.com/images/db/pdf/9781119803782.excerpt.pdf). Chapter 1, printed pp.14-20 and 27-28; request fields in Figure 1-4, p.16.
- **C-UC:** [MGMT2107-Week5-UseCaseDiagrams.pptx](sandbox:/C:/Users/4myp4/Downloads/MGMT2107-Week5-UseCaseDiagrams.pptx). 2-4, 7, 9, 11, 13, 15, 16-18
- **C-ACT:** [MGMT2107-F25-Week6-Slides.pdf](sandbox:/C:/Users/4myp4/Downloads/MGMT2107-F25-Week6-Slides.pdf). 2-6, 9-13, 16-18
- **F06:** [Use of product breakdown structures and work breakdown structures](https://www.apm.org.uk/resources/find-a-resource/use-of-product-breakdown-structures-and-work-breakdown-structures/). 
- **C-NAR:** [Use Case Description Template - Blank Copy](https://docs.google.com/document/d/1FtwwOCPzVecM_HzSG59vXMmHNzZLEJr_B0CeeACXJhA/edit). Use Case Name, sections 1-11
- **R-CLASS:** [Sparx Enterprise Architect User Guide - Class](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_languages/class.html). Description, OMG UML Specification
- **R-OPER:** [Sparx Enterprise Architect User Guide - Operations](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_fundamentals/operations.html). Operations introduction, Appearance on diagram
- **R-ATTR:** [Sparx Enterprise Architect User Guide - Attributes](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_fundamentals/attributes.html). Attributes introduction
- **C-SEQ:** [MGMT2107_A3_BehaviorModeling.docx](sandbox:/C:/Users/4myp4/Downloads/MGMT2107_A3_BehaviorModeling.docx). Create a Sequence Diagram, CASE DESCRIPTION: Bill's Travel Service
- **R-ASSOC:** [Sparx Enterprise Architect User Guide - Association](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_languages/associate.html). Description, OMG UML Specification
- **R-UML:** [OMG Unified Modeling Language 2.5.1](https://www.omg.org/spec/UML/2.5.1/PDF). 7.5.1-7.5.3, printed pp.32 onward, 9.6.1-9.6.3, printed pp.116-117
- **P-CLASS:** [PlantUML - Class Diagram syntax and features](https://plantuml.com/class-diagram). Relations between classes, Label on relations, Adding methods
- **R-SEQ:** [Sparx Enterprise Architect User Guide - Sequence Diagram](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_languages/sequencediagram.html). Sequence Diagram introduction, Construction
- **R-MSG:** [Sparx Enterprise Architect User Guide - Messages (Sequence Diagram)](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_languages/sequencemessage.html). Create a Message on a Sequence diagram
- **R-LIFE:** [Sparx Enterprise Architect User Guide - Lifeline](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_languages/lifeline.html). Description, OMG UML Specification
- **R-FRAG:** [Sparx Enterprise Architect User Guide - Combined Fragment](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_languages/fragment.html). Combined Fragment introduction
- **P-SEQ:** [PlantUML - Sequence Diagram syntax and features](https://plantuml.com/sequence-diagram). Basic Examples, Declaring participant, Grouping message
- **F09:** [12 factors for the successful handover of projects](https://www.apm.org.uk/resources/find-a-resource/project-handover/12-factors-for-the-successful-handover-of-projects/). 
- **R-INT:** [Sparx Systems: Interaction Operators](https://sparxsystems.com/enterprise_architect_user_guide/17.2/modeling_languages/interactionoperators.html). Weak Sequencing, lines 161-170; Alternatives/Option, lines 149-154; Loop, lines 188-193. Quotes UML 2.5.1 pp. 583-585.

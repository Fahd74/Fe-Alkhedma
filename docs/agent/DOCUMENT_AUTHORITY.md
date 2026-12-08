# Home Services Marketplace — Document Authority & Conflict Resolution

**Status:** Approved / Active  
**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Document type:** Derived governance guide  
**Applies to:** All team members and AI Agents working on the Home Services Marketplace repository.

> This file explains how to interpret and reconcile project sources. It does not create or change product requirements, MVP scope, architecture, WBS assignments, or implementation status. When in doubt, preserve the authoritative source and stop the affected work rather than inventing a decision.

## 1. Purpose

The project has several documents because they answer different questions:

- What must the product do? — Requirements.
- What is included in the MVP, and what is deferred or excluded? — Scope.
- How should the approved product be structured technically? — Architecture.
- Which WBS task is assigned, to whom, with what dependencies and acceptance? — `TASK_REGISTER.md`.
- What shared team rules and delivery milestones apply? — `GOVERNANCE.md`.
- How should the team start and execute the work? — Implementation Handoff.
- What does the handoff pack contain, and what was still open when it was prepared? — README.
- How should an AI Agent navigate and use these sources? — Agent Context Framework.

An Agent must identify which question it is answering before selecting a source. Do not treat all documents as interchangeable, and do not resolve every conflict by simply selecting the document with the latest date.

## 2. Canonical source register

The following files are the canonical project references. Use the exact current versions shown here unless a later explicitly approved version or change is available.

| Source | Version / date | Authority | What it controls |
|---|---|---|---|
| `Home_Services_Marketplace_SRS_English_v2.1.docx` | v2.1 — 01 Dec 2026 | Requirements authority | Functional behavior, actors, user journeys, business rules, non-functional requirements, and requirement-level acceptance. |
| `Home_Services_Marketplace_MVP_Scope_Baseline_English_v1.1.docx` | v1.1 — 01 Dec 2026 | Scope authority | MVP Included / Deferred / Excluded boundaries, Production-only treatment, and the approved scope baseline. Read with SRS v2.1. |
| `Home_Services_Marketplace_System_Architecture_Design_v1.0.1_EN.docx` | v1.0.1 — 07 Dec 2026 | Current technical architecture authority | System boundaries, containers, module/domain ownership, conceptual domain model, persistence, API, security, Offline, integration, testing design, and technical gates. |
| [`docs/agent/TASK_REGISTER.md`](TASK_REGISTER.md) | v1.0 — transcribed from the v1.2 reconciled snapshot (07 Dec 2026) | Agent execution-register authority | The 51 WBS IDs, exactly one human Owner per task, dependencies, deliverables, task-level acceptance criteria, Definition of Done, start gates, status snapshot and planning target dates. |
| [`docs/agent/GOVERNANCE.md`](GOVERNANCE.md) | v1.0 — 08 Dec 2026 | Shared governance authority | Ownership/accountability rules, sprint/capacity assumptions, start and integration rules, shared delivery milestones and human-facing dashboard boundaries. |
| [`docs/agent/CODEX_PLAYBOOK.md`](CODEX_PLAYBOOK.md) | v1.0 — 08 Dec 2026 | Codex execution guidance | Codex capability matrix, prerequisites, reusable prompts, safety constraints and human verification boundaries. |
| [`docs/agent/modules/cross-cutting/offline-and-sync.md`](modules/cross-cutting/offline-and-sync.md) | Active context | Offline design reference | Detailed local persistence, cache, TTL, draft, session-isolation and conflict rules; no workbook sheet is required by the Agent. |
| `Home_Services_Marketplace_Final_Task_Board_v1.2_Reconciled.xlsx` | v1.2 — updated 07 Dec 2026 | Dated source snapshot / optional human planning view | Historical source used to create the Agent-facing Markdown register. It is not an Agent workflow dependency; do not read spreadsheet tabs to select or execute tasks. |
| `Home_Services_Marketplace_Implementation_Handoff_v1.0.1.docx` | v1.0.1 — 07 Dec 2026 | Team kickoff / execution guide | Practical execution sequence, mandatory gates, ownership and review rules, and evidence expectations. |
| `README_Home_Services_Marketplace_Handoff_Pack_v1.2.txt` | v1.2 — prepared 07 Dec 2026 | Pack index and status-caveat authority | Pack contents, document-authority summary, open/unverified snapshot, and explicit warning that target dates are not completion evidence. It is included inside `Home_Services_Marketplace_Implementation_Handoff_Pack_v1.2.zip`. |

Supporting planning source:

| Source | Status | Rule |
|---|---|---|
| `Home_Services_Marketplace_Detailed_Design_and_Implementation_Roadmap_v1.0_AR.docx` | Supporting planning history | May help explain earlier planning, but it does not override the current SRS v2.1, Scope Baseline v1.1, Architecture v1.0.1, or `TASK_REGISTER.md`. |

### 2.1 Relationship between the core sources

There is no single universal winner for every type of statement. Apply the authority by subject:

1. **Requirements questions:** SRS v2.1.
2. **MVP boundary / deferred / excluded / Production-only questions:** Scope Baseline v1.1, read together with SRS v2.1.
3. **Technical design questions:** Architecture v1.0.1, but only for decisions it actually approves. Items marked open, pending, candidate, or requiring verification remain unresolved.
4. **Agent task identity, human ownership, dependencies, deliverables, task acceptance, and start gates:** `TASK_REGISTER.md`.
5. **Shared team ownership rules, scheduling assumptions and milestones:** `GOVERNANCE.md`.
6. **Codex assistance boundaries and reusable test/review prompts:** `CODEX_PLAYBOOK.md`.
7. **Offline implementation design:** `modules/cross-cutting/offline-and-sync.md` and Architecture v1.0.1.
8. **Practical startup and execution guidance:** Implementation Handoff v1.0.1 and `EXECUTION_WORKFLOW.md`, with row-level task assignments and dependencies read from `TASK_REGISTER.md`.
6. **Pack contents, historical status caveats, and source map:** README v1.2.
7. **Historical rationale only:** Roadmap v1.0.

The README v1.2 describes the original source-pack relationship. For the Agent workflow, task assignments and acceptance fields are transcribed into `TASK_REGISTER.md`; the Excel workbook remains a dated planning snapshot, not a runtime dependency. SRS v2.1, Scope Baseline v1.1 and Architecture v1.0.1 retain their respective product, scope and technical authority.

## 3. How to select the right source

| Question being answered | First source to consult | Additional source |
|---|---|---|
| What does a Customer or Provider need to be able to do? | SRS v2.1 | Scope Baseline v1.1 |
| Is a feature included in MVP, deferred, or excluded? | Scope Baseline v1.1 | SRS v2.1 |
| What exact Booking behavior or status transition is required? | SRS v2.1 | Architecture v1.0.1 for ownership/technical enforcement |
| What domain owns a business rule or write? | Architecture v1.0.1 | SRS v2.1 for the user-visible rule |
| Which API, data, security, or Offline design is approved? | Architecture v1.0.1 | Handoff v1.0.1 for gates and evidence |
| What task should be performed, by whom, and after which dependency? | `TASK_REGISTER.md` | `GOVERNANCE.md` / Handoff v1.0.1 |
| What proof is required before a task/gate can pass? | `TASK_REGISTER.md`, `QUALITY_GATES.md` and Architecture v1.0.1 | Handoff v1.0.1 |
| What did the original handoff pack contain or claim was still unverified? | README v1.2 | Handoff v1.0.1 |
| Why was an earlier design discussed? | Roadmap v1.0 | Do not treat it as a current decision source |

## 4. Rules for resolving conflicts

An Agent must follow this sequence:

### Step 1 — Classify the statement

Identify whether the disputed statement concerns:

- Functional behavior or a business rule.
- MVP inclusion, deferral, exclusion, or Production-only scope.
- Technical architecture or implementation detail.
- WBS task, Owner, dependency, deliverable, acceptance criterion, or gate.
- Execution guidance or historical planning.
- Current implementation/test/deployment status.

Do not compare two statements until their subject and intended meaning are clear.

### Step 2 — Check the relevant authority

Use the source register and subject-specific mapping in Sections 2 and 3. Verify the exact section, table, row, and version; do not rely on a filename alone or on memory of an earlier discussion.

### Step 3 — Check whether the apparent conflict is actually complementary

Many apparent conflicts disappear when each source is read within its purpose. For example:

- The SRS defines that a requested appointment must be within working periods; the Architecture explains how Booking validates a proposal against Provider Management's schedule.
- The Scope Baseline identifies a feature as deferred; the SRS may preserve a Production target separately from MVP acceptance.
- `TASK_REGISTER.md` identifies a required task and its Owner; the Architecture defines the design that the task must implement.

These are not conflicts if both statements can be satisfied together.

### Step 4 — Apply an explicit approved decision only when evidence exists

A later Project Owner decision may supersede an earlier document statement only when the approval is explicit and traceable.

Acceptable evidence includes:

- A clear Project Owner approval recorded in an authoritative source update, decision record, or change log.
- A later approved document version that identifies the changed decision and its scope.
- A written approval that clearly identifies the affected requirement/decision and explicitly authorizes the change, followed by the required source-document update before dependent implementation proceeds.

Not sufficient by itself:

- An Agent's recommendation or generated design.
- A suggestion discussed but not explicitly approved.
- A target date passing.
- A code change, passing test, commit, mock, or deployment.
- An old chat summary that cannot be tied to an explicit approved decision.
- A statement in a derived Agent Context file that has no supporting authoritative source.

### Step 5 — Stop when the conflict remains unresolved

If two current authoritative sources make incompatible statements and the conflict cannot be resolved by their defined responsibilities or a traceable approved decision:

1. Stop only the affected implementation or acceptance decision.
2. Do not choose whichever statement is newer without checking authority.
3. Do not silently weaken a requirement, expand scope, change a contract, or invent a workaround.
4. Report both exact source locations and the conflicting wording.
5. Explain the affected code, data, API, security, test, or dependency decision.
6. Ask the Project Owner / Technical Lead for a decision.
7. After approval, update the appropriate canonical source and any derived context before dependent work resumes.

Unrelated work that does not depend on the unresolved issue may continue.

## 5. Important conflict examples and current interpretations

These examples illustrate how to apply the sources; they are not permission to bypass the canonical documents.

| Topic | Current authority / interpretation | Agent must not do |
|---|---|---|
| Booking response deadline | SRS v2.1: no response deadline, clarification deadline, negotiation time limit, or automatic Expired outcome. Architecture v1.0.1 and Handoff v1.0.1 reinforce the current rule. | Do not reintroduce the older four-hour rule, Expired status, timeout rejection, or deadline reminders. |
| Booking acceptance | SRS v2.1: Accepted requires agreement on both final price and appointment. | Do not mark Accepted after price agreement alone. |
| Booking status model | SRS v2.1 defines Pending, Clarification, Accepted, On The Way, In Progress, Completed, Rejected, and Cancelled. | Do not add Expired or treat Repriced/Rescheduled as main statuses. |
| Images in booking flows | SRS v2.1 and Scope Baseline v1.1 define MVP-specific limits: one initial booking image, up to three Provider clarification images, and one Customer clarification-response image. | Do not apply Production limits to MVP or assume all clarification participants have the same limit. |
| Payment | SRS v2.1: no in-app payment or financial tracking; agreed price is retained only as part of the booking agreement. Scope Baseline excludes payment/billing. | Do not add payment screens, Paid/Unpaid state, payment ledger, wallet, or financial integration. |
| Firebase plan | Scope Baseline and SRS fixed constraint: no Blaze or Firebase billing-account dependency for MVP. Architecture/Handoff say Spark only. | Do not enable Blaze or design a required paid Firebase dependency. |
| Direct Firestore access | Architecture v1.0.1: Flutter may use Firebase Auth and only the explicitly approved Firestore read/listener paths after the Security Rules gate. Business-changing commands go through Flask. | Do not add direct client business writes or protected read integration before required Rules/Emulator evidence. |
| Booking domain ownership | Architecture v1.0.1: Booking is the Aggregate Root and sole owner of Booking lifecycle/state transitions. Negotiation and Clarification are capabilities inside Booking. | Do not create an independent Negotiation or Clarification owner that changes Booking lifecycle state. |
| Push notifications | Architecture v1.0.1: commit business change first, then direct best-effort FCM attempt and technical outcome logging. No Queue/Outbox/Worker or scheduled retry. | Do not send before commit or introduce a queue, outbox, worker, or scheduled retry. |
| Storage provider | Architecture v1.0.1 selects Supabase Storage Free as the MVP direction, subject to free-tier, privacy, policy, and operational proof. | Do not report the integration as verified until the PoC and required evidence exist; do not substitute another provider silently. |
| Offline behavior | SRS v2.1 and Architecture v1.0.1: read-only cache plus unsent drafts; user explicitly opens and submits drafts; no automatic business mutation replay. | Do not build an offline write queue, auto-submit drafts, or Last Write Wins. |
| Logout cache/draft behavior | README v1.2 and Handoff v1.0.1 identify retain-vs-clear as an open Project Owner decision. Account/session isolation and `owner_uid` segregation remain mandatory. | Do not independently choose destructive cleanup or indefinite retention; never expose one account's local data to another. |
| Repository setup statement | README/Handoff describe the repository as not connected when the pack was prepared on 07 Dec 2026. This is a historical pack-preparation statement. Current GitHub/repository state must be inspected separately. | Do not repeat historical setup notes as proof that the repository is currently missing or empty. |
| Task statuses and target dates | `TASK_REGISTER.md` contains the 07 Dec 2026 planning/status snapshot and target dates. Current status requires actual repository/task evidence and Owner confirmation. | Do not mark a task Done because its due date passed, code was generated, or a planned milestone date arrived. |

## 6. Agent Task Register authority and execution status

`TASK_REGISTER.md` is the authoritative Agent-facing execution register. It contains the 51 WBS records transcribed from the reconciled v1.2 planning snapshot dated 07 Dec 2026:

- Existing WBS identifiers.
- Exactly one named human Owner per WBS task.
- Dependencies and start gates.
- Deliverables, acceptance criteria, and Definition of Done.
- Codex-support guidance, planning status and target dates, and complexity.

`GOVERNANCE.md` separately controls shared ownership/accountability rules, sprint and capacity assumptions, dependency-first start policy, shared gates and milestone targets. `QUALITY_GATES.md` defines required evidence and pass/exit criteria. The Offline & Sync module context and Codex Playbook provide reusable technical and tool-use guidance.

Rules:

1. Preserve WBS IDs and Owner assignments unless an approved Project Owner change authorizes a `TASK_REGISTER.md` update.
2. Do not create a new WBS ID, reassign an Owner, change dependencies, or redefine acceptance criteria inside other Agent Context files.
3. `TASK_REGISTER.md` determines planned work and acceptance expectations; it does not prove that implementation or verification has happened.
4. Treat snapshot status and dates as planning information, not completion evidence.
5. A task is not accepted merely because a code file exists, an Agent says it is complete, or a single command passes. Use the exact acceptance criteria and required evidence, then obtain human acceptance from the task Owner and required reviewer.
6. Approved changes to task records must be reflected in `TASK_REGISTER.md` and linked to their approval/change record. The Agent must not consult the workbook to resolve or supplement a task record.

The spreadsheet v1.2 data used to prepare this register is a dated 07 Dec 2026 source snapshot and may remain a human-facing planning view. It is not an Agent workflow dependency or an alternative task authority.

## 7. Architecture authority and maturity labels

Architecture v1.0.1 is the current reconciled technical reference, but it is explicitly a **Working Draft — Living Document** and does not claim to be a final implementation specification.

Agents must distinguish:

- **Approved:** a decision is explicitly recorded as approved and may guide implementation.
- **Selected direction / Candidate:** a direction has been chosen for evaluation or implementation planning, but specific validation or suitability is still required.
- **Open / Pending:** a decision has not been made; do not implement a permanent assumption that depends on it.
- **Not Verified / Not Tested:** evidence is missing; do not claim success.
- **Implementation detail remaining:** the architecture sets the boundary or direction but lower-level details still need to be specified and validated.

Examples:

- Supabase Storage Free is selected for MVP, but free-tier/privacy/policy proof and detailed bucket/signed-URL behavior are not all verified.
- SQLCipher with Android Keystore-protected key is the selected Offline encryption design, but implementation compatibility and device evidence remain required.
- Conceptual Domain ownership is approved; this does not automatically finalize every Firestore collection field, index, API DTO, or executable Security Rule.
- API and database details must follow their documented design sections and gates; do not invent missing contracts.

An architecture statement must not be used to change user-visible requirements or expand MVP scope. If the architecture appears to conflict with the SRS or Scope Baseline, first determine whether it is explaining implementation or improperly changing behavior. Escalate any unresolved substantive conflict.

## 8. Implementation, tests, and repository evidence

Implementation artifacts and test results answer **what currently exists and what was verified**. They do not independently redefine what the product should do.

- Source code shows current implementation, not approved requirements.
- Tests show only the scenarios and assertions actually executed; a passing test cannot validate an incorrect interpretation of the SRS.
- Mocks and fakes do not prove physical delivery from FCM, email deliverability, Supabase permissions, hosting reliability, or Android device behavior.
- Build/format/analyze success does not prove the complete WBS task is accepted.
- A Git commit proves that content was committed, not that the feature is correct, integrated, secure, deployed, or accepted.
- A deployment URL does not by itself prove release readiness or required quality gates.
- Current repository structure and Git state must be inspected directly. Historical documents describing a prior repository state are not live repository evidence.

When reporting status, use the vocabulary and evidence expectations in `AGENTS.md`, `QUALITY_GATES.md`, `TASK_REGISTER.md`, `GOVERNANCE.md`, and the relevant Architecture/Handoff gates.

## 9. Agent Context files: derived, not authoritative

Files under `docs/agent/` are operational guidance derived from canonical project sources.

They may:

- Summarize and link to current authoritative statements.
- Explain which source to open for a particular question.
- Provide task/module-specific navigation and checklists.
- Record the source versions used and link to approved decisions.

They must not:

- Introduce a new product rule, API contract, data schema, architecture decision, or scope change without source approval.
- Overwrite or reinterpret the SRS, Scope Baseline, Architecture, or `TASK_REGISTER.md` without an approved task-record change.
- Copy large sections of authoritative documents unnecessarily and create multiple sources of truth.
- Present an unverified item as approved or a proposed implementation as a committed decision.

When a derived file conflicts with a canonical source, the canonical source wins. Correct the derived file; do not modify the canonical source just to match the summary.

## 10. Change control and source maintenance

When an approved project decision changes:

1. Identify the decision and affected canonical document(s).
2. Confirm explicit Project Owner approval and required Technical Lead/security review.
3. Update the correct canonical source and its revision/change record using the project's document-control process.
4. Update the README / handoff index if the pack's versions or status summary change.
5. Update affected Agent Context files and module/task guides.
6. Update tests/contracts/plans only after the decision is recorded and dependencies are understood.
7. Report the changed source version and affected downstream artifacts.

Do not silently make changes to canonical source documents while performing ordinary Agent Context maintenance. A request to maintain Agent Context files is not authorization to rewrite the SRS, Scope Baseline, Architecture or handoff package, or to change WBS fields in `TASK_REGISTER.md` without an approved task-record change.

## 11. Conflict escalation report template

When a conflict blocks safe work, report it using this structure:

```text
Conflict ID: [short identifier]
Affected WBS / module: [exact ID or module, if applicable]

Source A:
- Document / version:
- Section / table / row:
- Exact statement:

Source B:
- Document / version:
- Section / table / row:
- Exact statement:

Conflict classification:
- Requirements / Scope / Architecture / Task ownership / Gate / Status

Why the statements cannot both be satisfied:
[Concise explanation]

Implementation or acceptance impact:
[Files, API, data, security, UX, tests, dependencies]

Safe work that can continue:
[Unaffected tasks, if any]

Decision required from:
[Project Owner / Technical Lead / named task Owner]

Do not proceed with:
[Specific blocked change]
```

Do not hide a real blocker behind vague wording such as "requirements unclear." Identify the exact decision and its impact.

## 12. Source basis and maintenance

This guide was prepared from the current handoff set:

- SRS v2.1 — 01 Dec 2026.
- MVP Scope Baseline v1.1 — 01 Dec 2026.
- System & Architecture Design v1.0.1 EN — 07 Dec 2026.
- `TASK_REGISTER.md` v1.0 — Agent-facing transcription of the 51-task v1.2 planning snapshot.
- Implementation Handoff v1.0.1 — 07 Dec 2026.
- README Handoff Pack v1.2 — prepared 07 Dec 2026; extracted from the handoff ZIP.
- Detailed Design & Implementation Roadmap v1.0 — supporting planning history only.

Review this guide whenever a canonical source version or approved decision changes. The newest version number alone is not enough: confirm its approval status, subject, and traceability before changing the authority map.

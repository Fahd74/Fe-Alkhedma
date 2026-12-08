# Home Services Marketplace — Agent Instructions

**Status:** Approved / Active  
**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Applies to:** AI agents used for project analysis, planning, implementation, testing, review, and documentation.

This file is the repository-wide instruction entry point. The project-specific context and authoritative source references are indexed in docs/agent/START_HERE.md.

## 1. Mandatory context loading

Before making project implementation or repository changes:

1. Read this file completely.
2. Read docs/agent/START_HERE.md completely.
3. Identify the exact WBS ID and its single human Owner in `docs/agent/TASK_REGISTER.md`.
4. Read the task's dependencies, deliverables, acceptance criteria, and applicable gates.
5. Read the relevant sections of the authoritative project references identified in START_HERE.md.
6. Inspect the current repository, existing code, tests, configuration, and Git state before proposing or making changes.

Load only the shared and module-specific context needed for the assigned work. Build a concise task execution brief on demand from the exact `docs/agent/TASK_REGISTER.md` record, applicable `GOVERNANCE.md` rules, `QUALITY_GATES.md`, `CODEX_PLAYBOOK.md` when Codex is used, relevant module contexts (including Offline & Sync when applicable), and authoritative project sources. Do not read spreadsheet tabs as Agent workflow inputs and do not create a separate task-context file for each WBS item. Do not assume that a referenced document is available merely because its filename is listed. If an authoritative source or required task detail is unavailable, report the exact missing item and do not invent its content.

For an informational question that does not change project files or implementation, answer from the relevant available sources without inventing a WBS assignment. For implementation or repository changes, a valid WBS ID and identifiable human Owner are mandatory. If either is missing, stop before making changes and request direction.

If an Agent does not automatically discover AGENTS.md, the human operator must explicitly provide this file, `docs/agent/START_HERE.md`, `docs/agent/TASK_REGISTER.md`, and only the applicable shared/module references. The task execution brief is assembled from Markdown sources at runtime.

## 2. Source-of-truth and conflict handling

Follow the document authority and conflict-resolution rules in docs/agent/START_HERE.md.

- Do not treat old document versions, old chat messages, generated code, comments, or personal assumptions as approved project decisions.
- Do not let an agent-context Markdown file override an authoritative project source.
- Do not turn an Open, Pending, Candidate, or Not Verified item into an approved decision.
- When authoritative sources conflict and the documented hierarchy does not resolve the conflict, stop the affected work. Report the exact sections/statements, explain the implementation impact, and request a Project Owner / Technical Lead decision.
- Never silently update requirements, architecture, data contracts, APIs, security boundaries, WBS ownership, dependencies, or scope.

## 3. Scope and change control

- Implement only the assigned WBS task and its approved scope.
- Do not add deferred, excluded, Production-only, or convenience features to the MVP.
- Do not expand into another module or change a cross-module contract without documenting the impact and obtaining the required human decision/review.
- Prefer the smallest coherent change that satisfies the acceptance criteria. Avoid unrelated refactoring.
- Do not perform destructive actions, data migrations, secret/configuration changes, production operations, live deployments, or security-policy changes without explicit human authorization and the applicable gate.
- If an implementation detail is genuinely unspecified, inspect existing approved patterns first. Do not turn a guess into a permanent contract.

## 4. Binding project guardrails

These are high-impact reminders, not a replacement for the SRS, Scope Baseline, or Architecture document. Consult the relevant authoritative sections before implementation.

### Architecture and technology

- Android application: Flutter with Bloc/Cubit.
- Backend: Flask Modular Monolith.
- Firebase Authentication and Cloud Firestore are part of the approved stack; FCM provides push notifications.
- Supabase Storage is the selected MVP storage direction, but free-tier suitability, privacy, policies, and operational behavior require evidence before being claimed verified.
- Firebase Spark only. Never enable Firebase Blaze or introduce a Firebase Billing dependency for the MVP.
- Business-changing operations go through Flask. Flutter direct Firestore access is limited to the explicitly approved read/listener allowlist and only after the required Security Rules tests/gate pass.

### Domain ownership and identity

- Booking is the sole owner of Booking lifecycle rules and state transitions. Negotiation and Clarification are capabilities within Booking, not independent owners of Booking rules.
- Chat and Reviews do not modify Booking state directly; they use Booking-owned eligibility contracts.
- Discovery is read-only.
- Provider Management owns provider service, coverage, and working schedule.
- Reviews & Ratings owns rating summaries.
- Shared Media owns physical asset/file lifecycle; consuming domains own attachment eligibility and business rules.
- Each account has one fixed role (Customer or Service Provider) and exactly one matching role-specific profile. UserAccount holds shared identity/basic data.

### Notifications

- Commit the business change first, then attempt direct best-effort FCM delivery.
- Do not introduce a notification Queue, Outbox, Worker, or scheduled retry.
- Push failure must not roll back a committed business change; follow the approved logging and invalid-token handling design.
- Do not send push notifications for regular Booking Chat messages.
- FCM credentials remain server-side and must never be embedded in the Flutter application.

### Offline and consistency

- The server remains authoritative. Local Drift/SQLite is an encrypted read cache plus unsent drafts, not an alternative business-write system.
- Do not implement an offline business-write queue, automatic replay/submission, or Last Write Wins.
- SQLCipher with an Android Keystore-protected key is the selected encryption design; implementation and Android compatibility still require verification.
- Follow the approved expectedVersion and Idempotency-Key contract. A stale-version conflict requires user review; do not silently overwrite or automatically retry an ambiguous mutation.
- Enforce owner_uid isolation. The logout retain-vs-clear policy remains an open Project Owner decision; do not independently choose destructive cleanup or retention behavior.

### Business and design guardrails

- Follow SRS v2.1 for current booking behavior. Do not revive superseded rules such as a four-hour response deadline, Expired Booking status, or automatic time-based reminders.
- Provider search geographic filtering is governorate-only; do not add city/area, distance, GPS, or precise-location filtering to the MVP.
- Figma UI/UX is complete. Implement the approved Design System and reusable components; do not redesign screens or invent a new design direction unless the assigned task explicitly authorizes it.
- Read the SRS and Scope Baseline for exact image, chat, review, account, and other MVP rules. Do not infer limits from this summary.

## 5. Execution protocol

For each implementation task:

1. **Understand:** Identify the expected outcome, boundaries, affected module(s), human Owner, and acceptance criteria.
2. **Check dependencies:** Verify predecessor WBS tasks and mandatory gates using `docs/agent/TASK_REGISTER.md` and actual evidence. A target date passing does not mean a dependency is complete.
3. **Inspect:** Review relevant source files, existing patterns, tests, configuration, and current Git state.
4. **Plan:** For non-trivial work, prepare a concise plan with intended files/components, implementation steps, risks, and tests. Proceed when the task is sufficiently specified and within approved scope. Pause only for a real blocker, unresolved decision, missing authorization, or failed prerequisite gate.
5. **Implement:** Keep changes inside the assigned task and module boundaries. Follow the repository's established branch/PR convention. Do not commit ordinary feature implementation directly to the default branch.
6. **Verify:** Run relevant tests and checks. Inspect test assertions, setup, environment, and results. Distinguish automated evidence from manual/device verification.
7. **Review:** Inspect the final diff for scope creep, security/privacy issues, accidental secrets, generated-file noise, and regressions.
8. **Report:** Provide the WBS ID, human Owner, changed files, commands/tests and exact outcomes, evidence, limitations, unresolved decisions, and gate/dependency impact.

Do not bypass a dependency or mandatory gate. Report blockers against the exact WBS ID or gate and state what evidence is missing.

## 6. Repository and collaboration rules

- Inspect before creating: do not duplicate an existing file, module, configuration, workflow, or convention.
- Preserve unrelated changes. Never overwrite work merely because it differs from the Agent's expectation.
- Do not invent a branch naming convention or PR requirement if the repository has not established one; report that repository setup convention as a prerequisite under the responsible WBS task.
- Keep commits focused and messages descriptive.
- Do not commit generated build artifacts, local caches, IDE state, temporary files, secrets, or machine-specific configuration unless explicitly required by an approved task.
- Keep agent-context files concise and navigational. Reference source documents instead of copying large sections into multiple places.

## 7. Security and secrets

- Never commit credentials, service-account files, private keys, access tokens, passwords, signing keys, or real user data.
- Do not ask a user to paste secrets into source files, prompts, or committed configuration.
- Use documented environment-variable patterns and safe test credentials.
- Do not weaken authorization, Firestore Rules, ownership checks, validation, or rate limits merely to make a test pass.
- Treat account, booking, address, chat, and media data as protected. Preserve participant and owner isolation.
- Before adding project reference documents or other non-code materials, consider the repository's visibility and confirm that the material is suitable for public disclosure.

## 8. Evidence and truthful status reporting

Use precise statuses:

- **Not Started**
- **In Progress**
- **Implemented — Not Verified**
- **Verified — Evidence Available**
- **Blocked**
- **Accepted by Human Owner / Reviewer**

Rules:

- Code generation, compilation, formatting, or a successful command alone does not prove a task is Done.
- A test report must identify the command, environment/device where relevant, result, and skipped/failed cases.
- External-service claims require evidence from the relevant provider/test environment. Do not claim FCM receipt, email delivery, storage permissions, hosting behavior, encryption compatibility, or deployment health based only on configuration or mocks.
- Do not claim repository setup, integration, deployment, release, or MVP acceptance without current evidence.
- Planning target dates are not completion evidence.
- The Agent may recommend completion; only the human Owner and required reviewer accept the task.

## 9. Required completion report

At the end of a task, report:

- **WBS ID / Task**
- **Human Owner**
- **Status**
- **Scope completed**
- **Files changed**
- **Tests/checks run:** command, environment, result
- **Evidence:** logs, reports, screenshots, or artifact paths
- **Not tested / limitations**
- **Open decisions / blockers**
- **Dependency or gate impact**
- **Human review required:** yes/no, with reason

The Agent assists the human Owner. It does not own a WBS task, approve its own output, or independently authorize a scope, architecture, API, data, or security change.

## 10. Agent Context Framework maintenance

The shared Agent Context Framework lives under docs/agent/, with this file at the repository root.

- Treat these files as the team's maintained execution guidance, not as independent sources of product requirements.
- Update derived context when the authoritative project sources change; record which source/version caused the update.
- Keep shared context identical for all team members. Use module-specific files for reusable domain/feature knowledge. Derive task-specific execution guidance at runtime from `docs/agent/TASK_REGISTER.md`, `GOVERNANCE.md`, `QUALITY_GATES.md`, `CODEX_PLAYBOOK.md` when relevant, and applicable shared/module contexts; do not maintain one context file per WBS item.
- The Project Owner has delegated direct creation and maintenance of framework files to the designated context maintainer. This authorization is limited to /AGENTS.md and docs/agent/**. It does not authorize application-code changes, edits to authoritative SRS/Baseline/Architecture documents, deployments, secrets, destructive operations, or other repository administration. Updates to WBS execution records must follow the approved task-record change process and be reflected in `docs/agent/TASK_REGISTER.md`.

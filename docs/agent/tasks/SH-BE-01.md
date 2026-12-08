# Task-Specific Context — SH-BE-01

**WBS ID:** SH-BE-01  
**Task:** Repository baseline & Flask Backend foundation  
**Human Owner:** Fahd  
**Workstream:** Shared Foundation  
**Task size / complexity:** L / 5 complexity points  
**Task Board target date:** 09 December 2026  
**Dependencies:** None  
**Start gate:** Start immediately — shared repository + Backend foundation  
**Task Board snapshot status:** Not Started in v1.2; verify current status and evidence before execution.

**Source baseline:** Final Task Board v1.2 Reconciled; System Architecture v1.0.1 EN; Agent Context Framework baseline dated 08 December 2026.

> This file is task-specific operational guidance. The Task Board remains the only authority for WBS identity, Owner, dependencies, deliverable, acceptance criteria, Definition of Done, target date, and status. This file does not change or independently accept any of them.

## 1. Task objective

Establish a verified, reproducible repository baseline and a minimal runnable Flask Modular Monolith foundation that the later Backend capability tasks can build on safely.

The outcome is a working project skeleton and documented setup—not a partially implemented marketplace Backend. Keep the foundation small, testable, secure, and consistent with the approved Architecture.

## 2. Authoritative task deliverable

The Task Board defines the deliverable as:

> Verified or newly initialized project repository baseline plus runnable Flask Modular Monolith skeleton; environment/configuration, health endpoint, logging and pytest setup.

Do not replace this with a broader Backend implementation or claim completion from the existence of the GitHub repository and Agent Context files alone.

## 3. Scope boundaries

### In scope

- Inspect and verify the current repository identity, remote URL, default branch, branch/PR convention, current tree, and existing project instructions.
- Establish or document the Flutter/Backend workspace layout without overwriting existing work.
- Ensure the root .gitignore and .env.example are present and appropriate for the actual repository layout.
- Preserve and verify the repository-root AGENTS.md. Update it only when a real task-relevant gap is found and the update remains within approved repository instructions.
- Establish a minimal Flask Backend application skeleton that starts locally.
- Add environment-based configuration, a non-sensitive health endpoint, application logging, pytest configuration/setup, and at least one smoke test.
- Document reproducible repository and local Backend setup/run/test steps.
- Verify that no privileged credential, private key, token, password, or real environment secret is committed.

### Out of scope

- Marketplace capability implementation: Authentication/OTP, Identity & Access, Accounts & Profiles, Provider Management, Discovery, Booking, Chat, Shared Media, Notifications, and Reviews.
- Freezing API DTOs, validation catalogues, error envelopes, pagination, idempotency, expectedVersion, or OpenAPI contracts. These belong to SH-API-01 and the approved Architecture/API gate.
- Implementing the Flutter application foundation. That belongs to SH-FL-01.
- Firestore indexes, reference-data seeding, and executable Security Rules. Follow their own WBS tasks and gates.
- Implementing external-service PoCs or claiming that hosting, email, FCM, or Storage has been verified.
- Production deployment, release preparation, feature work, or paid infrastructure.
- Any change to WBS ownership, dependencies, acceptance criteria, architecture, or MVP scope.

## 4. Required context to load

Read the repository-wide instructions and shared project context first:

1. Repository-root AGENTS.md.
2. docs/agent/START_HERE.md and docs/agent/DOCUMENT_AUTHORITY.md.
3. docs/agent/PROJECT_CONTEXT.md.
4. docs/agent/ARCHITECTURE_GUARDRAILS.md.
5. docs/agent/ENGINEERING_STANDARDS.md.
6. docs/agent/EXECUTION_WORKFLOW.md.
7. docs/agent/QUALITY_GATES.md.
8. docs/agent/OPEN_DECISIONS.md.

For this task, pay particular attention to:

- The Flask Modular Monolith and technology constraints in Architecture Guardrails.
- Repository/toolchain discipline and Flask/Python standards in Engineering Standards.
- Task-level Definition of Done and evidence requirements in Quality Gates.
- The repository-baseline note and unresolved branch/PR convention in Open Decisions.
- The current SH-BE-01 row in the Task Board v1.2 Reconciled.

The cross-cutting Testing & Observability context may be loaded for test/logging conventions. No feature-specific Backend Domain context is required to create the shared skeleton. Load a Domain context only if the task scope is explicitly changed through the proper approval path.

## 5. Implementation guidance

Follow this sequence. Inspect before creating or changing files.

### 5.1 Verify the existing repository

- Confirm the remote points to the intended repository: https://github.com/Fahd74/Fe-Alkhedma.
- Confirm the default branch is currently main; do not rely only on a historical note.
- Inspect the active branch, working tree, existing branches, recent repository structure, project files, CI/workflow files, and any existing Backend or Flutter code.
- Identify any existing branch naming and pull-request convention from repository instructions, workflows, and established history.
- Preserve unrelated work. Do not reinitialize, rename, clean, or overwrite an existing project structure simply to match a proposed layout.

The repository has already been connected and Agent Context files have been committed. This is useful baseline evidence, but it does not prove that the SH-BE-01 deliverable or acceptance criteria are complete.

### 5.2 Document repository and collaboration conventions

The Task Board requires the repository URL/identity, default branch, and branch/PR convention to be documented.

- Record the verified remote identity and default branch.
- Reuse an established branch/PR convention when one exists.
- If no convention exists, do not invent one and describe it as approved. Obtain the Owner/Technical Lead decision and record the agreed convention before treating this acceptance item as satisfied.
- Do not generalize the direct-to-main exception for Agent Context Framework maintenance to normal application implementation. Ordinary implementation follows the task-branch/PR workflow.

### 5.3 Establish the workspace baseline

- Verify that the repository has a clear Flutter/Backend workspace layout.
- Record the actual paths and their responsibilities in the project setup documentation.
- Reuse existing layout and conventions where possible. The Task Board does not prescribe exact directory names; do not create a competing structure without need.
- Ensure the root .gitignore excludes environment secrets, Python virtual environments/caches, test/coverage output, local machine state, and other generated files appropriate to the actual toolchain.
- Ensure .env.example contains variable names and safe placeholders only. Never place real values in it.
- Keep the existing AGENTS.md as the repository-wide entry point. Do not replace its operating rules with a narrower task prompt.

### 5.4 Create only the minimal Flask foundation

The approved Backend direction is one Python Flask Modular Monolith deployable—not Microservices.

The skeleton should establish the smallest useful structure for:

- Application startup and configuration.
- HTTP/controller responsibilities.
- Application Service layer.
- Domain layer boundaries.
- Infrastructure/adapter boundaries.
- Health endpoint.
- Logging.
- Pytest setup and smoke-test execution.

Apply the project's established patterns where they exist. If a necessary convention is absent, make the smallest proposal and route the decision through the Owner/Technical Lead rather than silently establishing a permanent project-wide rule.

Do not implement marketplace Domain behavior or introduce internal HTTP calls between Backend modules. Controllers remain thin; Domain invariants belong to their owning Domain modules when those capability tasks are implemented. Keep Firebase, email, FCM, and Storage SDK details behind infrastructure adapters in the later relevant tasks.

The health endpoint should confirm that the local application starts and responds without exposing secrets, environment values, credentials, or protected data. Do not make local startup depend on live external providers unless an approved requirement explicitly demands it.

### 5.5 Configuration, secrets, and logging

- Read environment-specific configuration from environment variables or the repository's approved configuration mechanism.
- Keep real credentials and secrets out of source, committed files, test fixtures, screenshots, and logs.
- Add only safe placeholders to .env.example.
- Keep privileged Firebase/Admin, service-account, FCM, and other server credentials Backend-only. This foundation task does not require committing or embedding any such credential.
- Never introduce a Firebase Blaze/Billing dependency, Cloud Functions requirement, or other paid Firebase dependency. Firebase Spark is a locked MVP constraint.
- Use useful, consistent application logs while excluding passwords, tokens, secret values, OTPs, and unnecessary personal/protected data.
- Ensure health responses and error output do not disclose internal configuration or stack traces to callers.

### 5.6 Pytest and smoke test

- Establish pytest as the Backend test runner using the repository's actual pinned Python/toolchain configuration.
- Add at least one deterministic smoke test for the Flask application/health endpoint.
- Verify both that the test can execute in the documented local setup and that the Backend can start locally using the documented command.
- Keep the smoke test independent of real production credentials and paid/external services.
- Do not claim that a mock proves external-service delivery, storage policy, hosting reliability, or physical device behavior.

## 6. Non-negotiable technical guardrails

- **Architecture:** one Flask Modular Monolith deployable. No Microservices split, no hidden serverless substitute, and no internal HTTP calls between Backend modules.
- **Trust boundary:** protected business-changing operations will go through Flask. Flutter client-side validation is not a security or business authority.
- **Identity:** protected requests will be independently authenticated and authorized by the Backend in the relevant identity task. Do not create placeholder authorization that trusts caller-supplied account or role values.
- **Secrets:** no privileged credentials in Git, Agent prompts, fixtures, examples, or logs.
- **Firebase plan:** Spark only. No Blaze, billing account, or paid Firebase dependency for MVP.
- **Scope:** no marketplace feature implementation, no API contract freeze, and no expansion of the approved MVP.
- **Change control:** do not change task ownership, dependencies, canonical project documents, API/data contracts, or security policies under this foundation task.

## 7. Acceptance criteria checklist

The following criteria are taken from the SH-BE-01 Task Board row. The Owner must verify each item against the actual repository and execution evidence.

- [ ] Repository URL/identity is recorded.
- [ ] Default branch and branch/PR convention are documented.
- [ ] Flutter/Backend workspace layout is present and documented.
- [ ] Root .gitignore is present and appropriate.
- [ ] .env.example is present and contains no real secrets.
- [ ] Repository-root AGENTS.md is present and usable.
- [ ] Flask Backend starts locally.
- [ ] Health endpoint responds successfully.
- [ ] Environment variables carry secrets; no privileged credential is committed.
- [ ] Pytest setup is present and usable.
- [ ] At least one smoke test passes.
- [ ] Repository/setup steps and remote URL are documented.
- [ ] Baseline branch runs and the work has been reviewed by Fahd.

These checkboxes are an execution aid only. The Task Board remains authoritative, and the human Owner decides whether evidence satisfies the acceptance criteria.

## 8. Verification and evidence to capture

Record evidence sufficient for another team member to reproduce the setup:

- Verified repository URL, default branch, active branch, and documented branch/PR convention.
- Relevant repository tree/workspace layout and the purpose of the Flutter and Backend roots.
- Python version and dependency/toolchain source actually used; do not invent or upgrade versions.
- Exact install/setup command(s) and exact local Backend startup command.
- Health endpoint path, request method, response status, and a safe sample response.
- Exact pytest command, test count, pass/fail/skip results, and output.
- Files added or changed, with a concise reason for each.
- Secret-safety review result: confirm no real credentials or privileged files were staged/committed.
- Final diff and Git status; confirm unrelated work was preserved.

Examples of useful repository-inspection commands include git status, git remote, and git branch listing commands. Use the repository's actual toolchain and document the commands that were really run. A command listed in this file is not evidence until executed and its result is recorded.

## 9. Blockers and unresolved items

Stop and report the precise blocker if any of these prevents safe acceptance:

- The remote, repository identity, or default branch cannot be verified.
- The existing workspace contains uncommitted or conflicting work that cannot safely be preserved.
- No branch/PR convention exists and the required policy has not been approved by the Owner/Technical Lead.
- A required Python/runtime/dependency decision conflicts with existing repository configuration or cannot be resolved without an unapproved choice.
- An implementation choice would freeze an API contract, data model, security rule, or architecture detail assigned to another task.
- A secret or privileged credential is already tracked or exposed. Do not copy it into another file or commit it; report it through the appropriate secure process.

Related items that remain separate:

- SH-API-01 owns the capability API contract/OpenAPI freeze. Its open contract items must not be guessed here.
- SH-FL-01 owns the Flutter application foundation.
- SH-DB-01 and SH-SEC-01 own their database/security setup and gates.
- External provider PoCs and hosting validation remain separate tasks; do not describe them as complete because the Flask skeleton runs locally.

## 10. Delivery and Owner handoff

Before asking the Owner to review, provide:

1. WBS ID and exact task name.
2. Human Owner and the Task Board acceptance checklist result.
3. Repository identity, default branch, workspace layout, and branch/PR convention.
4. Files changed and a brief explanation of each.
5. Exact setup, start, and test commands with actual outcomes.
6. Health endpoint evidence and pytest smoke-test output.
7. Secret-safety review result.
8. Known limitations, unverified items, and any blocker requiring a decision.
9. Confirmation that no API/domain feature scope or unrelated repository work was changed.

The Agent may prepare implementation and evidence, but it does not own or accept the task. Fahd remains the human Owner and reviewer for SH-BE-01.

## 11. Source traceability

Derived from:

- Final Task Board v1.2 Reconciled — SH-BE-01 row (task identity, Owner, dependencies, target date, deliverable, acceptance criteria, Definition of Done, and start gate).
- System Architecture v1.0.1 EN — approved Flask Modular Monolith, trust boundaries, technology/billing constraints, Backend responsibilities, and validation expectations.
- Repository-root AGENTS.md — mandatory context loading, scope control, inspection, execution, evidence, and human acceptance.
- docs/agent/ARCHITECTURE_GUARDRAILS.md — architectural and security invariants.
- docs/agent/ENGINEERING_STANDARDS.md — repository/toolchain discipline, Flask structure, secrets, logging, and testing.
- docs/agent/EXECUTION_WORKFLOW.md — task workflow and branch/PR policy.
- docs/agent/QUALITY_GATES.md — task-level Definition of Done and evidence rules.
- docs/agent/OPEN_DECISIONS.md — repository-baseline and unresolved technical/operational caveats.

If any statement in this derived context conflicts with a current canonical source, the canonical source wins. Correct this file after confirming the authoritative change; do not silently modify the SRS, Scope Baseline, Architecture, or Task Board.

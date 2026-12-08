---
name: superpowers-project-adapter
description: Adapts Superpowers development skills to the Home Services Marketplace WBS, approved architecture, task gates, team ownership, and execution rules. Use when the Superpowers plugin or one of its skills is available in this repository.
---

# Superpowers — Home Services Marketplace Compatibility

This skill is an adapter for the upstream Superpowers plugin. It does not contain or replace the Superpowers plugin itself. Follow upstream skills where they help, but always obey the project authority and constraints below.

## 1. Priority and authority

The priority order is:
1. Explicit instructions from the user and human project authorities.
2. Repository `AGENTS.md`.
3. Canonical SRS, MVP Scope Baseline, and System Architecture according to `docs/agent/DOCUMENT_AUTHORITY.md`.
4. `TASK_REGISTER.md`, `GOVERNANCE.md`, `QUALITY_GATES.md`, Open Decisions, and the relevant module contexts.
5. This adapter and upstream Superpowers skills.
6. General agent defaults.

Superpowers must never silently change requirements, MVP scope, architecture, domain ownership, API/data/security contracts, WBS ownership, dependencies, or acceptance criteria.

## 2. Existing WBS task vs. new/unclear feature

For an existing WBS task:
- Treat its approved task record and canonical project sources as the established specification.
- Do not run a full brainstorming interview merely because the upstream brainstorming skill normally precedes creative work.
- Read the project context and code first. Ask only about a genuinely unresolved detail that changes the implementation and is not answered by approved sources.
- Do not reopen decisions already approved by the Project Owner or Technical Lead.

For a genuinely new feature, requirement change, or materially ambiguous product/design request:
- Use brainstorming to expose real alternatives and trade-offs.
- Do not treat an agent proposal as approved. Obtain the appropriate human decision and update authoritative sources through the approved change process before implementation.
- An explicit request to proceed with a small, clear change should not be delayed by unnecessary discovery questions.

## 3. Plans and task artifacts

- The project runtime Task Execution Brief and the plan prepared under `AGENTS.md` are the primary execution artifacts.
- Keep ordinary WBS task plans in the current session unless the user asks to save a persistent plan.
- Do not create a per-task file, a duplicate task tracker, or `docs/superpowers/plans/` by default. The project intentionally avoids one plan/context file for each of its 51 WBS tasks.
- If a task is cross-module or needs a persistent design/specification, obtain the appropriate decision and use the repository's approved documentation/change-control location.

## 4. TDD and testing

- Apply test-first development when the behavior can be expressed in a reliable automated test and the existing project harness supports it.
- A failing test should fail for the expected behavioral reason; then implement the smallest change and rerun the relevant tests.
- Do not delete or discard existing production code solely to satisfy an upstream TDD ritual. For generated code, configuration, UI-only visual changes, or tasks where a pre-implementation test is not practical, use the appropriate test strategy and explain the evidence.
- Do not create brittle tests coupled to implementation details or weaken requirements/assertions to obtain a green run.
- Follow the task's Definition of Done and `QUALITY_GATES.md`; Superpowers test guidance supplements, not replaces, them.

## 5. Debugging and verification

- Use systematic root-cause investigation for reproducible bugs, test failures, build failures, and integration problems.
- Do not guess at fixes. Reproduce where possible, inspect logs/diffs and data flow, state a testable hypothesis, and change one cause at a time.
- Before claiming completion, run the relevant verification and inspect the output. Report command, environment, exit status, failures/skips, and any manual/external evidence still required.
- Never claim an external service, Security Rules gate, email delivery, FCM receipt, storage policy, hosting behavior, or physical-device check is verified without direct evidence.

## 6. Subagents, parallel work, and worktrees

- Use subagent-driven development only when the current Antigravity surface actually supports the needed subagent capability and the plan contains independent, separable work.
- Never delegate project-authority decisions, security authorization, scope changes, acceptance, or the human Owner's accountability.
- Every subtask must remain traceable to the parent WBS task. Do not create parallel contributors that modify the same files or shared contracts without an explicit coordination plan.
- Do not follow any upstream instruction to continue autonomously through a conflict, failed gate, security-sensitive action, or required human decision. Stop and escalate under `AGENTS.md`.
- Do not create Git worktrees automatically unless the repository's approved branch/worktree convention requires them or the user authorizes them. Do not invent a branch naming convention.
- Do not commit ordinary feature implementation directly to the default branch, push, merge, publish, or create releases without the applicable authorization and repository process.

## 7. Code review and branch completion

- Use upstream review skills when useful and supported, especially for substantial changes or before a merge.
- Treat reviewer output as findings to verify, not automatic instructions. Check each suggestion against approved project sources, actual code, and tests.
- Fix confirmed critical/high-impact findings. Escalate disagreements involving requirements, architecture, security, or scope.
- The Agent may recommend completion but cannot accept the WBS task on behalf of its human Owner or reviewer.

## 8. Keep the workflow proportionate

- Small, clear, low-risk tasks should remain small. Do not force a full design document, multi-agent implementation, Git worktree, or multiple review layers when they add no value.
- For large or cross-module tasks, use the useful Superpowers steps while retaining the project's formal task brief, gates, and human review.
- Preserve the current team workflow and the single accountable WBS Owner.

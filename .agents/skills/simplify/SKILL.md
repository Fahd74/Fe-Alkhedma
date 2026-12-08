---
name: simplify
description: Simplifies in-scope code for clarity, consistency, and maintainability without changing behavior. Use when the user asks to simplify or clean up code, during a focused refactoring review, or after implementation when a clear low-risk simplification is valuable.
---

# Simplify

Improve comprehension and maintainability without changing externally observable behavior. The goal is not fewer lines or cleverer code; it is code a teammate can understand, test, and maintain more easily.

## When to use

- The user asks to simplify, clean up, or reduce complexity.
- A focused review finds unnecessary nesting, duplication, misleading names, dead code, or an abstraction that adds no value.
- Recently changed code is correct and verified, but a clear simplification would materially improve readability.

Do not trigger a broad cleanup merely because a task is complete. Do not simplify code you do not yet understand, code with unclear behavior, generated/vendor code, or performance-critical code without evidence.

## Project boundaries first

1. Read `AGENTS.md` and the relevant task/module context.
2. For a WBS task, remain within that task's authorized scope and module boundary.
3. Inspect neighboring implementations, tests, and Git history where useful to understand why the current code exists.
4. Preserve approved APIs, DTOs, data models, domain ownership, authorization, Firestore rules, storage policy, offline behavior, and all SRS/Architecture decisions.
5. Do not redesign Figma screens or alter the Design System as part of simplification.

If a simplification would change behavior, public contracts, architecture, persistence, security, or another module's responsibility, stop and request the required human decision.

## What to look for

Prefer concrete readability improvements:
- Deep or duplicated conditional logic that can be expressed more clearly.
- Repeated logic with one stable meaning and a clear shared owner.
- Overlong functions with separable responsibilities.
- Unclear or misleading identifiers.
- Dead code proven to be unused/unreachable.
- Abstractions that add indirection without protecting a real boundary.
- Comments that only repeat the code; preserve comments explaining why a constraint exists.

Avoid:
- Changing behavior to make the code shorter.
- Compressing readable code into nested ternaries or dense expressions.
- Removing abstractions needed for testability, platform boundaries, or domain ownership.
- Renaming public contracts or moving files without a concrete benefit.
- Unrelated cleanup and large formatting-only diffs.
- Premature performance optimization.

## Safe simplification loop

1. Establish the current behavior from requirements, callers, tests, and existing usage.
2. Identify one concrete simplification and explain why it improves comprehension.
3. Make the smallest coherent change.
4. Keep or add tests that prove the existing behavior is preserved. Do not weaken assertions to make the new implementation pass.
5. Run the narrow relevant tests after each logical change, then the broader checks required by the task/gate.
6. Inspect the diff and compare behavior, side effects, error handling, ordering, and edge cases.
7. If behavior changes unexpectedly or verification fails, revert that simplification and report it rather than layering speculative fixes.

For Flutter/Dart, follow the repository's existing conventions and relevant checks such as `dart format`, `flutter analyze`, and targeted unit/widget tests. For Flask/Python, follow the repository's lint/test conventions and relevant pytest coverage. Do not claim commands passed unless they were actually run.

## Output

Summarize:
- What was simplified and why.
- What behavior/contracts were intentionally preserved.
- Files changed.
- Tests/checks run and exact results.
- Any simplification considered but not performed due to risk or missing evidence.

If the code is already clear, say so and leave it unchanged. A successful simplify pass may produce no code changes.

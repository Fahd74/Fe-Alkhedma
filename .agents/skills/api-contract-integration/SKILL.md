---
name: api-contract-integration
description: Designs, implements, and reviews Flask-to-Flutter API contracts and integration behavior using the project's approved envelopes, authentication, pagination, idempotency, and version-conflict rules. Use whenever changing endpoints, DTOs, OpenAPI, networking, error mapping, retries, or Backend/Flutter integration.
---

# API Contract & Integration

Use this skill whenever a task changes or consumes a Flask API, request/response DTO, OpenAPI document, Flutter API client, error mapping, pagination, idempotency, optimistic concurrency, or Backend/Flutter integration.

This skill handles contract consistency; it does not own feature business rules or turn draft endpoint definitions into approved contracts.

## 1. Load the correct sources

Read:
- `/AGENTS.md`, `docs/agent/START_HERE.md`, `DOCUMENT_AUTHORITY.md`.
- `docs/agent/modules/cross-cutting/api-client-and-contracts.md`.
- `docs/agent/QUALITY_GATES.md`, especially the API Capability Gate.
- Relevant Backend and Flutter module contexts for the capability being changed.
- Exact WBS task record and dependency evidence from `docs/agent/TASK_REGISTER.md`.
- Canonical Architecture v1.0.1, SRS v2.1, and Scope Baseline v1.1 sections governing the feature.

Identify the API Capability Gate status before integrating dependent feature work.

## 2. Approved shared transport conventions

Use these established conventions unless a later approved canonical decision supersedes them:

- Base prefix: `/api/v1`.
- Protected requests: `Authorization: Bearer <Firebase ID Token>`.
- Request correlation: `X-Request-ID`; Backend generates one when absent.
- Success envelope: `data`, optional `pagination`, and `meta.requestId`.
- Error envelope: `error.code`, `error.message`, optional `error.details`, and `meta.requestId`.
- List pagination uses opaque cursors. The client returns `nextCursor` unchanged; do not expose Firestore cursor fields/document IDs.
- Replay-protected commands use `Idempotency-Key`, 24-hour retention, same key + same canonical payload replay, same key + different payload conflict, and atomic concurrent duplicate handling.
- Booking Aggregate mutations use `expectedVersion` where required. Initial Booking creation is the exception; version starts at 1. Version check and write are atomic; stale version returns 409 `VERSION_CONFLICT`.
- Standard HTTP status codes follow the condition and the approved API contract; do not invent a capability-specific error code without contract approval.

These shared choices do not mean every endpoint, field-level DTO, validation limit, or error mapping is already frozen.

## 3. Contract ownership and freeze

- The owning Domain controls its business rules and eligibility; API transport must express, not redefine, those rules.
- `SH-API-01` owns the capability contract freeze/OpenAPI baseline. Check its current record and gate evidence before relying on a capability contract.
- A feature task may consume a frozen contract or approved direct-read path; it must not independently create a conflicting DTO or endpoint.
- Mark every contract detail as Approved, Draft, Open, or Not Verified according to its evidence.
- Do not silently change a frozen request, response, error, pagination, idempotency, or concurrency contract. Escalate cross-module breaking changes for human approval.
- If a required DTO or endpoint is still open, report the missing contract and the impact. Do not guess field names, optionality, validation, enum values, sort order, page limits, or status codes.

## 4. Backend implementation guidance

- Keep Flask controllers thin: parse/validate transport shape, invoke the owning Application Service, map result to the approved response envelope.
- Perform authentication, trusted UserAccount role/status resolution, authorization, ownership/participant checks, business validation, and atomic persistence in Backend layers.
- Do not let one module write another module's owned business state.
- Keep external SDKs and persistence adapters out of Domain Entities.
- Return only fields authorized for the actor and use case.
- Never log ID Tokens, passwords, OTP values, signed URLs, private addresses, or sensitive Booking/Chat content.
- Use the correct conflict semantics for idempotency and Booking expectedVersion. Do not turn conflicts into silent overwrites or automatic retries.

## 5. Flutter client integration guidance

- Use the established shared API client, token interceptor, repository, DTO mapping, and Bloc/Cubit conventions.
- Keep widgets and Cubits free of raw transport-policy duplication.
- Map server validation, authentication, authorization, conflict, rate-limit, and server failures into explicit typed states/messages according to existing project patterns.
- Preserve opaque cursors exactly.
- Generate and persist idempotency keys according to the approved command contract; reuse the same key for an explicit retry after an ambiguous result.
- Do not automatically retry an ambiguous mutation or queue a business command for later offline replay.
- Booking 409/version conflicts require showing the latest authoritative state and user review; do not overwrite the user's input silently.

## 6. Required contract/integration checks

Select tests from the task DoD and API Capability Gate, including where relevant:
- OpenAPI structural validation.
- Representative success/error envelope contract tests.
- DTO serialization/deserialization and field validation tests.
- Authentication and authorization outcomes.
- Opaque cursor round-trip and pagination boundary tests.
- Same idempotency key/same payload replay.
- Same key/different payload conflict.
- Concurrent duplicate command behavior.
- Booking stale expectedVersion -> 409 and preservation of user input for review.
- Flutter typed error mapping and UI state handling.
- Backend/Flutter integration tests against the same approved contract.

Run the actual commands where available and report exact environment, exit status, skipped/failed tests, and artifacts. A generated client or a valid OpenAPI file alone does not pass the gate.

## 7. Stop and escalate when

Stop the affected integration if:
- The capability endpoint/DTO is not frozen and implementation would require guessing.
- OpenAPI and Backend behavior disagree.
- Flutter and Backend use different payloads, error semantics, or concurrency rules.
- A proposed contract change alters Domain ownership, security, business behavior, or another module's scope.
- API Capability or Firestore Security prerequisites are not evidenced.

Continue only independent work that does not rely on the unresolved contract.

## 8. Completion report

Report the WBS ID/Owner, contract version/status, endpoint/DTO files changed, affected Backend/Flutter modules, tests and exact outcomes, OpenAPI evidence, compatibility risks, and unresolved contract decisions. Do not claim integration success without evidence from both sides.

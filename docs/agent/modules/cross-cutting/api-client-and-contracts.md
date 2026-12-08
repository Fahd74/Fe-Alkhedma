# Cross-Cutting Context — API Client & Contracts

**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Status:** Approved shared API design decisions; endpoint inventory/DTOs/error catalogue are initial drafts pending capability-level freeze.  
**Canonical sources:** Architecture v1.0.1 EN Sections 6, 19–21; SRS v2.1; MVP Scope Baseline v1.1; Task Board v1.2; Handoff v1.0.1.

> This context defines shared transport conventions. It does not own any feature's business rules, authorize a new endpoint, or turn draft DTOs into approved contracts.

## 1. Purpose and boundaries

The API contract connects the Flutter Android application to the Flask Modular Monolith over HTTPS. Flask remains the authoritative boundary for business-changing commands, application authorization, validation, persistence, and trusted integrations.

### Shared API concerns

- URL versioning and HTTP conventions.
- Protected-request authentication header.
- Consistent success/error response envelopes.
- Correlation/request identifiers.
- Opaque cursor pagination.
- Idempotency-Key handling for protected commands.
- Booking Aggregate expectedVersion handling.
- Flutter API client behavior and typed error mapping.
- OpenAPI validation and contract change control.

### Not owned here

- Booking, Review, Chat, Provider, or Account business rules.
- Firestore physical schema or Security Rules.
- Feature-specific fields, validation limits, actor eligibility, or endpoint inventories.
- Authentication/OTP lifecycle, Firebase Admin integration, or FCM delivery.
- Offline persistence/draft ownership beyond the API retry/submit boundary.

The relevant Domain context and canonical SRS/Architecture control feature behavior. API design must not introduce new business requirements.

## 2. Approved API design decisions

Architecture v1.0.1 Section 19.1 records the following approved choices:

| Concern | Approved convention |
|---|---|
| Base path/version | Every application endpoint uses `/api/v1`. |
| Response envelope | Success: `data`, optional `pagination`, `meta.requestId`. Error: `error.code`, `error.message`, optional `error.details`, `meta.requestId`. |
| Pagination | List endpoints use opaque cursors. The client returns `nextCursor` unchanged; Firestore cursor fields/document IDs are not exposed as API contract. |
| Idempotency | Commands that require replay protection receive `Idempotency-Key` header. Retention is 24 hours; same key + same canonical payload replays original result; same key + different payload returns 409 Conflict; concurrent duplicates are handled atomically. |
| Booking concurrency | Booking Aggregate mutations include `expectedVersion`, except initial Booking creation. Booking version starts at 1 and increments once per successful relevant aggregate mutation. Comparison and write occur in one Firestore transaction; mismatch returns 409 `VERSION_CONFLICT`. |
| Authentication | Protected endpoints require `Authorization: Bearer <Firebase ID Token>`. Flask verifies the token, loads trusted UserAccount role/status, then checks role, ownership/participation, and business-state authorization. |
| HTTP status | Use documented standard codes: 200, 201, 202, 204, 400, 401, 403, 404, 409, 422, 429, 500, and 503, according to the condition. |

Firebase Auth sign-in and token refresh remain Flutter Firebase SDK operations. Flask independently validates the ID Token on protected requests. OTP issuance/verification and password reset remain Backend operations; see the Authentication & OTP context.

## 3. Shared HTTP request conventions

- Base path is `/api/v1`.
- JSON request bodies use `Content-Type: application/json`.
- Protected endpoints send `Authorization: Bearer <Firebase_ID_Token>`.
- Commands requiring replay protection send `Idempotency-Key: <UUID>`.
- `X-Request-ID` is the correlation identifier. The Backend generates one if the client does not supply it.
- The request identifier is returned as `meta.requestId` on success and error responses.
- Use HTTPS; do not send tokens or sensitive payloads through query parameters or logs.

Do not assume every endpoint is protected by the same role or resource policy. Authentication is only the first check; each Domain still enforces resource/participant ownership and current business-state eligibility.

## 4. Response envelope

### 4.1 Success (illustrative)

```json
{
  "data": { "id": "resource_id" },
  "meta": { "requestId": "request_id" }
}
```

### 4.2 Paginated success (illustrative)

```json
{
  "data": [],
  "pagination": {
    "nextCursor": "opaque_value_or_null",
    "hasMore": true
  },
  "meta": { "requestId": "request_id" }
}
```

### 4.3 Error (illustrative)

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "User-facing message",
    "details": { "fieldErrors": {} }
  },
  "meta": { "requestId": "request_id" }
}
```

Interpretation:

- `error.code` is a stable machine-readable English code.
- `error.message` is user-facing and may be Arabic.
- `error.details` is optional structured diagnostic/field information.
- The examples show envelope shape only. They do not freeze feature-specific property names, field-error schema, or complete error catalogues.
- Do not expose stack traces, provider secrets, Firebase Admin details, or private resource information in error responses.

## 5. Pagination rules

- List endpoints use opaque cursor pagination.
- Flutter treats `nextCursor` as an opaque value and passes it back unchanged on the next request.
- Do not expose Firestore document IDs/cursor fields as the API pagination contract.
- The Backend owns query ordering, bounds, cursor validation, and authorization filters.
- A cursor never grants access: every page must reapply authentication and resource/ownership constraints.
- Exact per-endpoint page limits, stable ordering/tie-breakers, and cursor expiration behavior remain subject to capability-level contract/schema decisions.

The Discovery example in Architecture uses `GET /discovery/providers` with a required `governorateId`, optional `serviceCategoryId` and `name`, `sortBy` (`rating` or `startingPrice`), an opaque cursor, and a bounded limit. Preserve the Discovery Domain context for exact filter/sort behavior.

## 6. Idempotency rules

Use `Idempotency-Key` on business-changing commands where the approved endpoint contract requires replay protection.

- The server retains central Firestore idempotency records for **24 hours**.
- Same key + same canonical request payload returns the original outcome.
- Same key + different payload returns 409 Conflict.
- Concurrent duplicate commands must be processed atomically so only one business mutation is applied.
- Idempotency lookup/replay occurs before re-evaluating a now-stale Booking `expectedVersion` for an identical duplicate.
- The exact key/payload canonicalization, endpoint coverage, and client persistence strategy remain implementation details to freeze in the API contract.

### Flutter client behavior

- Do not silently generate a new key when retrying an ambiguous mutation.
- On a timeout with an unknown outcome, retain the original key and let the user explicitly retry/reconcile.
- Read requests may use bounded automatic retry according to the shared networking policy.
- Business mutations are not automatically retried on reconnect.
- Within the 24-hour idempotency retention window, an explicit retry of the same operation uses the original key.
- Outside that window, reconcile the operation status before creating a new key.
- Never replay an offline draft automatically.

## 7. Booking concurrency and 409 behavior

Booking Aggregate mutations, except initial Booking creation:

1. Include `expectedVersion`.
2. Read/compare the current Booking version and persist the command within the same Firestore transaction.
3. Increment the Booking version exactly once for each successful relevant mutation.
4. Return HTTP 409 with `error.code = VERSION_CONFLICT` when the submitted version is stale.
5. The Flutter client fetches the current authoritative Booking, shows the latest state/differences, and requires the user to review before retrying as a new user action.

Initial Booking creation starts at version 1.

**Do not apply Booking versioning to independent Chat or Review Aggregate Roots.** Chat/Review writes still need their own consistency and duplicate-protection rules; those must be defined per capability, not copied from Booking.

## 8. HTTP status and Flutter error mapping

The architecture's initial status conventions are:

| Status | Typical transport meaning | Flutter handling principle |
|---|---|---|
| 200 | Successful read or command response | Map response data to typed success state. |
| 201 | Resource created | Treat as confirmed creation only after parsing response. |
| 202 | Accepted for processing, only where a contract explicitly uses it | Do not assume completion unless the contract states so. |
| 204 | Successful operation with no response body | Do not attempt JSON-body parsing. |
| 400 | Malformed request / general bad request | Show safe request-level feedback. |
| 401 | Missing/invalid authentication | Re-establish valid Firebase session/token according to Auth flow. |
| 403 | Authenticated but not authorized | Do not retry as if it were a network error. |
| 404 | Resource not found or intentionally not disclosed | Show safe not-found state. |
| 409 | Conflict, including stale Booking version or idempotency payload mismatch | Refresh/reconcile; require explicit user review. |
| 422 | Semantically invalid request / domain validation failure | Map approved field/domain errors to actionable UI state. |
| 429 | Rate limit | Respect server response/contract; do not hammer retry. |
| 500 / 503 | Server or temporary service failure | Show recoverable failure; retry rules depend on read vs mutation and idempotency outcome. |

This table is a transport mapping aid, not a final per-endpoint status/error catalogue. That catalogue is part of `SH-API-01`.

## 9. Known representative endpoint inventory

Architecture v1.0.1 Section 19.3 records an initial endpoint inventory. Examples include:

| Capability | Method / path | Contract caution |
|---|---|---|
| Discovery | `GET /api/v1/discovery/providers` | Exact filters, ordering, bounds and DTOs follow Discovery + OpenAPI. |
| Booking creation | `POST /api/v1/bookings` | Initial create has no `expectedVersion`; architecture example uses `Idempotency-Key`. |
| Booking offer | `POST /api/v1/bookings/{bookingId}/offers` | Booking mutation uses `expectedVersion` and server-side actor/state validation. |
| Chat send | `POST /api/v1/bookings/{bookingId}/chat/messages` | Text only, max 1,000 characters; Chat eligibility follows Booking. |
| Review publish | `POST /api/v1/bookings/{bookingId}/review` | Independent Review aggregate; no Booking version field. |
| Review list | `GET /api/v1/providers/{providerId}/reviews` | Authenticated read of published Reviews. |
| Media upload session | `POST /api/v1/media/upload-sessions` | Backend issues a short-lived signed URL; Flutter uploads bytes directly to Supabase. |

The initial inventory also records profile, Provider Management, booking history, negotiation, clarification, appointment proposals, media completion/download, and device-registration routes. Read Architecture Section 19.3 and the relevant module contexts before relying on a path.

The inventory is explicitly a planning baseline. Do not infer that a route is already implemented or that its full DTO/schema has been approved.

## 10. Amounts, dates, and serialization

- Booking money values in the Architecture request examples use integer piastres, not floating-point currency amounts.
- Keep cursor tokens opaque.
- Follow the finalized API contract for timestamp format, timezone handling, optional/null semantics, enum casing, identifiers, and request field naming.
- Architecture Section 18.5 defines mixed optional-field handling: omit ordinary absent optional values; use explicit `null` only where removal has distinct meaning (for example a removed CustomerDefaultAddress). Do not use `null` for clear defaults such as zero review count.
- Do not independently introduce decimal money, date-only conversion, or inconsistent serialization conventions.

## 11. Flutter API client responsibilities

The shared Flutter API client should:

- Attach a current Firebase ID Token for protected requests.
- Centralize base URL/environment configuration, JSON serialization, request IDs, envelope parsing, and typed transport/domain errors.
- Support opaque pagination without decoding or modifying cursors.
- Support `Idempotency-Key` and Booking `expectedVersion` where the endpoint contract requires them.
- Preserve an idempotency key across an ambiguous outcome and explicit retry.
- Avoid automatic mutation retries and offline command replay.
- Distinguish transport failure, authentication failure, authorization failure, validation failure, and conflict.
- Never log ID Tokens, passwords, OTPs, signed URLs, or private Booking content.

Use the project's Bloc/Cubit/repository conventions. Widgets and Cubits do not replace Backend validation or own HTTP DTO policy.

## 12. WBS and gates

Relevant WBS IDs (re-check the current Task Board for Owner, prerequisites, deliverables, and accepted status):

- `SH-API-01` — Capability API contract freeze and OpenAPI baseline.
- `SH-API-02` — Shared Flutter API client, ID-token interceptor, JSON/error mapping, pagination, idempotency, and expectedVersion support.
- Feature Backend/API tasks — each capability's exact contract and validation.
- `INT-*` — Feature integration tasks that consume the frozen capability contract.

The API Capability Gate requires each in-scope capability to have a frozen request/response contract or documented direct-read path, consistent envelope/error/409 behavior, and Flutter/Backend agreement. OpenAPI validation and sample requests/responses are required evidence.

## 13. Open items — do not silently invent

Architecture v1.0.1 Section 19.6 and Handoff v1.0.1 record these as unfinished:

- Exhaustive field-level request/response DTO schemas.
- Per-endpoint validation rules and complete error-code catalogue.
- Exact query ordering, page limits, and tie-breakers.
- Idempotency coverage and canonical payload/key derivation per mutating endpoint.
- Detailed token middleware behavior and registration compensation behavior across Firebase Auth and Firestore.
- Capability-level contract tests and practical integration tests.
- Exact persistence of client idempotency keys across app restarts where needed.

Do not mark the API Capability Gate passed because a draft endpoint list, generated client, or sample OpenAPI file exists. Require validated contract evidence and human Owner acceptance.

## 14. Change traceability

- **Architecture v1.0.1 EN:** Sections 6, 12, 18, 19.1–19.7, 20, and 21.
- **SRS v2.1:** Feature requirements and Section 12 NFRs for security, data consistency, retry, performance, and offline.
- **MVP Scope Baseline v1.1:** API/security boundary decisions in Section 15 and business rules in Section 14.
- **Task Board v1.2:** `SH-API-01`, `SH-API-02`, capability and integration WBS items.
- **Handoff v1.0.1:** API Capability Gate, Security Gate, Offline/Conflict checks, and evidence expectations.
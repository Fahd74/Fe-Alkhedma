# SH-DB-01 Firestore Query and Index Mapping

Source mapping: System Architecture v1.0.1, Sections 18.2–18.5; API contract baseline in `docs/api/openapi.json`.

| Query | Filter/order mapping | Index status |
|---|---|---|
| Customer active Bookings | `customerAccountId`, active `status`, `latestActivityAt DESC`, document ID tie-breaker | Manifest included; Emulator query execution pending backend field/status fixture contract. |
| Provider Booking requests | `providerAccountId`, `status` in Pending/Clarification, `latestActivityAt DESC`, document ID tie-breaker | Manifest included; Emulator query execution pending backend field/status fixture contract. |
| Provider schedule | `providerAccountId`, Accepted/On The Way/In Progress, confirmed appointment order within requested month | **Blocked:** Architecture does not define the persisted appointment field path or exact date-range query. Do not guess an index. |
| Booking history | participant account, terminal status (optionally one selected status), service appointment order, document ID tie-breaker | **Blocked:** participant-field selection and persisted service-appointment field path are not specified at field level. |
| Discovery by rating | Required `governorateId`; optional `serviceCategoryId` and `nameSearchPrefixes` array membership; `hasReviews DESC`, `averageRating DESC`, document ID tie-breaker | Manifest includes all four optional-filter combinations. Providers without reviews sort last. |
| Discovery by starting price | Required `governorateId`; optional `serviceCategoryId` and `nameSearchPrefixes` array membership; `startingPricePiastres ASC`, document ID tie-breaker | Manifest includes all four optional-filter combinations. |

Firestore appends the document-name ordering for composite indexes when omitted. Query cursors must still use the approved document-snapshot cursor and never offsets. `nameSearchPrefixes` token normalization remains implementation-open; this manifest assumes the approved array-membership lookup and does not define token generation.

## Unresolved evidence

The API and Architecture define logical schedule/history sorting, but not enough persisted field detail to author their composite indexes safely. The corresponding Backend Owners must confirm those field paths before those indexes and production-like Emulator queries can be completed. This is an explicit acceptance limitation, not an index exemption claimed as passed.

## Local Emulator seed

Start the Firestore Emulator using `firebase emulators:start --only firestore --project alkhedma-test`, then run `./backend/tools/seed_firestore_emulator.ps1`. The seed uses deterministic document paths and PATCH requests, so rerunning it updates the same test documents. It contains synthetic Customer and Provider records only.

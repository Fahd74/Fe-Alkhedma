# Cross-Cutting Context — Offline & Sync

**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Status:** Approved design baseline; implementation and verification pending. Logout cache/draft retention policy remains an open Project Owner decision.  
**Canonical sources:** Architecture v1.0.1 EN Sections 13, 21–22; SRS v2.1; MVP Scope Baseline v1.1; Handoff v1.0.1. This context consolidates the approved Offline & Sync execution detail previously maintained in the workbook; Agent execution does not require that spreadsheet sheet.

> Offline is a limited productivity mode, not a second authoritative system. The server remains the source of truth. Local persistence is restricted to encrypted read-only cache and unsent user drafts.

## 1. Purpose and decision boundary

This context defines the shared Flutter-side local persistence, cache freshness, refresh, draft, and conflict behavior used across features.

### Approved architecture

- Cloud Firestore / Flask is authoritative for server business state.
- Flutter uses SQLite through Drift for local persistence.
- The local database is encrypted using SQLCipher; encryption key material is protected with Android Keystore.
- Local storage contains only permitted read models/cache and account-scoped unsent drafts.
- No offline business-command queue, automatic replay, or Last Write Wins policy exists in MVP.
- All business-changing commands pass through Flask and require explicit user submission while online.
- Cache and draft ownership is scoped by authenticated `owner_uid`.

### Not owned here

This context does not own Booking, Negotiation, Clarification, Review, Account, or Provider business rules. It defines how their permitted read data and unsent user inputs behave locally. Each feature still owns its business validation and screen/use-case behavior.

## 2. Local persistence and security

### 2.1 Technology and migration

- Use SQLite via Drift.
- Use explicit schema versioning and deterministic migrations.
- SQLCipher encryption is selected and required; do not ship a plaintext fallback.
- Protect key material through Android Keystore.
- Verify key retrieval, unavailable/invalid key handling, migration behavior, database reopen after process restart, and Android compatibility on supported versions.
- The approved table list is a logical schema baseline, not final SQL DDL. Final column affinity/types, constraints, indexes, unique keys, JSON payload shapes, and migration scripts are implementation work.

### 2.2 Account isolation

Every user-scoped cache row, draft, and draft-media reference must be associated with `owner_uid`.

On logout or account switch:

1. Immediately invalidate the old in-memory/session context.
2. Lock the previous account's local data so it cannot be read or written through the next session.
3. Clear in-memory references/listeners before loading data for the next UID.
4. Ensure every local query and mutation is scoped to the currently authenticated UID.
5. Do not permit cross-account reads, draft display, file access, or accidental upload.

**Open Project Owner decision:** whether encrypted on-disk cache/drafts for the previous account are retained in their isolated namespace or cleared on logout remains unresolved. Do not implement destructive automatic deletion or assume indefinite retention before the decision is approved. Immediate memory/session isolation and `owner_uid` separation are mandatory regardless of the eventual policy.

### 2.3 Secrets that must never be stored locally

Do not persist any of the following in Drift cache/draft tables or draft files:

- Passwords.
- OTP values.
- Firebase ID Tokens or refresh tokens.
- Firebase Admin/service-account credentials.
- FCM server credentials.
- Storage/email provider secrets or other privileged service credentials.

Firebase SDK session storage remains within its SDK/security boundary; it must not be copied into local application tables.

### 2.4 Local media files

Selected draft images are stored in app-private encrypted storage. Drift stores only references and metadata required to manage them; it must not persist a plaintext external file path as a substitute for protected storage.

A draft image remains available after failed submission or app restart. Delete its encrypted file only after confirmed server success for the associated submission or explicit user deletion of the draft.

## 3. What may be cached

The following are the approved logical read-cache categories:

| Data category | Logical local data | TTL / lifecycle |
|---|---|---|
| Discovery search/listings | Provider summaries and query/page ordering. | 15 minutes. |
| Provider details | Provider profile display fields and service/coverage/schedule summary. | 30 minutes. |
| Provider reviews | Published Reviews/replies read model. | 30 minutes. |
| Active Bookings | Previously downloaded Booking read model/snapshot. | 5 minutes. |
| Closed Booking history | Previously downloaded terminal Booking history. | 24 hours. |
| Current account/profile | Current user's role and permitted profile display data. | 30 minutes. |
| Chat history | No offline cache. Read online from the authorized real-time source only. | Not cached. |
| Unsent drafts | Local unsent user input. | No TTL. |
| Draft media | Encrypted local files referenced by a draft. | No TTL while the draft exists. |

### Logical table baseline

Architecture v1.0.1 Section 22 defines these logical local tables:

- `cached_provider_summaries`
- `cached_search_pages`
- `cached_provider_details`
- `cached_provider_reviews`
- `cached_bookings`
- `cached_account_profile`
- `cache_metadata`
- `drafts`
- `draft_media`
- `sync_metadata`

Preserve the approved logical keys and `owner_uid` scoping from Architecture v1.0.1 Section 22. Do not treat this list as completed migrations or invent divergent field/key definitions.

## 4. Cache freshness and refresh behavior

### 4.1 Read path

1. Render a permitted cached snapshot immediately when available.
2. Determine whether the data is absent or its TTL has expired.
3. Mark stale data as stale/loading and request an authorized server refresh.
4. On successful refresh, replace the relevant snapshot and freshness metadata atomically.
5. On failure, retain the last known snapshot, mark it stale, and display the last successful synchronization time.

TTL expiry marks a cache entry stale; it does **not** delete usable cached content. Do not represent stale schedule, status, or other data as live/confirmed state.

### 4.2 Approved automatic refresh triggers

- Connectivity is restored while the app is active/foregrounded.
- App resumes.
- User enters a screen.
- User requests pull-to-refresh.

Only read refreshes are automatic. Deduplicate concurrent refreshes by cache key/scope so multiple triggers do not produce duplicate requests for the same data.

A failed refresh preserves stale content and reports the previous successful sync time. Retry a read on a later approved trigger or through the bounded read-retry behavior; do not create background business commands.

### 4.3 Offline indicator

The interface must show an Offline indicator and the time of the last successful synchronization. Cached data may be stale. Keep stale/last-sync status clear rather than presenting local data as freshly confirmed.

## 5. Draft lifecycle

A Draft represents unsent user input only. It is not a server-side Booking, Offer, Clarification response, Chat message, Review, or profile mutation.

The logical draft record includes account ownership, feature/operation type, optional target resource, payload, base Booking version/snapshot where applicable, state, timestamps, and safe failure information. Exact SQL/JSON shape is finalized during implementation; do not add secret fields.

### 5.1 Create and retain

- Persist drafts locally and scope each by `owner_uid`.
- Drafts have no automatic expiry.
- Preserve them across app restart and process termination.
- Preserve failed submissions.
- Draft images are encrypted and remain linked to their draft.
- A local Chat draft may contain only the unsent typed message; Chat history remains online-only.

### 5.2 Explicit submission only

Submission requires connectivity and an explicit user action:

1. Open the draft.
2. Refresh relevant authoritative state when needed.
3. Revalidate required inputs and any selected media.
4. Show a final review, including material changes to the resource/context.
5. Send the command through Flask using the approved API contract.
6. Wait for a positive server acknowledgement and authoritative resource ID/state.
7. Only after confirmed success, remove the submitted draft and its encrypted local media, then refresh affected caches.

A timeout or missing acknowledgement is not proof of success. Keep the draft and mark the outcome as uncertain until reconciled.

### 5.3 New Booking draft

Before submitting a new Booking draft:

- Require connectivity.
- Refresh the current Provider service, price, coverage/schedule information relevant to the request.
- If critical assumptions changed, show the changes and require the Customer's explicit review/confirmation.
- Submit through Flask only after confirmation.
- Backend revalidates current rules and performs atomic Booking creation with initial offer and appointment.

Never silently submit stale Discovery values.

## 6. Conflict handling and mutation retry

### 6.1 Existing Booking draft

Before submitting an existing-Booking mutation:

1. Fetch the latest authoritative Booking.
2. Compare its current `version` and relevant state with the draft's base version/snapshot.
3. If unchanged and the action is still valid, show the final review.
4. Submit through Flask with the required `expectedVersion` and `Idempotency-Key`.
5. Let the Backend transaction enforce the current version, actor, and state.

### 6.2 HTTP 409 / stale state

When the Backend returns 409:

- Keep the draft; do not delete or overwrite it.
- Fetch the latest authoritative Booking.
- Show changed fields/state and explain why the action may no longer be valid.
- Require the user to edit or explicitly reconfirm a valid retry against the new state.
- If the action is no longer allowed, mark the draft Blocked and permit the user to edit or delete it.
- Do not silently merge local and server values or use Last Write Wins.

### 6.3 Ambiguous timeout

- Keep the original draft and original idempotency key.
- Do not retry in the background.
- Within the server's 24-hour idempotency retention window, an explicit retry uses the same key and same canonical payload.
- After that window, refresh/reconcile server state to determine whether the operation already happened before issuing a new key.
- Do not silently create a new key for the same uncertain mutation.

Read requests may use bounded automatic retries. Business mutations remain manual/explicit.

## 7. Feature-specific Offline boundaries

| Feature | Local behavior |
|---|---|
| Discovery | Cache permitted listing/search read models; stale listings may remain visible with a stale indicator. |
| Provider details and reviews | Cache permitted display data with 30-minute TTL; stale content remains labelled if refresh fails. |
| Booking | Cache previously downloaded Customer/Provider Booking snapshots; offline view is read-only. No status/offer/appointment changes locally. |
| Booking/Clarification forms | May retain unsent drafts; no draft is a submitted Booking or Clarification. |
| Chat | Do not cache Chat history. Retain only an unsent typed message draft. |
| Reviews and Provider reply | May retain unsent local drafts; never display as published until server confirms. |
| Account/profile | Cache current account/profile read model under UID scope; business edits require online Backend validation. |
| Media | Store selected draft images only in encrypted app-private storage; upload begins only after explicit online submission. |

No feature may introduce an offline business-write queue or automatic replay.

## 8. WBS and execution gates

Relevant WBS IDs — verify current Owner, dependencies, deliverables, acceptance criteria, and status in [`TASK_REGISTER.md`](../../TASK_REGISTER.md):

- `FL-OFF-01` — Drift logical schema/migrations and encrypted persistence.
- `FL-OFF-02` — Cache TTL, refresh coordinator, stale-draft conflict flow.
- `INT-OFF-01` — Cross-feature Offline/cache/draft integration.
- `TEST-OFF-01` — TTL, Draft, conflict, retry, and account-isolation test suite.
- `TEST-REG-01` — Android/network regression, including Offline behavior.
- `READY-01` — Offline acceptance evidence is part of the MVP handoff prerequisites.

The Offline Gate requires Drift schema/migrations, SQLCipher/Keystore integration, account isolation, refresh/draft lifecycle, and conflict flow to be implemented and tested before Offline acceptance.

## 9. Required verification scenarios

### Local database and encryption

- Migrations are versioned, deterministic, repeatable, and tested.
- Encrypted database opens after restart.
- Missing/unavailable/wrong key fails safely; no plaintext fallback.
- Draft images remain encrypted in app-private storage.
- Secrets are absent from local tables/files.

### Cache

- Cold start offline with valid cached data.
- TTL boundary for every data class.
- Expired cache is marked stale rather than deleted.
- Failed refresh preserves data and last successful sync.
- Connectivity restoration, app resume, screen entry, and pull-to-refresh refresh stale read data.
- Multiple triggers for the same cache key are deduplicated.
- Active Booking cache never permits a local status mutation.

### Draft and conflict

- Draft survives restart, process termination, and failed submission.
- A draft for one UID is inaccessible after account switch to another UID.
- Draft media is retained after failed/uncertain submission and removed only after confirmed success or explicit deletion.
- Unchanged Booking version allows an explicit valid submit once.
- Changed Booking version returns 409, retains the draft, and displays latest server state for review.
- An action invalidated by a state change is blocked from submission until revised/deleted.
- Timeout after server commit: same-key explicit retry returns original result without duplicate mutation.
- Timeout before server commit: draft remains for explicit retry under the same idempotency contract.
- Reconnection never submits drafts automatically.

## 10. Open decision and implementation status

- **Logout retain-vs-clear:** Open Project Owner decision. Do not choose a destructive cleanup/retention policy; account isolation is mandatory now.
- SQLCipher + Android Keystore: approved design; implementation and Android compatibility verification pending in the baseline.
- Exact Drift SQL types, migrations, indexes/constraints and JSON payload layouts: implementation detail pending.
- Cache eviction/cleanup and detailed Draft state transition implementation: finalize without changing the approved lifecycle.
- Do not claim the Offline Gate passed from this document, a generated schema, or a successful build alone; attach required test evidence and Owner review.

## 11. Change traceability

- **Architecture v1.0.1 EN:** Sections 13, 21, and 22.1–22.6.
- **[`TASK_REGISTER.md`](../../TASK_REGISTER.md):** `FL-OFF-01`, `FL-OFF-02`, `INT-OFF-01`, `TEST-OFF-01`, `TEST-REG-01`, `READY-01` and their current task records.
- **SRS v2.1:** Section 12 (Offline, synchronization, retry, consistency, performance, and compatibility requirements).
- **MVP Scope Baseline v1.1:** BR-18 and Offline scope boundaries.
- **Handoff v1.0.1:** Sections 2, 8–10 and Offline Gate requirements.
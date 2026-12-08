---
name: offline-cache-draft-safety
description: Implements and reviews offline read cache, Drift/SQLCipher persistence, account isolation, draft lifecycle, explicit submission, and conflict behavior for the Home Services Marketplace. Use whenever touching local persistence, cache TTLs, offline screens, drafts, account switching, retries, connectivity, or synchronization.
---

# Offline Cache & Draft Safety

Use this skill whenever a task touches local persistence, Drift/SQLite, SQLCipher, Android Keystore, offline reads, cache freshness, unsent drafts, draft media, connectivity refresh, account switching, retry, synchronization, or version conflicts.

Offline functionality is deliberately limited. It is not a second business system and must never become an offline business-write queue.

## 1. Load authoritative offline context

Read:
- `/AGENTS.md` and `docs/agent/START_HERE.md`.
- `docs/agent/modules/cross-cutting/offline-and-sync.md`.
- `docs/agent/modules/cross-cutting/api-client-and-contracts.md`.
- Relevant feature module contexts and the exact WBS task from `docs/agent/TASK_REGISTER.md`.
- `docs/agent/QUALITY_GATES.md`, `ENGINEERING_STANDARDS.md`, and applicable Architecture v1.0.1 / SRS v2.1 / Scope Baseline v1.1 sections.

Use canonical Architecture v1.0.1 as the technical source. The logical local table list is not a finalized SQL schema.

## 2. Approved offline model

- Flask/Firestore remains authoritative for all business state.
- Flutter uses SQLite through Drift for permitted read-only cache and account-scoped unsent drafts.
- SQLCipher encryption with a key protected by Android Keystore is the selected design. Do not ship a plaintext fallback.
- Every user-scoped cache row, draft, and draft-media reference is scoped by authenticated `owner_uid`.
- Local data must never contain passwords, OTPs, Firebase ID/refresh tokens, Admin/service-account credentials, FCM server credentials, storage/email provider secrets, or other privileged credentials.
- Local persistence does not own or mutate Booking, Negotiation, Clarification, Review, Account, or Provider business state.
- Business-changing commands always go through Flask and require connectivity plus explicit user submission.

## 3. Cache allowlist and freshness

Use these approved logical data classes and TTLs:

| Data class | TTL / policy |
|---|---|
| Discovery listings/search results | 15 minutes |
| Provider details | 30 minutes |
| Provider reviews | 30 minutes |
| Active Bookings | 5 minutes |
| Closed Booking history | 24 hours |
| Current account/profile | 30 minutes |
| Chat history | No offline cache |
| Unsent drafts and draft media | No TTL while the draft exists |

- Cache only approved read models/fields. Do not copy entire Firestore documents or private fields to local storage by default.
- Expired data is marked stale, not automatically discarded.
- If refresh fails, retain the last successful cache and its synchronization metadata.
- Refresh stale data on connectivity restoration while app is active, app resume, screen entry, and pull-to-refresh.
- Deduplicate overlapping refresh triggers for the same cache key.
- A cached Booking view is read-only; never mutate its business status locally.

## 4. Draft lifecycle and explicit submission

- Drafts are scoped by `owner_uid`, survive process restart and failed submission, and have no TTL.
- Draft images live in app-private encrypted storage; the local DB stores references/metadata, not plaintext external file paths.
- A local Chat draft may hold only the unsent typed message; Chat history remains online-only.
- Draft submission requires connectivity and an explicit user action.
- Before submit, refresh relevant authoritative state, revalidate inputs/media, and show a final review where material context changed.
- Send through the approved Flask contract.
- Remove the draft and encrypted media only after confirmed successful server acknowledgement and authoritative resource ID/state.
- On failure or uncertain outcome, retain the draft and any media. A timeout or missing response is not proof that the server operation failed or succeeded.
- Reconnection must never submit drafts automatically.
- Do not create an offline business-command queue, automatic replay, silent resubmit, or Last Write Wins behavior.

## 5. Conflicts and idempotency

- Preserve an idempotency key across an ambiguous explicit retry according to the approved API contract.
- Same key + same canonical payload must replay the original result; same key + different payload must produce the approved conflict.
- For Booking mutations, follow the approved `expectedVersion` contract. A stale version returns 409 `VERSION_CONFLICT`.
- On version conflict, retain the draft/input, fetch and show the latest server state, and require the user to review/reconcile before a new explicit submission.
- Never silently overwrite, automatically merge, or automatically retry an ambiguous mutation.
- An action invalidated by a Booking state change must be blocked until the user revises or deletes the draft.

## 6. Account isolation and unresolved logout policy

On logout/account switch:
1. Immediately invalidate the old in-memory/session context.
2. Lock the previous account's local data from the next session.
3. Clear old in-memory references and listeners before loading data for the next UID.
4. Scope every local query, write, draft-media access, and upload to the current authenticated UID.
5. Prove cross-account reads/writes are denied.

The Project Owner's retain-versus-clear decision for encrypted on-disk cache/drafts after logout remains OPEN. Do not implement destructive automatic deletion or assume indefinite retention. Mandatory immediate in-memory/session isolation and owner_uid separation apply regardless of the future decision.

## 7. Required verification

Select the exact task DoD and Offline Gate requirements. Cover as applicable:
- SQLCipher encryption actually enabled; no plaintext fallback.
- Android Keystore key creation, retrieval, unavailable/invalid key paths, database reopen, migration, and supported Android compatibility.
- Data/draft/media row isolation across two different UIDs.
- Logout/account switch blocks old UID access before next account reads.
- Cache TTL boundaries for every approved class; Chat history is not cached.
- Stale cache remains visible when refresh fails and is marked stale.
- Connectivity restoration/resume/screen-entry/pull refresh and same-key deduplication.
- Draft survives restart, process termination, and failed/uncertain submission.
- Draft media remains encrypted and is deleted only after confirmed success or explicit user deletion.
- No automatic draft submission after reconnect.
- Idempotency same-key replay and different-payload conflict.
- Booking expectedVersion stale conflict preserves input for human review.
- No secrets are stored in local tables/files.

Use test databases, isolated accounts, and deterministic fixtures. Report exact commands, environment/device, exit status, failures/skips, and any physical-device evidence missing.

## 8. Stop and escalate when

- An implementation requires offline business writes, automatic replay, Last Write Wins, chat-history caching, or a TTL that conflicts with the approved model.
- A field/table or migration would persist sensitive data beyond the approved logical model.
- Logout retention behavior needs to be chosen.
- SQLCipher/Keystore compatibility cannot be evidenced on supported Android.
- A required API idempotency/version contract is not frozen or the Offline Gate prerequisite is not passed.

Do not invent a new synchronization policy to make a feature appear offline-capable. Explain the exact blocker.

## 9. Completion report

Report WBS ID/Owner, local tables/cache classes/draft flows affected, encryption and UID-isolation evidence, TTL/refresh behavior, conflict/retry tests, commands and device results, limitations, unresolved logout policy, and gate impact.

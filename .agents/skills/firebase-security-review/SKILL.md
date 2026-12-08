---
name: firebase-security-review
description: Reviews Firebase Authentication, Firestore access, Security Rules, Backend authorization, ownership, and Emulator security evidence for the Home Services Marketplace. Use whenever work touches Firebase, Firestore reads/listeners/rules, identity, permissions, private data, or security gates.
---

# Firebase Security Review

Use this skill whenever a task touches Firebase Authentication, Firestore client access, Security Rules, Backend authorization, private user data, or the Firestore Security Gate.

This is a review and implementation-guidance skill. It does not approve security policy, invent a Firestore allowlist, or replace the Architecture, authorization matrix, SRS, Task Register, or Quality Gates.

## 1. Load authoritative context

Read:
- `/AGENTS.md` and `docs/agent/START_HERE.md`.
- `docs/agent/DOCUMENT_AUTHORITY.md`, `ARCHITECTURE_GUARDRAILS.md`, and relevant sections of `QUALITY_GATES.md`.
- `docs/agent/modules/cross-cutting/firebase-and-security.md`.
- Relevant Backend contexts for Identity & Access, Authentication & OTP, Accounts & Profiles, Booking, Chat, Reviews, and Shared Media as applicable.
- The exact WBS record and dependencies in `docs/agent/TASK_REGISTER.md`.
- Canonical Architecture v1.0.1, SRS v2.1, and MVP Scope Baseline v1.1 sections relevant to the change.

Do not assume that a file listing or draft rule proves that the related gate passed.

## 2. Enforce the trust boundaries

### Flutter client
- Firebase client SDK may handle email/password sign-in and client session/token lifecycle.
- Flutter attaches a current Firebase ID Token to protected Flask requests as `Authorization: Bearer <Firebase ID Token>`.
- Flutter direct Firestore reads/listeners are restricted to the exact approved read-path/query allowlist in the canonical Architecture and accepted security matrix.
- Flutter must not write business state directly to Firestore.
- Never embed Firebase Admin SDK, service-account, FCM server, or other privileged credentials in the app.

### Flask Backend
- Independently verifies every protected Firebase ID Token.
- Resolves UID to the authoritative UserAccount.
- Uses trusted role and account state, not client-supplied role/account identifiers.
- Checks identity, account eligibility, role, resource ownership, Booking participation, relationship, and current business state before privileged operations.
- Does not rely on Firestore Security Rules to protect its own Admin SDK writes; Backend authorization remains mandatory.

### Firestore Rules
- Treat the approved direct-read allowlist as closed.
- A new collection, nested path, field, listener, or query is not authorized merely because an SDK can access it.
- Parent-document permission does not automatically protect nested Booking or Chat documents; verify explicit rule coverage.
- Rules must fail closed. Do not use permissive catch-all rules as a development shortcut.
- Explicitly deny client business-changing writes.

## 3. Project-specific security invariants

- Every account has one fixed role: Customer or Service Provider, with only the matching role-specific profile.
- PendingVerification accounts cannot access protected application resources before email verification succeeds.
- A valid Firebase identity is not equivalent to application authorization.
- Phone number is optional profile data, not an MVP sign-in identifier; do not add phone OTP.
- Customer/Provider private data remains role-, owner-, participant-, and state-protected.
- Booking and Chat access is participant-restricted. Full Booking address is visible only to the relevant Provider for that Booking.
- Phone/email and other private fields must not leak through counterpart DTOs or logs.
- No security workaround may introduce Firebase Blaze, billing, Cloud Functions, or another paid Firebase dependency into the MVP.

## 4. How to review a security change

For each affected resource/operation, identify:
- Authenticated actor and trusted UID.
- Required account state and role.
- Resource owner and/or Booking participant relationship.
- Business-state preconditions.
- Exact permitted fields and query constraints.
- Whether the operation is a permitted direct read, a Flask command, or a protected media flow.
- Positive and negative tests required.

Review both Firestore Rules and Backend authorization separately. Passing one does not replace the other.

## 5. Required verification evidence

Use the exact gate/task criteria in `QUALITY_GATES.md`. At minimum, inspect or run relevant tests for:
- Missing, malformed, expired, or revoked ID Token.
- UID-to-UserAccount resolution and rejection of client-supplied role/account impersonation.
- PendingVerification, wrong role, wrong owner, non-participant, invalid resource relationship, or invalid business state.
- Authorized direct read for exact approved paths/query shapes.
- Denial of unapproved paths and direct client business writes.
- Explicit nested Booking/Chat subcollection rules.
- Private media access denial without valid authorization.
- Secrets absent from Flutter source/build artifacts and Git changes.
- Isolated Firebase Emulator fixtures and repeatable positive/negative tests.

Report the exact commands, environment, exit status, failures/skips, and remaining gaps. Rules compilation alone is not proof that the Security Gate passed.

## 6. Stop and escalate when

- The exact direct-read allowlist or query constraints are unavailable.
- The authorization matrix conflicts with SRS/Architecture or is not approved.
- A proposed change requires new client business writes, a broader data exposure, a role change, a new privileged secret, a billing dependency, or a security-policy exception.
- Emulator evidence or a mandatory predecessor gate is missing.

Do not invent an authorization decision. Identify the precise source/contract and WBS gate needing human review.

## 7. Completion note

Summarize affected resources and trust boundaries, rule/backend changes, positive and negative tests, secret/privacy checks, gate evidence, and unresolved decisions. The Agent may recommend a security gate result; the authorized human reviewer decides acceptance.

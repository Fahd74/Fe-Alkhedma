# Backend Module Context — Accounts & Profiles

**Status:** Available — derived implementation guidance  
**Baseline date:** 08 December 2026  
**Canonical sources:** Architecture v1.0.1 EN; SRS v2.1; MVP Scope Baseline v1.1; Task Board v1.2; Handoff v1.0.1

> This context records the approved conceptual ownership model. It is not a finalized Firestore schema, ERD, API DTO catalogue, or media-storage implementation.

## 1. Purpose and ownership

Accounts & Profiles owns:

- The shared UserAccount application record and its identity/display data.
- The one role-specific profile associated with each account.
- CustomerProfile and its CustomerDefaultAddress Value Object.
- ProviderProfile and its optional profile-specific fields.
- Current-account and permitted profile read/update use cases.

It does **not** own:

- Firebase passwords, sessions, or Firebase ID Token verification.
- OTP issuance, verification, or password-reset challenges.
- ProviderService, ServiceCategory, ProviderCoverage, Governorate, ProviderWorkingSchedule, or WorkingPeriod; these belong to Provider Management.
- Average rating or review count; Reviews & Ratings owns and derives RatingSummary.
- Physical media storage lifecycle; Shared Media owns it.
- Booking-specific address snapshots; Booking owns those transaction-time facts.

## 2. Approved account and profile model

### 2.1 UserAccount — shared account data

UserAccount owns the shared identity and basic account data:

- Internal application account ID.
- Firebase UID linking the application account to Firebase Authentication.
- Full name.
- Email address.
- Optional phone number.
- Profile picture reference/data.
- One immutable application role: Customer or Service Provider.
- Created and updated timestamps.
- The approved account-verification lifecycle state, including PendingVerification.

The exact field names, data types, document path, indexes, and serialization are not frozen. Do not turn this conceptual list into a guessed Firestore document.

**Credential boundary:** Firebase Authentication owns the email/password credential and session identity. Do not store raw passwords, password confirmations, Firebase refresh tokens, OTP values, or service credentials in UserAccount or profile records. The SRS data appendix mentions authentication information at the requirements level; the Firebase/Flask architecture determines the credential boundary. Do not invent a duplicate application password store.

### 2.2 Exactly one role-specific profile

Every account has exactly one fixed role and exactly one matching profile:

| UserAccount role | Required profile | Must not exist |
|---|---|---|
| Customer | CustomerProfile | ProviderProfile |
| Service Provider | ProviderProfile | CustomerProfile |

The role is selected at registration and cannot be changed later. Do not allow profile switching by creating both profiles, and do not infer role from which screen the client opens.

Registration creates the UserAccount and its matching profile in PendingVerification. Access to protected application functionality remains blocked until email verification succeeds. The identity/authorization check is enforced by Identity & Access; Accounts & Profiles owns the data consistency invariant.

## 3. CustomerProfile and default address

CustomerProfile owns the Customer's default address as a **Value Object**, not as an independently managed business Entity.

The CustomerDefaultAddress contains:

| Field | Requirement |
|---|---|
| Governorate | Required |
| City / Area | Required; manually entered by the user |
| Street | Required |
| Building Number | Required |
| Floor / Apartment | Optional |
| Landmark | Optional |

Approved behavior:

- A Customer Default Address is required during Customer registration.
- The Customer may edit or delete it after registration.
- After deletion, the CustomerProfile may have no default address (the address value may be null).
- If no default address exists, provider search requires the Customer to select a Governorate manually.
- City / Area is not a Discovery filter; MVP geographic filtering is by Governorate only.
- A Booking-specific Service Address is separate from CustomerDefaultAddress. Changing the default address must not rewrite an existing Booking address snapshot.

A Value Object is replaced as a whole when its value changes; do not give it an independent lifecycle or identity unless a canonical design change explicitly approves that.

## 4. ProviderProfile

ProviderProfile owns only the profile-specific fields approved for the account profile:

- Optional Bio.
- Optional Years of Experience; it is self-declared and not verified.

Do not place the following in ProviderProfile:

- ProviderService or its starting price/category.
- ProviderCoverage or Governorate coverage.
- ProviderWorkingSchedule or WorkingPeriod.
- Average rating or review count.

Those data belong to Provider Management or Reviews & Ratings, respectively. Provider setup and discoverability rules must load those module contexts and respect their contracts.

## 5. Shared fields, privacy, and editable data

- Full name and profile picture are shared UserAccount data.
- Basic profile-picture upload and replacement are in MVP; advanced image editing is not.
- Profile name and picture are visible only to relevant Customer and Provider users under the applicable access rules.
- Phone number is optional, private, and must never be displayed to other users in Customer/Provider profiles or listing details.
- Registered email is fixed after registration and cannot be changed in the application.
- Other permitted profile details may be updated at any time, subject to field-level ownership and authorization.
- Do not return internal Firebase identifiers, private phone numbers, or private address data in a public/provider discovery projection.

The Shared Media module owns the physical image/file lifecycle and signed access. Accounts & Profiles decides which account/profile field references the picture and who may update it; it does not bypass Media authorization.

## 6. Account/profile use cases and boundaries

The current-account/profile capability is expected to support authenticated reads and permitted profile updates. The exact API routes, DTOs, validation catalogue, and response projections remain open until SH-API-01 freezes the contract.

Before implementing an update:

1. Resolve the caller through Identity & Access.
2. Load the authoritative UserAccount and exactly one matching role profile.
3. Confirm the caller may update the specified fields.
4. Reject role changes and registered-email changes.
5. Validate CustomerDefaultAddress as a complete value when supplied; support the approved deletion behavior.
6. Route picture upload/reference handling through the Shared Media contract.
7. Persist only the owning Account/Profile data. Do not mutate Booking snapshots, Provider Management entities, or rating summaries as a side effect.
8. Return only the fields permitted for the caller under the API/security contract.

No generic profile-update operation should permit callers to write fields owned by another module.

## 7. Security and data exposure

- A UserAccount/Profile read requires a valid Firebase identity and an authorized application account context.
- A user may read and update their own account/profile fields only as allowed by the approved access matrix.
- Other users may receive only the appropriate display projection; full name and profile picture are visible to relevant users, while phone number remains private.
- Full booking address access is limited to the relevant Provider for that Booking under Booking/participant rules; it is not a general CustomerProfile read.
- Do not let a client write UserAccount role, Firebase UID, verification state, internal identifiers, or server-controlled timestamps.
- Do not expose privileged Firebase credentials or OTP/authentication secrets through account/profile DTOs or Firestore reads.
- Firestore direct reads remain subject to the explicit allowlist and Security Rules gate. Business-changing account/profile commands go through Flask.

## 8. Excluded or separate lifecycle behavior

- There is no Admin role/dashboard in the MVP.
- There is no provider verification/approval workflow before a Provider can appear.
- Account deletion and related anonymization/retention workflows are outside MVP scope. Do not implement an account-deletion endpoint or cleanup policy based only on a future Production requirement.
- No unsupported role conversion, email change, or phone OTP flow should be added.
- The logout on-disk cache/draft retain-versus-clear choice belongs to the separate Offline open decision; this module must not settle it. Immediate session isolation and owner_uid scoping remain mandatory.

## 9. Contracts and persistence status

**Approved concept:** UserAccount plus exactly one role-specific profile; CustomerDefaultAddress is a Value Object owned by CustomerProfile; ProviderProfile owns Bio and Years of Experience.

**Open / not frozen:**

- Physical Firestore documents/collections, field names, optional/null representation, indexes, and migration approach.
- Exact profile read/update endpoint list and DTO projections.
- Field-level authorization matrix and direct-read Rules/query constraints.
- Profile picture asset-reference schema and exact Media upload/cleanup integration.
- Firebase UID ↔ UserAccount synchronization, duplicate/retry handling, and account-creation recovery details.
- Whether any derived/cached profile projection is materialized beyond the approved read needs.

Do not invent an ERD, field types, collection paths, HTTP methods, endpoint URLs, or DTOs. Track these through SH-DB-01, SH-API-01, SH-SEC-01, and the relevant module contracts.

## 10. Dependencies and adjacent contexts

- **Authentication & OTP:** orchestrates registration, verification and password reset.
- **Identity & Access:** validates the request identity, account state, and authorization.
- **Provider Management:** owns provider service, category, price, coverage, governorates, and working schedule.
- **Reviews & Ratings:** owns review data and RatingSummary.
- **Shared Media:** owns image assets, private storage lifecycle and signed access.
- **Booking:** owns the immutable booking-specific Service Address snapshot.
- **Flutter Customer Profile / Provider Setup:** renders permitted editable fields, but cannot bypass Backend authorization.
- **Offline & Sync:** may cache the approved account/profile read model; credentials and OTP secrets are never stored in the local cache/drafts.

## 11. WBS and verification map

Relevant Task Board items:

- BE-AUTH-01 — registration/verification and Firebase identity coordination prerequisite.
- BE-ACCOUNT-01 — current-account/profile read and permitted profile-update capability.
- BE-PROV-01 — Provider Management owns service, coverage, and schedule operations.
- SH-DB-01 — Firestore data/index/fixture foundation.
- SH-API-01 — API DTO and validation contract.
- SH-SEC-01 and TEST-SEC-01 — Rules, privacy, ownership, role, and authorization evidence.
- INT-AUTH-01 and INT-PROV-01 — integrated account/onboarding journeys.

Use the current Task Board for the single human Owner, dependencies, deliverables, acceptance criteria, and status. This file does not claim any task is complete or any gate has passed.

## 12. Source traceability

- Architecture v1.0.1 EN: Sections 7, 8.1, 9.1, 12, 14, 17, and Section 18 data/access mapping.
- SRS v2.1: Sections 3.1–3.4; FR-AUTH-001–FR-AUTH-010; FR-PROF-001–FR-PROF-009; Appendix D and Appendix E.
- MVP Scope Baseline v1.1: Sections 2–3.
- Task Board v1.2: BE-AUTH-01, BE-ACCOUNT-01, BE-PROV-01, SH-DB-01, SH-API-01, SH-SEC-01, TEST-SEC-01, INT-AUTH-01, INT-PROV-01.
- Handoff v1.0.1: API contract, Firestore Rules, and integration gate status.

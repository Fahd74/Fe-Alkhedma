# Flutter Feature Context — Customer Profile

**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Status:** Derived implementation context; Customer account/profile behavior is approved in SRS v2.1 and the conceptual Domain direction is approved. Detailed DTO/field schema and standalone Flutter task allocation are not separately frozen.  
**Canonical sources:** SRS v2.1 Sections 3.3–3.4, 5.1 and Appendix E; Architecture v1.0.1 EN Sections 8–12, 18–19 and 22; Task Board v1.2; Backend Accounts & Profiles and cross-cutting API, Media, Security, Design System and Offline contexts.

> This context describes Customer-facing profile behavior. UserAccount and CustomerProfile are conceptual Domain boundaries; do not treat this document as a final Firestore schema, DTO catalogue or new WBS assignment.

## 1. Purpose and boundary

This feature describes the Customer's own account/profile presentation and permitted profile editing, including the Customer Default Address.

It consumes the shared Authentication/Identity session, Accounts API, Shared Media flow, approved Design System, and shared Offline behavior.

It does not own:

- Firebase identity, account role/status or authorization.
- Provider-only profile fields, service, coverage or working schedule.
- Booking lifecycle or the address snapshot stored on an individual Booking.
- Physical media lifecycle, storage authorization or signed URL policy.
- Discovery geographic filtering or location services.

Backend Accounts & Profiles owns authoritative account/profile reads and writes. Shared Media owns the physical media lifecycle. Booking owns the service-address snapshot for each Booking.

## 2. Approved conceptual model

### 2.1 UserAccount — shared identity

The approved conceptual direction is one shared UserAccount for the account identity and common/basic data, including:

- Profile picture reference.
- Name.
- Other approved shared/basic account data.

The registered email is fixed after registration and is not an editable profile field in the MVP. Optional phone data is private from other users and is not used for sign-in or OTP.

### 2.2 CustomerProfile — Customer-specific data

CustomerProfile contains Customer-only profile data. The Customer Default Address belongs to CustomerProfile as a Value Object.

The address is a bounded value object rather than an independently identified entity. It does not receive an independent lifecycle/identity merely because its fields are edited.

### 2.3 Role boundary

Each account has exactly one fixed role and only the matching role-specific profile:

- Customer account → CustomerProfile.
- Service Provider account → ProviderProfile.

Do not put Provider bio or yearsOfExperience into CustomerProfile. Do not create a CustomerProfile for a Provider or permit role conversion.

This is an approved starting Domain model, not a final Firestore document/field schema.

## 3. Approved Customer behavior

### 3.1 Profile picture and account details

- Support basic profile-picture upload and replacement.
- No advanced image editing tools are included.
- The Customer may edit permitted profile details at any time.
- The registered email address remains fixed and is not changeable through the app.
- Profile name and picture are shown only to relevant users according to role and Booking access rules.

Do not impose the superseded three-month profile-edit restriction.

### 3.2 Customer Default Address

A Default Address is mandatory during Customer registration.

| Field | Requirement |
|---|---|
| Governorate | Required; selected from the approved governorate list. |
| City / Area | Required; manually entered. |
| Street | Required. |
| Building Number | Required. |
| Floor / Apartment | Optional. |
| Landmark | Optional. |

After registration, the Customer may edit or delete the Default Address. Deleting it means the Customer no longer has a current Default Address; do not silently fabricate a replacement or keep showing a deleted value as current.

If no Default Address exists, Provider search must require the Customer to select a governorate manually. If an address exists, its governorate may be preselected and can be changed manually for search.

No maps, GPS, navigation or automatic precise-location detection is part of this feature. City/Area is manually entered and is not a Provider search/filter criterion; Provider search filtering remains governorate-only.

### 3.3 Booking-specific Service Address

A Customer may choose a service address for an individual Booking that differs from the account Default Address.

- The Booking-specific address belongs to the Booking request/snapshot, not to the Customer Default Address.
- Using a different address for one Booking must not replace the account Default Address.
- Changing or deleting the Default Address later must not rewrite previously created Booking address snapshots.
- The Booking Domain owns snapshot creation, validation and later immutability rules. Do not implement Booking address persistence inside the Customer Profile feature.

## 4. Privacy and display boundaries

- Customer name and profile picture are exposed to the Provider only when permitted by the relevant Booking relationship.
- Do not expose Customer email address, phone number or other private account fields to unrelated users.
- The optional phone number remains private from other users.
- Booking address and other private Booking data remain available only to authorized Booking participants.
- Do not accept arbitrary Account IDs from the client for identity lookup. Follow the approved Booking-ID-based display-data hydration/authorization boundary where applicable.
- A profile screen displaying the signed-in user's own account does not grant permission to display the same fields to other accounts.

The exact field-level response shape and exposure matrix must match the Backend/API/security contracts; do not infer public visibility from the fact that a field exists in UserAccount.

## 5. API and persistence boundaries

### 5.1 Initial Accounts API inventory

Architecture v1.0.1 Section 19.3 records the following initial /api/v1 paths:

| Method | Path | Purpose |
|---|---|---|
| GET | /accounts/me | Read current account and shared account fields. |
| PATCH | /accounts/me | Update permitted shared account fields. |
| GET | /accounts/me/profile | Read the current role-specific profile. |
| PATCH | /accounts/me/profile | Update permitted role-specific profile fields. |

These routes are an initial inventory, not a completed DTO contract. Exact JSON field names, null/omission semantics, validation limits, errors and concurrency behavior remain subject to SH-API-01 and the Backend Accounts module.

### 5.2 Write path

- Customer profile changes go through Flask.
- Flutter must not directly write UserAccount or CustomerProfile business data to Firestore.
- Flutter direct Firestore access remains restricted to explicitly approved reads/listeners protected by executable Security Rules.
- Backend authenticates the caller, resolves the authoritative UID/role and checks ownership/field permissions.
- Do not allow the client to change role or registered email through a generic profile patch.
- Map server validation and authorization errors to typed UI states; do not optimistically represent a profile update as saved before server confirmation.

### 5.3 Profile picture media

Use the Shared Media pipeline; do not create a separate profile-image storage system.

- Profile pictures follow the approved source image constraints: JPG/JPEG/PNG/WEBP and maximum 5 MB before compression.
- Flutter performs the approved compression handoff.
- Backend authorizes/validates MediaAsset metadata and controls signed access.
- The exact compression parameters, media paths, URL TTL/renewal and storage provider PoC remain governed by the Shared Media context.
- Supabase Storage Free is the approved direction/candidate but free-tier, privacy and operational proof remain unverified.
- Do not make the profile picture public by exposing a raw storage path or permanent public URL.

## 6. Flutter UI and state guidance

Implement the existing Figma screens and approved Design System components. This context does not authorize a visual redesign or extra profile feature.

The profile flow should clearly distinguish:

- Initial loading and profile data available.
- Empty/missing Default Address.
- Editing account details.
- Editing the Default Address.
- Deleting the Default Address with a clear confirmation.
- Selecting or replacing profile picture.
- Uploading/validating media and recoverable failure.
- Saving/submitting profile changes.
- Server validation/authorization failure.
- Offline or stale profile data.
- Successful server-confirmed update.

Use Bloc/Cubit and feature repository/Use Case boundaries consistent with SH-FL-01. Use shared fields, buttons, dialogs, loading/error components and Arabic RTL semantics from SH-DS-01.

Do not show a phone number to other users. Do not expose an email-change action. Keep address edit/delete distinct from changing the address for one Booking.

## 7. Offline behavior

Follow the shared Offline & Sync context:

- The current account/profile read model may be cached with a 30-minute TTL.
- Cache is account-scoped by owner_uid and is read-only.
- Expiry marks the profile snapshot stale; it does not make local edits authoritative.
- If a refresh fails, retain the last cached profile with a stale/last-sync indicator.
- A Customer may prepare an unsent local profile-edit draft only within the general Draft rules; it is not a saved server profile.
- Profile mutations require connectivity and explicit user submission to Flask.
- Keep a draft after a failed/uncertain submission. Remove it only after a positive server acknowledgement or explicit user deletion.
- No background profile mutation queue, automatic replay or Last Write Wins.
- On account switch, old-account cache/draft data must immediately be isolated by owner_uid. Logout retain-vs-clear disk behavior remains an open Project Owner decision; do not introduce destructive cleanup or assume indefinite retention.

Do not cache private profile data under a shared/global key or allow it to appear in another signed-in account's session.

## 8. Testing requirements

### Account/profile behavior

- Shared name/picture fields read and update through UserAccount paths.
- Customer Default Address is required during registration.
- Required and optional address fields validate correctly.
- Customer can edit and delete the Default Address after registration.
- Search prompts for manual governorate selection when no Default Address exists.
- Editing a Booking-specific Service Address does not change the Default Address.
- Changing/deleting the Default Address does not mutate existing Booking snapshots.
- Registered email remains fixed; optional phone remains private and is not used for sign-in/OTP.
- Role-specific API responses never expose Provider-only fields to CustomerProfile or allow role mutation.

### Security and media

- A Customer can update only their own UserAccount/CustomerProfile.
- Direct client Firestore business writes are denied.
- Another account cannot read private phone/email/address fields.
- Profile media upload enforces source constraints, authorization, stored-object validation and signed-access behavior.
- Failed upload/update does not result in a false saved state.

### UI, state and Offline

- Loading, empty/missing-address, populated, validation, deletion-confirmation, failure and success states.
- Arabic RTL and accessibility labels.
- 30-minute cache TTL, stale fallback, account isolation and last-sync display.
- Offline edits remain drafts; reconnection alone never submits them.
- Failed/uncertain profile mutation preserves the draft until explicit reconciliation.

## 9. Related WBS and allocation caveat

Relevant existing WBS IDs — verify current Task Board v1.2 for Owners, dependencies and acceptance criteria:

- SH-FL-01 — Flutter application foundation.
- SH-API-02 — Flutter API client and integration layer.
- SH-DS-01 — Design System implementation from completed Figma.
- BE-ACCOUNT-01 — UserAccount and role-specific profile APIs.
- FL-AUTH-01 — Authentication/onboarding UI, including Customer registration inputs.
- INT-AUTH-01 — Authentication and account journey integration.
- FL-OFF-01 / FL-OFF-02 / INT-OFF-01 — Shared local persistence, cache/draft behavior and integration.
- TEST-SEC-01 / TEST-REG-01 — Security and Android/regression evidence.
- Relevant Shared Media capability/integration tasks — profile picture upload and authorized media access.

**Task Board allocation caveat:** Task Board v1.2 has no separate Flutter Customer Profile WBS ID such as FL-CUST-01. This document does not invent one, create a new Owner assignment, or expand an existing task's scope. The current board explicitly covers Backend account/profile APIs and Customer registration inputs; standalone post-registration Customer Profile screen ownership/acceptance is not independently separated. Resolve any work that exceeds the currently assigned tasks through the Project Owner and Task Board change process rather than silently attributing it to FL-AUTH-01 or another task.

## 10. Open implementation items

- Complete Accounts API DTOs, field schemas, validation rules, null/omission behavior and error responses through SH-API-01.
- Confirm field-level privacy and display-safe projection rules with the Backend Accounts and Identity/Security contexts.
- Confirm exact profile-picture media purpose/path and signed access policy with the Shared Media contract.
- Detailed Firestore field catalogue, indexes and Security Rules validation remain implementation gates.
- Exact Drift schema/draft payload and logout retain-vs-clear behavior must follow the shared Offline decisions.
- Check the Figma screens and Task Board allocation before adding any standalone screen or new workflow.

Do not claim the Customer Profile feature is complete because the conceptual model or this context is documented. Require the relevant assigned implementation, API, security, widget and integration evidence.

## 11. Change traceability

- **SRS v2.1:** Sections 3.3–3.4, 5.1 and Appendix E FR-PROF-001 through FR-PROF-007.
- **Architecture v1.0.1 EN:** Sections 8–12, 18.5, 18.7, 19.3–19.6 and 22.
- **Task Board v1.2:** SH-FL-01, SH-API-02, SH-DS-01, BE-ACCOUNT-01, FL-AUTH-01, INT-AUTH-01, FL-OFF-01, FL-OFF-02, INT-OFF-01, TEST-SEC-01 and TEST-REG-01; no dedicated Customer Profile Flutter WBS row is present.
- **Related contexts:** Backend Accounts & Profiles; Backend Identity & Access; Backend Shared Media; cross-cutting API Client & Contracts; Firebase & Security; Media & Storage; Offline & Sync; Design System & Localization.

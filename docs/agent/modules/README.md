# Home Services Marketplace — Module Context Index

**Status:** Approved / Active  
**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Purpose:** Help each team member and AI Agent load only the module-specific context needed for an assigned WBS task.

> This is an index and authoring standard, not a replacement for the Architecture or `TASK_REGISTER.md`. Module context files are derived navigation/implementation guides. They cannot create requirements, reassign ownership, freeze contracts, or override canonical documents.

## 1. How to use module context

Every Agent starts with the shared project context:

1. `/AGENTS.md`
2. `docs/agent/START_HERE.md`
3. `docs/agent/DOCUMENT_AUTHORITY.md`
4. `docs/agent/PROJECT_CONTEXT.md` when a product/system overview is useful.
5. `docs/agent/ARCHITECTURE_GUARDRAILS.md` and `docs/agent/ENGINEERING_STANDARDS.md` for implementation.
6. `docs/agent/EXECUTION_WORKFLOW.md` for task execution, handoff, and reporting.

Then load:
- The relevant Backend module context.
- The matching Flutter feature context if the task changes the mobile app.
- Any cross-cutting context that is directly affected (API, Firebase/security, Media, Offline, design system, testing).
- The exact WBS record from `../TASK_REGISTER.md`; the execution workflow combines it with relevant governance, quality-gate and module references to create a temporary task brief.

Do **not** load every module file by default. Use the task's WBS scope and dependency graph to determine which contexts are necessary. A cross-module task may require more than one module context and the applicable cross-cutting contracts.

## 2. Backend module contexts

The module names and ownership below follow Architecture v1.0.1 Sections 7–10. All ten Backend contexts are present and linked below.

| Context file | Backend module ownership | Load when |
|---|---|---|
| [backend/authentication-and-otp.md](backend/authentication-and-otp.md) | Email verification and password-reset OTP lifecycle; Firebase Auth coordination. | Registration, verification, sign-in coordination, password reset, OTP delivery/rate limits. |
| [backend/identity-and-access.md](backend/identity-and-access.md) | Firebase ID-token verification, application identity, role/account-state checks and authorization. | Protected API authentication, ownership/participant checks, authorization matrix, Security Rules integration. |
| [backend/accounts-and-profiles.md](backend/accounts-and-profiles.md) | UserAccount, CustomerProfile, ProviderProfile, shared identity and Customer default address. | Account/profile reads and edits, role/profile creation, default-address behavior, identity display. |
| [backend/provider-management.md](backend/provider-management.md) | ProviderService, fixed catalogue, ProviderCoverage, Governorate, ProviderWorkingSchedule and WorkingPeriod. | Provider setup, one-service replacement, Starting Price, governorate coverage and working hours. |
| [backend/discovery.md](backend/discovery.md) | Read-only provider/service queries, search, governorate filtering, sorting and pagination. | Search/listing/provider details and Discovery read models. |
| [backend/booking.md](backend/booking.md) | Booking Aggregate Root, request snapshots, PriceOffer negotiation, AppointmentProposal, ClarificationRequest, cancellation, lifecycle and history. Negotiation/Clarification are within Booking. | Booking creation, edit locks, price/appointment agreement, clarification, rescheduling, cancellation, status transitions and concurrency. |
| [backend/chat.md](backend/chat.md) | BookingChat and immutable text messages; eligibility comes from Booking. | Accepted-only chat, participant read access, message creation and read-only closure behavior. |
| [backend/reviews-and-ratings.md](backend/reviews-and-ratings.md) | Review, ProviderReply, completion eligibility and Review-owned RatingSummary. | Review/reply publication, immutable review data, rating summary updates and Discovery consumption. |
| [backend/notifications.md](backend/notifications.md) | DeviceRegistration, direct post-commit FCM attempts, technical send-outcome logs and invalid-token handling. | Device tokens, business-event push, send failure, token deactivation and permission contract. |
| [backend/shared-media.md](backend/shared-media.md) | MediaAsset metadata, storage abstraction, physical file lifecycle and access integration. | Upload sessions, signed URLs, ownership/access, cleanup, storage provider or media validation. |

**Important ownership rules:**
- Booking alone changes Booking lifecycle state. Do not split Price Negotiation or Clarification into independent lifecycle-owning modules.
- Discovery is read-only.
- Reviews & Ratings alone owns rating summaries.
- Shared Media owns physical file lifecycle; each consuming domain owns its attachment eligibility, count, and edit/retention rules.
- Notifications is responsible for sending only; it does not own general notification center/history or scheduling logic.

## 3. Flutter feature contexts

Flutter feature names follow Architecture v1.0.1 Section 5.2. They are UI/application features, not replacements for Backend Domain ownership. All eight Flutter feature contexts listed below are now available.

| Context file | Feature area | Load when |
|---|---|---|
| [flutter/authentication-and-onboarding.md](flutter/authentication-and-onboarding.md) | Registration, email OTP verification, sign-in and password reset. | Authentication screens, session state, account onboarding and OTP UI. |
| [flutter/customer-profile.md](flutter/customer-profile.md) | Customer profile and default address. | Customer account/profile editing, address forms, account details. |
| [flutter/provider-setup.md](flutter/provider-setup.md) | Provider profile setup, service, coverage, working schedule. | Provider onboarding/setup and management screens. |
| [flutter/discovery.md](flutter/discovery.md) | Categories, search, governorate filter, sorting, Provider details. | Search/listing/detail UI, cursor pagination and Provider review display. |
| [flutter/booking-and-negotiation.md](flutter/booking-and-negotiation.md) | Booking request, offers, appointment proposals, clarification, lifecycle, active/history/schedule views. | Booking forms, negotiation UI/state, clarification and execution status screens. |
| [flutter/booking-chat.md](flutter/booking-chat.md) | Booking-specific text chat. | Accepted-only chat, participant messaging, closed-booking read-only behavior. |
| [flutter/reviews.md](flutter/reviews.md) | Customer review form and Provider reply. | Review eligibility/publishing, immutable review display and replies. |
| [flutter/notifications.md](flutter/notifications.md) | Post-login permission UX, device-token registration and push receipt/navigation. | FCM client registration, permission states and notification handling. |

## 4. Cross-cutting contexts

Load these when a task crosses several features or changes a shared integration. These contexts do not own the business rules of consuming Domains. All six cross-cutting contexts listed below are now present.

| Context file | Shared capability | Load when |
|---|---|---|
| [cross-cutting/api-client-and-contracts.md](cross-cutting/api-client-and-contracts.md) | API client, token attachment, common envelopes, errors, pagination, Idempotency-Key and expectedVersion. | Flutter/Backend contract, networking, retries, error mapping or OpenAPI changes. |
| [cross-cutting/firebase-and-security.md](cross-cutting/firebase-and-security.md) | Firebase Auth, Firestore permitted reads, Rules, Emulator and Backend authorization. | Identity, direct Firestore access, Security Rules, private data or token validation. |
| [cross-cutting/media-and-storage.md](cross-cutting/media-and-storage.md) | Flutter compression, Backend validation, MediaAsset, signed URLs and Supabase Storage. | Profile/Booking/Clarification images, storage permissions or file lifecycle. |
| [cross-cutting/offline-and-sync.md](cross-cutting/offline-and-sync.md) | Drift, SQLCipher, Android Keystore, cache TTL/refresh, drafts, owner_uid isolation and 409 conflict review. | Any local persistence, offline screen, draft, account switch, synchronization or mutation retry behavior. |
| [cross-cutting/design-system-and-localization.md](cross-cutting/design-system-and-localization.md) | Figma implementation, tokens, reusable UI, Arabic RTL and localization. | Shared widgets, theme, layouts, localization, accessibility or design-system changes. |
| [cross-cutting/testing-and-observability.md](cross-cutting/testing-and-observability.md) | Test pyramid, logs, error evidence, test environment and quality-gate outputs. | Shared test infrastructure, E2E, performance, logging or cross-module QA. |

## 5. WBS and Owner lookup

- Task identity, single human Owner, dependencies, deliverables, acceptance criteria, Definition of Done, start gate and status belong to the `TASK_REGISTER.md`.
- Never copy a WBS assignment or Owner into this index as an alternative source of truth.
- A module may be touched by multiple WBS tasks with different Owners. The Agent must identify the task's actual Owner from the `TASK_REGISTER.md` every time.
- A single WBS task may require multiple module contexts. Loading a module file does not authorize work outside the assigned task.

## 6. Task execution context — assembled on demand

The framework does **not** maintain a separate context file for every WBS task. Instead, the Agent assembles a short-lived execution brief when a task is selected.

For each assigned WBS item:

1. Read its exact row in the `TASK_REGISTER.md`. Extract the WBS ID, task title, single human Owner, dependencies, deliverables, acceptance criteria, Definition of Done, start gate, and status. Treat target dates as planning information, not completion evidence.
2. Consult only relevant Markdown references: `GOVERNANCE.md` for shared rules/milestones; `QUALITY_GATES.md` for gate evidence; `CODEX_PLAYBOOK.md` for Codex assistance; the Offline & Sync cross-cutting context for cache/draft/conflict behavior; and API/capability module contexts as applicable.
3. Use the module index to select only the Backend, Flutter, and cross-cutting contexts required by that task.
4. Consult the relevant SRS, MVP Scope Baseline, Architecture, Open Decisions, Engineering Standards, and Quality Gates sections.
5. Assemble a concise execution brief in the current prompt/session containing:
   - Task objective and exact WBS identity / human Owner.
   - Deliverable, acceptance criteria, and Definition of Done.
   - In-scope and out-of-scope boundaries.
   - Dependencies and mandatory gates, with evidence status.
   - Relevant Domain/module ownership and technical constraints.
   - Relevant open decisions, unverified integrations, and blockers.
   - Files/areas to inspect, implementation approach, tests, and evidence to produce.

The brief is a temporary working aid. Do not create one Markdown file per WBS task, duplicate `TASK_REGISTER.md` in another tracker, or treat the generated brief as a new source of truth.

**Authority remains separated:**
- `TASK_REGISTER.md`: what task exists, who owns it, its dependencies, deliverables, acceptance, and planning status/date.
- SRS and Scope Baseline: required product behavior and MVP boundaries.
- Architecture: approved technical/domain/security design and its maturity/open items.
- Module contexts and shared Agent guidance: reusable knowledge and engineering guardrails.
- Runtime execution brief: a concise assembly of the above for the selected task only.

If a required `TASK_REGISTER.md` record, dependency, source section, contract, or approval is unavailable or conflicting, report the exact gap; do not fill it with an assumption. Rebuild the brief when the task assignment, `TASK_REGISTER.md`, approved sources, or dependency evidence changes.

## 7. Required structure for each module context

Every future module/feature context should use this structure. Omit sections that genuinely do not apply rather than filling them with assumptions.

1. **Document control:** title, version, date, status, source versions.
2. **Purpose and boundary:** what the module/feature owns and explicit non-goals.
3. **Responsibilities:** core use cases and data it owns/consumes.
4. **Domain model:** Entities, Value Objects, Aggregate Root, read models and invariants where approved.
5. **MVP behavior:** concise requirements with exact SRS/Scope Baseline section references.
6. **Contracts:** API/DTO/read path/events only when frozen; clearly label open contracts.
7. **Persistence:** approved collection/schema/query mapping only; distinguish conceptual design from finalized implementation.
8. **Security/privacy:** actor, role, participant, ownership, account-state, media and data-isolation rules.
9. **Dependencies/integration:** upstream contracts, downstream consumers and transaction boundaries.
10. **Flutter notes:** relevant screens, Bloc/Cubit states, repositories and shared components if applicable.
11. **Testing:** positive, negative, edge, conflict, failure, emulator and physical-device scenarios relevant to the module.
12. **WBS map:** relevant task IDs only; do not duplicate Owner, status or target dates.
13. **Open items:** explicit open decisions, unverified PoCs, missing contracts and required human decision.
14. **Change traceability:** canonical source/version/sections used.

## 8. Authoring and maintenance rules

- Use the canonical module/domain name from Architecture v1.0.1; do not invent a new owner boundary.
- Keep a module context focused and concise. Link to the SRS/Architecture/`TASK_REGISTER.md` instead of copying large sections.
- Distinguish **Approved**, **Open**, **Candidate**, **Implementation Pending**, **Not Verified**, and **Not Tested**.
- If an API/data/security detail is not frozen, label it open; do not present a guessed schema or DTO as approved.
- Do not embed secrets, real user data, or private test credentials.
- Do not duplicate a task's full acceptance criteria or Owner allocation; link to the `TASK_REGISTER.md` record.
- Update a module context only when a relevant canonical source changes or new evidence is accepted.
- If there is a conflict, follow [DOCUMENT_AUTHORITY.md](../DOCUMENT_AUTHORITY.md) and stop the affected work until resolved.
- Shared module contexts must be identical for all team members; team-specific task prompts belong in `tasks/` or `team/` only where useful.

## 9. Suggested file creation sequence

Create contexts in dependency/value order, not alphabetically:

1. **Available:** Authentication & OTP; Identity & Access; Accounts & Profiles.
2. **Available:** Provider Management.
3. **Available:** Discovery.
4. **Available:** Booking (including negotiation and clarification).
5. **Available:** Chat; Shared Media; Notifications.
6. **Available:** Reviews & Ratings.
7. **Available:** Cross-cutting API Client & Contracts; Firebase & Security.
8. **Available:** Offline & Sync; Media & Storage; Design System & Localization.
9. **Available:** Cross-cutting Testing & Observability.
10. **Available:** Flutter Authentication & Onboarding; Customer Profile; Provider Setup; Discovery; Booking & Negotiation.
11. **Available:** all eight Flutter feature contexts are present and linked above.

No Flutter feature context remains in the planned list; the Agent must still follow `TASK_REGISTER.md` ownership, dependencies and implementation gates. Task execution context is assembled on demand as described in Section 6; it is not a separate file layer.

This is a documentation order only. Actual implementation start order is controlled by `TASK_REGISTER.md` dependencies and `GOVERNANCE.md` gates, not this list.

## 10. Source references

- Architecture v1.0.1 EN: Sections 5, 7–10 and Appendices.
- SRS v2.1: product behavior and requirements by feature.
- MVP Scope Baseline v1.1: included/deferred/excluded scope.
- [`../TASK_REGISTER.md`](../TASK_REGISTER.md): WBS, Owner, dependencies, deliverables and acceptance criteria.
- [`../GOVERNANCE.md`](../GOVERNANCE.md): shared governance and delivery milestones.
- [`../CODEX_PLAYBOOK.md`](../CODEX_PLAYBOOK.md): Codex test/review usage.
- `cross-cutting/offline-and-sync.md`: Offline implementation guidance.
- Handoff v1.0.1: gate, review and execution rules.
- Read [START_HERE.md](../START_HERE.md), [PROJECT_CONTEXT.md](../PROJECT_CONTEXT.md), and [ARCHITECTURE_GUARDRAILS.md](../ARCHITECTURE_GUARDRAILS.md) before drafting a module context.

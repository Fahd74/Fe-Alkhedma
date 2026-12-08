# Backend Module Context — Provider Management

**Status:** Available — derived implementation guidance  
**Baseline date:** 08 December 2026  
**Canonical sources:** Architecture v1.0.1 EN; SRS v2.1; MVP Scope Baseline v1.1; Task Board v1.2; Handoff v1.0.1

> This context records the approved Domain ownership and behavior. The logical Firestore mapping is approved where cited; remaining field-level schema, indexes, Rules, API contracts, and operational implementation still require their stated validation.

## 1. Purpose and ownership

Provider Management owns the Provider's service offering and operating footprint:

- **ProviderService:** the Provider's single active service listing, fixed service category, and Starting Price.
- **ServiceCategory:** the canonical fixed catalogue as static reference data.
- **ProviderCoverage:** the Provider-to-Governorate coverage relationship.
- **Governorate:** canonical static reference data.
- **ProviderWorkingSchedule:** the recurring weekly schedule.
- **WorkingPeriod:** the schedule's time-period Value Object.

It does **not** own:

- **UserAccount** or **ProviderProfile** identity/profile lifecycle. Accounts & Profiles owns the ProviderProfile fields such as Bio and Years of Experience.
- Discovery queries or card projections as a business Domain. Discovery is read-only and consumes Provider Management data.
- Booking-time snapshots, appointment eligibility decisions, or Booking lifecycle. Booking revalidates current Provider Management data and owns its own rules.
- Physical profile-picture/file lifecycle. Shared Media owns asset storage and access.
- Provider RatingSummary. Reviews & Ratings owns it.

### 1.1 Task Board coordination note — ProviderProfile update

The Architecture assigns ProviderProfile to Accounts & Profiles, while Task Board item BE-PROV-01 lists ProviderProfile updates among its deliverables; BE-ACCOUNT-01 also covers permitted profile updates. Preserve the Architecture's Domain ownership: Bio and Years of Experience remain Accounts & Profiles data. Do not create duplicate ProviderProfile ownership or competing write rules. Before implementation, reconcile the endpoint/use-case allocation and acceptance evidence between BE-PROV-01 and BE-ACCOUNT-01 with the Technical Lead/Project Owner if the task boundary remains unclear.

## 2. Approved Domain model

### 2.1 ProviderService

- A separate Entity owned by Provider Management and linked to one Provider account.
- Exactly one active service listing per Provider in the MVP.
- The service uses exactly one category from the fixed ten-category catalogue.
- Starting Price is mandatory and must be at least **EGP 300**.
- Starting Price is the minimum acceptable price for Booking negotiation.
- The sole service cannot be deleted if that would leave the Provider with no valid service.
- Changing category is an atomic edit/replace operation: do not delete the only service first, and do not create two active services during replacement.

ProviderService changes are prospective. They affect future Discovery and new Booking requests only; they do not rewrite snapshots or prices in existing Bookings.

### 2.2 ServiceCategory

- Static reference data: the original ten approved categories.
- Users cannot create, rename, or administer categories.
- Use the single canonical, versioned JSON source shared by Flutter and Flask. Do not maintain independent, divergent category lists in each application.

### 2.3 ProviderCoverage and Governorate

- ProviderCoverage is a separate Entity for a Provider/Governorate pair.
- A Provider selects one or more Governorates from the fixed list of 27 Egyptian Governorates.
- At least one Governorate must always remain selected.
- Duplicate Provider/Governorate pairs are prohibited.
- Coverage can be edited at any time; edits affect future Discovery and new Booking requests, not existing Booking snapshots.
- No city/area-level coverage, distance coverage, or GPS coverage is in MVP.
- Governorate is static reference data in the shared versioned JSON catalogue.

### 2.4 ProviderWorkingSchedule and WorkingPeriod

- One ProviderWorkingSchedule Entity per Provider.
- The recurring schedule represents a week using workingDays and one shared workingPeriods collection.
- The same selected periods apply to each selected working day.
- Multiple periods are supported (for example, morning and evening windows).
- WorkingPeriod is a Value Object with minute precision.
- Each period must satisfy startTime < endTime.
- Periods must not overlap and must not cross midnight.
- Schedule edits are allowed at any time and apply prospectively.
- There are no date-specific holidays, vacation exceptions, special-day overrides, or temporary booking-pause capability in MVP.

A Provider is not discoverable until at least one working day and one valid working period are configured.

## 3. Use cases and business invariants

### 3.1 Create or replace the service

The service operation must validate:

- Authenticated account has the Service Provider role and owns the Provider record.
- Selected category is one of the canonical ten categories.
- Exactly one valid active ProviderService remains after the operation.
- Starting Price is present and at least EGP 300.
- Replacement is atomic; no intermediate zero-service or two-active-service state is exposed.
- Existing Booking snapshots are not changed.

### 3.2 Update coverage

The operation must validate:

- Every Governorate ID exists in the approved static reference catalogue.
- Duplicate Governorate selections are rejected or normalized according to a documented contract; do not silently persist duplicate pair records.
- At least one Governorate remains after the update.
- Each persisted ProviderCoverage belongs to the target Provider.
- Discovery projection entries are updated consistently with the new coverage set.

### 3.3 Update weekly schedule

The operation must validate:

- At least one working day and one valid working period are present before the Provider can become discoverable.
- Time values use minute precision and valid day/time representations.
- Every period starts before it ends.
- Periods neither overlap nor cross midnight.
- The approved shared-period semantics are preserved: the same workingPeriods apply to every selected working day.
- Existing AppointmentProposals and confirmed appointments are not rewritten as a side effect of schedule changes.

Every **new** AppointmentProposal is checked by Booking against the current ProviderWorkingSchedule when that proposal is created. Provider Management supplies the current authoritative schedule; Booking owns the decision to accept/reject the Booking command.

## 4. Discovery integration and projection consistency

Provider Management is an upstream source for Discovery:

- Service category, Starting Price, Provider identity display fields, coverage, schedule readiness, and Review-owned rating data contribute to Discovery eligibility or card projections.
- Discovery projection entries are card-only and are not an alternative ProviderService/Coverage/Schedule owner.
- A Provider may have at most one projection entry per covered Governorate (maximum 27 entries per Provider).
- On a Provider source-data change, update the affected providerDiscoveryEntries in the same Firestore transaction as the owning source change, as required by the approved architecture.
- Coverage changes add/remove the corresponding Governorate projection entries; category, name, picture, and Starting Price changes refresh the relevant card fields.
- Review publication and RatingSummary changes also update affected Discovery projection entries through the Reviews & Ratings-owned transaction boundary. Provider Management must not write rating summaries.

The fan-out is bounded by the Provider's covered Governorates (up to 27 entries). Transaction/batch limits, exact index coverage, and performance require verification; do not assume all desired writes fit without testing.

## 5. Persistence mapping — approved logical paths

Architecture v1.0.1 Section 18 records these logical mappings:

| Logical path | Model | Approved mapping |
|---|---|---|
| providerServices/{providerServiceId} | ProviderService | Separate root document; one active service per Provider in MVP |
| providerCoverages/{coverageId} | ProviderCoverage | Deterministic Provider + Governorate composite ID; one pair per Provider/Governorate |
| providerWorkingSchedules/{providerAccountId} | ProviderWorkingSchedule | One schedule per Provider, keyed by Provider Account ID |
| Versioned JSON assets | ServiceCategory / Governorate | Shared canonical static reference data, not Firestore collections |

The Provider Discovery projection path is owned by Discovery and consumed by Flutter:

- providerDiscoveryEntries/{providerId}_{governorateId}
- One card-only projection per covered Governorate.

IDs and logical paths above are approved by the Architecture's Section 18 database update. Do not infer unlisted fields, optional/null representation, security-rule syntax, or composite indexes. The complete field catalogue and query/index validation remain separate work.

## 6. Cross-module boundaries

- **Accounts & Profiles:** ProviderProfile and its Bio/Years of Experience fields. See the coordination note in Section 1.1.
- **Identity & Access:** trusted caller role, account state, and ownership checks.
- **Shared Media:** profile image assets and their physical lifecycle; this module stores/returns only the approved asset reference through its contract.
- **Discovery:** read-only search and provider-card projections.
- **Booking:** revalidates ProviderService, coverage, schedule, and Starting Price when creating Bookings; validates each new AppointmentProposal against the current schedule. Booking stores immutable snapshots.
- **Reviews & Ratings:** owns provider rating summary. Provider Management may consume it but must not write it.

No circular module dependencies. Internal module collaboration uses Application Services or explicit interfaces, not HTTP calls to another module in the same Flask deployable.

## 7. Security and privacy

- Only an authenticated Service Provider may mutate their own service, coverage, and schedule.
- Do not trust a Provider/account ID supplied by Flutter without checking that it matches the authenticated account and role.
- Backend validates category/Governorate references, ownership, relationships, and invariants before persistence.
- Business-changing writes go through Flask. Flutter direct Firestore access is limited to the approved read/listener allowlist and only after the Security Rules gate.
- Do not expose Provider phone number or personal address in Discovery or Provider Details.
- Do not add verification/approval state or verification badges to the Provider listing; provider verification is excluded from MVP.
- Admin CRUD for catalogue or Governorates is not an MVP feature.

## 8. API and physical-schema status

**Approved:** Domain entities/ownership, service/coverage/schedule business rules, logical collection mapping and canonical static reference-data direction.

**Open / pending detailed design or verification:**

- Exact endpoint inventory, methods, request/response DTOs, validation/error catalogue, and versioning under SH-API-01.
- Exact field-by-field document schema, optional/null behavior, indexes, referential-integrity tests, and Emulator fixtures under SH-DB-01.
- Executable Firestore Rules and positive/negative Emulator evidence under SH-SEC-01.
- Atomic replace/update implementation, concurrent update behavior, and transaction-limit testing.
- Cross-task ProviderProfile update API allocation between BE-PROV-01 and BE-ACCOUNT-01 (see Section 1.1).
- Any provider-side media compression/upload details remain under Shared Media and its PoC; do not invent them here.

Do not create guessed DTOs or widen the MVP based on available Firebase capabilities.

## 9. Testing checklist

Cover at least:

- Service creation, category validity, missing/under-minimum Starting Price.
- Attempt to delete the only service, duplicate active service, and atomic category/price replacement.
- Coverage with one/multiple Governorates, duplicate pair, invalid reference, and removal of the final Governorate.
- Schedule with no working day, no period, invalid/reversed times, overlap, overnight period, multiple periods, and the shared-period-per-day rule.
- Provider discoverability before/after valid service, coverage, and schedule setup.
- Prospective-only edits: existing Booking snapshots and confirmed appointment times do not change.
- Projection fan-out on service/name/picture/coverage changes, including up to 27 Governorates and concurrent updates.
- Authorization negatives: Customer caller, another Provider, PendingVerification, and unauthorized direct Firestore write/read.

These are test scenarios, not evidence of test completion. Apply QUALITY_GATES.md and attach actual task evidence.

## 10. WBS and integration map

Relevant Task Board items:

- BE-PROV-01 — Provider service replacement, coverage, weekly schedule, and the listed ProviderProfile API work (coordinate ownership as above).
- BE-DISC-01 — Discovery APIs and provider-card/detail queries consuming these records.
- BE-BOOK-01 / BE-BOOK-02 — Booking creation and appointment proposal validation against current Provider data.
- SH-DB-01 — logical persistence, query/index and fixtures.
- SH-API-01 — API capability contract.
- SH-SEC-01 / TEST-SEC-01 — Rules and authorization gate/evidence.
- INT-PROV-01 / INT-DISC-01 / INT-BOOK-01 — cross-feature integration.

Use the current Task Board for the single human Owner, dependencies, deliverables, acceptance criteria, start gate, and status.

## 11. Source traceability

- Architecture v1.0.1 EN: Sections 7–10; Sections 18.1–18.8, especially 18.2–18.6.
- SRS v2.1: Sections 2, 4, 5, and the Provider/profile requirements in Appendix E.
- MVP Scope Baseline v1.1: Sections 2–4.
- Task Board v1.2: BE-PROV-01, BE-DISC-01, BE-BOOK-01, BE-BOOK-02, SH-DB-01, SH-API-01, SH-SEC-01, INT-PROV-01.
- Handoff v1.0.1: API, database, Rules, and integration gate status.

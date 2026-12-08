# Backend Module Context — Discovery

**Status:** Available — derived implementation guidance  
**Baseline date:** 08 December 2026  
**Canonical sources:** Architecture v1.0.1 EN; SRS v2.1; MVP Scope Baseline v1.1; Task Board v1.2; Handoff v1.0.1

> Discovery is a read-only query Domain. The projection is a query-optimized view, not an independent owner of Provider, service, coverage, schedule, or rating business rules.

## 1. Purpose and ownership

Discovery owns read-only use cases for:

- Category browsing and Provider search.
- Governorate and service-category filtering.
- Provider listing/card query behavior, sorting, and cursor pagination.
- Provider Details composition from the approved owner modules and published reviews.

Discovery does **not** own:

- ProviderService, ProviderCoverage, Governorate, or ProviderWorkingSchedule writes; Provider Management owns them.
- Provider identity/profile fields; Accounts & Profiles owns them.
- Provider rating data or ProviderRatingSummary updates; Reviews & Ratings owns them.
- Booking creation, price rules, appointment rules, or booking lifecycle.
- An independent write Aggregate. Discovery is explicitly a query/read-only Domain.

## 2. Approved search behavior

### 2.1 Search and filters

- Search matches Provider name or service type using the approved prefix/token behavior; do not introduce general full-text search.
- The fixed ten-category list supports category browsing and filtering.
- Governorate is the **only** geographic filter.
- Combined filters use **AND** semantics.
- The Customer's Governorate is preselected from CustomerDefaultAddress when present; otherwise, the user must select one manually.
- A manually entered City / Area is not used for search/filtering.
- No city/area coverage filter, distance filter, GPS, maps, or automatic precise-location detection is included in MVP.
- Category and Governorate filters are based on approved canonical reference IDs.

Do not add radius search, “near me,” geospatial ordering, city/area filtering, or a hidden fallback to a more precise location.

### 2.2 Sorting

- Default sort: average rating, highest first.
- Providers with no reviews remain in results and appear after reviewed Providers in rating sort.
- Price sort: Starting Price ascending.
- Use the approved deterministic tie-breaker: the primary sort field followed by Firestore Document ID.
- Do not drop providers with no reviews because their rating summary is absent; represent the no-review condition explicitly in the read projection.

## 3. Provider listing card

SRS v2.1 defines the listing card fields:

- Profile picture.
- Provider name.
- Service category.
- Starting Price.
- Average rating.
- Review count.

Provider Bio, Years of Experience, and working days/hours belong on the Provider Details page, not the listing card.

The approved Discovery projection is deliberately **card-only**. It does not become a general ProviderProfile or ProviderService store.

## 4. Provider Details page composition

The Details view may show:

- Core Provider display information and profile picture.
- Optional Bio and self-declared (unverified) Years of Experience.
- The Provider's one active service/category and Starting Price.
- Covered Governorates.
- Working days and periods.
- Average rating and review count.
- All published Reviews and Provider replies.
- A Request Service action that starts a Booking for the displayed Provider/service.

It must not show:

- Provider phone number or personal address.
- Maps, GPS, or navigation.
- Portfolio or unsupported media galleries.
- A Provider verification/approval badge.

Details composition consumes data from Accounts & Profiles, Provider Management, Shared Media, and Reviews & Ratings. Discovery may coordinate the read response/query but must not write into those owners' records.

## 5. Approved Discovery projection

Architecture v1.0.1 Section 18 approves one card-only projection entry per Provider/Governorate pair:

- Logical path: providerDiscoveryEntries/{providerId}_{governorateId}
- One entry for each covered Governorate; maximum 27 entries per Provider.
- Flutter reads this projection directly, subject to the approved Firestore read allowlist and passing Security Rules gate.
- Discovery has no independent business Aggregate and no client/business write authority.

Approved projection fields:

| Field | Meaning |
|---|---|
| providerId | Provider Account ID |
| governorateId | Covered Governorate ID represented by this card entry |
| serviceCategoryId | Provider's single service category |
| providerName | Current display name used by the card |
| nameSearchPrefixes | Approved name-prefix tokens used by search |
| profilePictureMediaAssetId | Profile picture MediaAsset reference |
| startingPricePiastres | Starting Price for ascending price sort |
| averageRating | Reviews-owned average rating |
| reviewCount | Reviews-owned number of published reviews |
| hasReviews | Explicit no-review marker for sorting/display behavior |
| updatedAt | Projection update timestamp |

Do not add Bio, Years of Experience, schedule details, phone number, or personal address to the card projection. Those are either Details-only or private.

The field list above follows the approved Section 18.4 projection contents; exact Firestore types, nullable representation, indexes, and query security proof remain part of SH-DB-01 / SH-SEC-01.

## 6. Projection maintenance and cross-domain consistency

Discovery projection entries are updated by the owning source-change transaction, not by an independent Discovery write workflow.

- Provider name/profile-picture changes refresh the card display fields.
- ProviderService/category/Starting Price changes refresh the corresponding card entries.
- ProviderCoverage changes add or remove the corresponding Governorate entries.
- Provider readiness (valid service, at least one Governorate, at least one working day and one valid period) controls discoverability.
- Review publication / RatingSummary update refreshes affected Discovery entries in the same approved Review + RatingSummary + Discovery transaction.

Architecture v1.0.1 Section 18.6 requires the owning Provider/Review source and affected projection entries to update in the same Firestore transaction. Projection fan-out is bounded at up to 27 Governorate entries for a Provider.

Discovery must not become a hidden owner or a second source of truth. It reads the projection for cards; source modules remain authoritative for editing and revalidation.

## 7. Query and pagination behavior

Approved patterns:

- Flutter reads providerDiscoveryEntries directly on the permitted path.
- Filter by Governorate and ServiceCategory.
- Optional name-prefix filtering uses nameSearchPrefixes.
- Sort by averageRating or startingPricePiastres as selected.
- Every paged query orders by its primary sort field plus Document ID as a unique deterministic tie-breaker.
- Use document-snapshot cursors / startAfterDocument where applicable.
- Do not use offsets or load-all pagination.
- Combined filters use AND semantics.

The exact composite index definitions and Firestore Rules/query compatibility must be verified; this context does not prescribe guessed index JSON or client query code.

## 8. Persistence, API and access status

**Approved:** Discovery's read-only nature, logical projection path and contents, one projection per covered Governorate, supported filters/sorts, card/details field division, cursor stability rule, and transactional source/projection update requirement.

**Open / pending verification:**

- Complete query matrix and firestore.indexes.json under SH-DB-01.
- Firestore Security Rules for each direct read query and the precise permitted allowlist under SH-SEC-01.
- Final pagination DTO or any Flask Details/batch-hydration API contract under SH-API-01.
- Name-prefix normalization/token generation and exact supported prefix matching implementation details.
- No-review sorting implementation details and stable cursor behavior under representative data.
- Projection backfill/rebuild/reconciliation process and failure recovery.
- Performance/cost of query combinations, projection updates, and up-to-27-entry fan-out.

Do not invent API endpoints, DTOs, page-size limits, extra search modes, or additional filters.

## 9. Privacy and security

- Discovery card responses include only approved public/provider display fields.
- Provider phone number and personal address are not shown.
- Direct Firestore reads must be restricted by the explicit allowlist and tested Security Rules; a public-looking projection is not automatically public.
- Flutter must not mutate projection documents.
- Backend owner modules perform authorized writes and ensure projection consistency.
- Details and reviews must use their owner modules' access rules; do not use Discovery projection to bypass private Booking or participant data rules.

## 10. Integration dependencies

- **Provider Management:** service, category, Starting Price, covered Governorates, schedule readiness.
- **Accounts & Profiles:** Provider name, picture reference, Bio, Years of Experience.
- **Reviews & Ratings:** RatingSummary and published reviews/replies.
- **Shared Media:** authorized profile-picture asset resolution.
- **Identity & Access / Firebase Security:** authenticated access and approved direct-read Rules.
- **Booking:** the Request Service action navigates into Booking creation; Booking must revalidate current Provider service, coverage, schedule, and price rather than trusting stale Discovery data.

## 11. Testing checklist

Cover at least:

- Search by Provider name and service type prefix/token behavior.
- All combinations of supported Governorate/category/name filters using AND semantics.
- Manual Governorate selection when no Customer default address exists.
- Confirmation that City/Area, distance, GPS, and maps filters are absent.
- Default rating sort, providers with no reviews, and price ascending sort.
- Stable tie-breaking by Document ID and cursor pagination without duplicates or skipped records.
- Listing card excludes Bio/experience/schedule; Details include the approved data.
- Privacy checks for phone number, personal address, and private participant information.
- Provider onboarding readiness: incomplete providers are not discoverable.
- Source/projection consistency after profile, service, coverage, and review changes.
- Projection fan-out at the upper bound of 27 covered Governorates, including transaction limit and retry behavior.
- Firestore Emulator positive/negative tests for every direct read query and denial of client writes.

A query returning the expected rows in one local fixture is not evidence that the Security Gate or full query matrix passed.

## 12. WBS and integration map

Relevant Task Board items:

- BE-DISC-01 — Discovery and Provider Details APIs.
- BE-PROV-01 — upstream Provider service/coverage/schedule capability.
- BE-REV-01 — Review/RatingSummary source updates and Discovery projection refresh.
- SH-DB-01 — query/index/fixture foundation.
- SH-API-01 / SH-API-02 — Backend/Flutter contract and integration.
- SH-SEC-01 / TEST-SEC-01 — direct-read Security Rules and Emulator gate.
- FL-DISC-01 / INT-DISC-01 — Flutter search/detail integration.
- INT-PROV-01 — Provider setup and discoverability integration.

Use the current Task Board for the single human Owner, dependencies, deliverables, acceptance criteria, and status.

## 13. Source traceability

- Architecture v1.0.1 EN: Sections 7, 9.2–9.3, 10, 18.1–18.8 (especially 18.2, 18.4, 18.6, 18.7).
- SRS v2.1: Sections 2, 4, 5, 13 and relevant requirements in Appendix E.
- MVP Scope Baseline v1.1: provider discovery and geographic-scope rules.
- Task Board v1.2: BE-DISC-01, BE-PROV-01, BE-REV-01, SH-DB-01, SH-API-01, SH-SEC-01, FL-DISC-01, INT-DISC-01.
- Handoff v1.0.1: API, Firestore Rules, and performance gate status.

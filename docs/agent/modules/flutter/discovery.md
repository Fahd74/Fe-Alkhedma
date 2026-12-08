# Flutter Feature Context — Discovery

**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Status:** Derived implementation context; functional search behavior and projection design are approved. Exact endpoint/DTO invocation, API-vs-direct-read composition and final query contracts remain subject to capability-level review and the Security Rules gate.  
**Canonical sources:** SRS v2.1 Sections 5 and 12, Appendix E; Architecture v1.0.1 EN Sections 5, 7–10, 12, 18–21; Task Board v1.2; Backend Discovery, Provider Management and Reviews & Ratings contexts; cross-cutting API, Firebase/Security, Offline and Design System contexts.

> Discovery is read-only. Flutter displays search results and Provider Details; it does not own Provider source records, rating summaries, Booking creation rules or Discovery projection writes.

## 1. Purpose and ownership

This feature provides the Customer-facing Discovery experience:

- Browse the fixed service categories.
- Search Providers by Provider name or service type.
- Filter by Governorate and optional service category.
- Sort by average rating or Starting Price.
- Browse cursor-paginated Provider cards.
- Open Provider Details and published reviews/replies.
- Start a single-provider Booking request through the Booking feature.

Backend Domain ownership remains separate:

| Data / behavior | Owner |
|---|---|
| Provider name/basic profile fields | Accounts & Profiles |
| Provider's one service, Starting Price, coverage and weekly schedule | Provider Management |
| Discovery card projection/search/sort/query behavior | Discovery |
| Average rating, review count, published Review and Provider reply | Reviews & Ratings |
| Physical profile-picture storage/access | Shared Media |
| Booking creation and its authoritative validation | Booking |

Discovery is a query/read-only capability and must not create an independent write Aggregate.

## 2. Approved search behavior

### 2.1 Search and filters

- Browse the fixed ten approved service categories.
- Search by Provider name or service type using the approved name-prefix/token behavior; do not introduce general full-text search.
- Governorate is the only geographic filter.
- Service Category may be combined with Governorate and name search.
- Combined filters use AND semantics.
- When CustomerDefaultAddress exists, preselect its Governorate. The Customer may manually change it.
- When no Default Address exists, require the Customer to select a Governorate manually.
- Manually entered City / Area is not used in search or filtering.
- No city/area filter, distance/radius search, GPS, maps, navigation, automatic precise-location detection or “near me” feature is in MVP.

Do not infer a city or location from device coordinates. Do not silently fall back from Governorate filtering to a more precise geographic query.

### 2.2 Sorting

Two supported sort choices:

- Average rating, highest first (default).
- Starting Price, lowest first.

For rating sort:

- Providers with no Reviews remain in results.
- Providers without Reviews appear after reviewed Providers.
- Missing rating data must not cause the Provider to disappear.

Use the approved deterministic tie-breaker: primary sort field followed by Firestore Document ID. Search results must not become unstable across pages when several Providers share the same sort value.

### 2.3 Listing cards

Each Provider card shows only the approved card information:

- Profile picture.
- Provider name.
- Service category.
- Starting Price.
- Average rating.
- Review count.

Bio, Years of Experience and working days/hours belong on Provider Details, not the listing card.

Do not show Provider phone number, personal address, portfolio or verification badge.

## 3. Provider Details

Provider Details may show:

- Profile picture, name and approved core Provider information.
- Optional Bio and self-declared (unverified) Years of Experience.
- The single active service/category and Starting Price.
- Covered Governorates.
- Working days and periods.
- Average rating and review count.
- All published Reviews and Provider replies.
- Request Service action for the Provider's single service.

Provider Details must not show:

- Phone number or personal address.
- Maps, GPS or navigation.
- Portfolio or unsupported media gallery.
- Provider verification/approval badge.

The page composes data owned by Accounts & Profiles, Provider Management, Reviews & Ratings and Shared Media. Discovery may coordinate the read model/query but cannot write to those owners' records.

## 4. Read model and data access

### 4.1 Approved card projection

Architecture v1.0.1 Section 18 approves a card-only projection:

- Logical path: providerDiscoveryEntries/{providerId}_{governorateId}.
- One projection entry per Provider/Governorate pair, up to 27 entries for one Provider.
- Flutter may read this projection directly only within the approved Firestore read allowlist and after the Firestore Security Rules Emulator Gate.
- Projection contents are limited to the fields needed for Provider cards and search/sort: provider and Governorate IDs, category ID, display name and search prefixes, profile-picture MediaAsset reference, Starting Price in integer piastres, average rating, review count, no-review marker and update timestamp.
- Do not add Bio, Years of Experience, schedule, phone number, personal address or other private data to the card projection.

The projection is a query-optimized view. It is not a second ProviderService, ProviderProfile or RatingSummary.

### 4.2 Projection freshness and ownership

- Provider Management/Accounts & Profiles own their source records and update their affected projection entries according to the approved transaction rules.
- Reviews & Ratings owns RatingSummary changes and their corresponding projection update.
- Flutter never updates projection documents directly.
- Discovery has no write authority over Provider source data or Review-owned rating data.

### 4.3 API inventory and read-path caveat

Architecture v1.0.1 Section 19.3 also records an initial REST endpoint inventory:

- GET /discovery/providers — Provider search/filter/sort with cursor pagination.
- GET /discovery/providers/{providerId} — Provider Details.
- GET /discovery/service-categories — fixed service categories.
- GET /discovery/governorates — fixed Governorate list.

Architecture Section 18.4 explicitly describes the Flutter direct read of the approved card projection, while Section 19.3 lists these initial REST paths. Treat both statements as part of the current planning baseline; do not invent an API-vs-Firestore choice or bypass the approved read allowlist. The exact Flutter invocation, details composition, response DTOs, query parameters and authorization contract must be reconciled/frozen through SH-API-01 and the Security Rules gate before implementation.

### 4.4 Cursor pagination

- Use an opaque cursor and bounded page size as defined by the approved API contract.
- Do not use offset pagination or load all Providers into memory.
- Preserve deterministic ordering by primary sort field plus Document ID.
- On fetching the next page, preserve the current search/filter/sort context.
- Handle empty results, end-of-list, loading-more, refresh and failure states.
- Prevent duplicate cards when a cursor boundary or refresh occurs.
- Do not fabricate a cursor from a list index or client-side sort position.

Exact page limits, cursor encoding and ordering contract remain subject to SH-API-01 / BE-DISC-01.

## 5. Starting a Booking

The Provider Details Request Service action routes into the Booking feature, passing only the selected Provider and their single service reference/context required to initialize the Booking form.

- One Booking is for one selected Provider and that Provider's one service.
- There is no bulk request action.
- Customers may submit multiple independent Bookings to different Providers.
- Displayed Provider price, coverage and schedule are current Discovery context, not authority to commit a Booking.
- Booking Backend revalidates current Provider service, Starting Price, coverage and schedule at submission and stores the approved snapshots.
- If the Provider service/price/schedule changes before the Customer submits, Booking must require current-data validation and may require the Customer to review changed assumptions.
- Discovery must not create a Booking or call Booking business mutations itself; navigate to the Booking capability.

## 6. Flutter architecture and UI states

Use the shared Flutter foundation and Figma:

- Bloc/Cubit for query, filter, sort, pagination and details state.
- Repository/Use Case boundaries for fetching and mapping Discovery data.
- Shared API client for REST requests and typed error mapping where the frozen capability contract uses it.
- If the approved direct Firestore projection read is used, isolate it in the Discovery data source/repository and apply the Security Rules allowlist; do not spread raw Firestore queries into widgets.
- Shared Design System cards, fields, filters, chips, loading/empty/error components and Arabic RTL layout.

Represent the following states deliberately:

- Initial loading and populated results.
- Empty result set.
- Loading next page / no more pages.
- Search text changed and request is in flight.
- Filter/sort change and refreshed result set.
- Recoverable API/network error.
- Stale cached result with last successful sync information.
- Provider Details loading, populated, no Reviews and failure.
- Profile image loading/failure placeholder.
- Booking handoff with the selected Provider/service context.

Do not introduce filters not present in SRS. Search state must keep the selected Governorate explicit, including manual selection when Default Address is missing.

## 7. Offline and cache behavior

Follow the shared Offline & Sync context:

- Discovery listing/search results have a 15-minute TTL.
- Cached Provider Details and published Reviews use a 30-minute TTL.
- Cache is account-scoped by owner_uid.
- Stale cached data may remain visible after a failed refresh, with stale/last-sync status clearly shown.
- Stale cached information must not be represented as current Provider availability, confirmed appointment capacity or guaranteed price.
- Automatic refresh is read-only and deduplicated by cache key.
- Booking submission is always performed online through the Booking feature and Backend. Discovery must not queue or auto-submit a Booking.

## 8. Privacy and security

- Provider phone number and personal address are not displayed.
- Only approved card projection fields may be read from the direct Firestore path.
- Do not add private ProviderProfile fields to a projection just to avoid a Details fetch.
- Protected read queries must satisfy Security Rules query constraints.
- Direct Firestore integration waits for the Firestore Security Gate; API-mediated data must still be protected by Backend authentication/authorization.
- Do not expose private signed media URLs or raw storage paths in logs/analytics.
- No client-side writes to Provider sources, Discovery projection, Reviews, RatingSummary or Bookings.

## 9. Testing requirements

### Search and filter tests

- Category browsing and canonical category IDs.
- Provider name-prefix and service-type search.
- Governorate only; no city/area, GPS, radius or distance filters in exposed UI/request.
- Default Governorate preselection from a Customer Default Address.
- Manual Governorate selection when there is no Default Address.
- Combined filters use AND behavior.
- Default rating sort, reviewed/no-review ordering and Starting Price ascending.
- Stable sort tie-breaker and cursor boundaries.

### Pagination and read model tests

- Next-page loading and end-of-list.
- No duplicates across page boundaries.
- Refresh resets or reconciles cursor correctly without mixing query/filter states.
- Empty, failed, stale and partially cached results.
- Direct read authorization follows the Security Rules allowlist.
- Projection has only approved card fields; no private data.
- Provider/RatingSummary source update affects the projection through the Backend-owned transaction, not Flutter.

### Details and handoff tests

- Provider Details shows optional Bio/experience, service/price, coverage, schedule and published Reviews/replies.
- No phone, personal address, maps/GPS, portfolio or verification badge.
- No-review Provider Details state.
- Request Service opens a Booking for the selected single Provider/service, never a bulk request.
- Stale Provider data does not bypass Booking's current-server validation.

## 10. Related WBS and gates

Relevant Task Board v1.2 IDs — verify current Owner, status, dependencies and acceptance criteria before work:

- SH-FL-01 — Flutter foundation.
- SH-API-02 — Flutter API client.
- SH-DS-01 — Design System.
- BE-DISC-01 — Discovery and Provider Details APIs.
- FL-DISC-01 — Flutter Discovery, search, filters and Provider Details UI.
- BE-PROV-01 / FL-PROV-01 — Provider source data and setup.
- BE-REV-01 — Review/Provider reply and RatingSummary ownership.
- SH-DB-01 / SH-SEC-01 / TEST-SEC-01 — query/index and direct-read Security Rules gate.
- INT-DISC-01 — Discovery API and Flutter integration.
- TEST-REG-01 — Android/connectivity regression.

## 11. Open items and status caveats

- API-vs-direct-projection invocation and Provider Details composition must be reconciled against Architecture Sections 18 and 19 and frozen in SH-API-01.
- Exact DTO fields, page limits, query ordering and error mapping remain open until the API Capability Gate.
- Firestore index and Rules/query compatibility remain practical validation work.
- Cache refresh and image signed-access behavior must follow the shared Offline and Media contracts.
- No-review ordering, tie-breaker and cursor behavior require automated query tests.
- Discovery must not invent extra search features because they are easy to implement with a database/geospatial library.

Do not claim Discovery complete from a static UI mock or a local hard-coded list. Require BE-DISC-01, FL-DISC-01, Security and INT-DISC-01 evidence.

## 12. Change traceability

- **SRS v2.1:** Sections 5, 12 and Appendix E FR-SRCH-001–FR-SRCH-008.
- **Architecture v1.0.1 EN:** Sections 5, 7–10, 12, 18.2–18.8 and 19.3–19.6.
- **Task Board v1.2:** SH-FL-01, SH-API-02, SH-DS-01, BE-PROV-01, BE-DISC-01, FL-DISC-01, BE-REV-01, SH-DB-01, SH-SEC-01, TEST-SEC-01, INT-DISC-01 and TEST-REG-01.
- **Related contexts:** Backend Discovery; Provider Management; Accounts & Profiles; Reviews & Ratings; Shared Media; cross-cutting API Client & Contracts; Firebase & Security; Offline & Sync; Design System & Localization.

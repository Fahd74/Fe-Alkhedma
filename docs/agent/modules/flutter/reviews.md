# Flutter Feature Context — Reviews

**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Status:** Derived implementation context; Review eligibility, immutability and RatingSummary ownership are approved. Final DTOs, query contracts and executable integration evidence remain pending.  
**Canonical sources:** SRS v2.1 Sections 8 and 10, Section 12 and Appendix E; Architecture v1.0.1 EN Sections 5, 7–12, 18–21; Task Board v1.2; Backend Booking, Reviews & Ratings and Discovery contexts; cross-cutting API, Firebase/Security, Offline, Design System and Testing contexts.

> Reviews & Ratings owns the Review, ProviderReply and RatingSummary. Booking owns the Completed state that makes a Customer eligible. Discovery consumes rating summaries; Flutter must not calculate or write the authoritative average.

## 1. Purpose and ownership boundary

This feature implements the Customer review form and Provider reply UI, plus the display states required for published reviews.

It includes:

- Customer publication of one Review for an eligible Completed Booking.
- Ability to dismiss the post-completion form and return to it later from Booking History.
- Provider publication of one reply to a Review.
- Display of published Reviews and replies on Provider Details.
- Display-safe submission, loading, immutable/published and error states.

Backend Reviews & Ratings owns the business Aggregate and aggregate rating data. Booking supplies eligibility. Discovery consumes the rating projection. Shared Media does not provide attachments for Reviews.

## 2. Approved Review behavior

### 2.1 Eligibility and cardinality

- Only the Customer participant of a Booking may review the Provider for that Booking.
- Booking must have reached `Completed`.
- Only one Review is allowed per Completed Booking.
- No deadline applies to the first Review submission.
- The review form is presented after completion. If dismissed, the Customer may reopen it from Booking History.
- Do not permit a second Review by using a different screen, replaying a request or submitting an arbitrary Provider ID.

The Backend checks authoritative Booking status and Customer participation. Flutter may show/hide the form using current state, but local navigation or a stale Booking snapshot is not proof of eligibility.

### 2.2 Review content

- Rating: 1 to 5 stars.
- Optional text comment, maximum 1,000 characters according to the approved Architecture model.
- No image, file or other attachments.
- No mandatory comment field.
- Published Review is immutable: no edit or delete.

Do not add rating subcategories, photos, payment proof, review editing, deletion, moderation, fraudulent-review reporting or a deadline.

### 2.3 Provider reply

- The Provider associated with the Review may publish at most one reply.
- Reply is optional and text-only.
- Maximum 1,000 characters according to the approved Architecture model.
- Published reply is immutable; no edit or delete.
- A Provider cannot reply to another Provider's Review.

Provider reply is modeled as one optional Value Object within Review, not as an independent lifecycle-owning Aggregate Root.

## 3. Domain and data ownership

### Review Aggregate Root

Reviews & Ratings owns Review publication, eligibility checks against Booking, one-per-booking cardinality, immutability and reply availability.

### RatingSummary

Reviews & Ratings owns the derived RatingSummary read model:

- `ratingSum`
- `reviewCount`
- `averageRating`

Provider cards display average rating and review count. Provider Details displays the published Reviews and replies. Discovery consumes the Review-owned summary; it must not write or independently replace the authoritative rating aggregation.

### Cross-module boundaries

- Booking: determines that the Booking is Completed and identifies its participants/Provider.
- Reviews & Ratings: validates Review/Provider reply and updates RatingSummary.
- Discovery: reads the aggregate rating information for listing/sorting and Provider Details composition.
- Shared Media: no Review attachments or file lifecycle.
- Flutter: renders forms and published read models; does not calculate the authoritative average or directly write Firestore.

## 4. UI behavior and states

Use the existing Figma screens and Design System. Do not redesign or introduce unapproved Review features.

### Customer flow

- Show the Review form when the Completed Booking makes it eligible.
- Permit dismissal without losing the ability to return later from Booking History.
- Allow selecting a 1–5 star rating.
- Allow an optional comment up to 1,000 characters.
- Explicitly submit online through the shared API client.
- Show a submitted/published immutable state only after server confirmation.
- If a Review already exists, display it rather than offering another editable submission form.

### Provider flow

- Show the optional reply action only for the Provider who owns the relevant Review/Booking relationship and only while no reply exists.
- Allow one text reply up to 1,000 characters.
- After successful publication, show the reply as immutable and do not expose edit/delete controls.

### Provider Details display

- Show all published Reviews and available Provider replies.
- Display the approved rating and review count from the Backend/Discovery read model.
- Handle no Reviews distinctly; do not fabricate a 0-star Review.
- Do not show private Booking address, Customer phone/email or unrelated personal data.
- Do not add image/file controls.

### State modeling

Use Bloc/Cubit and repositories/Use Cases for:

- Loading reviews.
- Empty/no-review state.
- Loading/paginated or refreshed content according to the finalized read contract.
- Customer form editing and rating selection.
- Provider reply editing.
- Submitting.
- Server validation/authorization/duplicate error.
- Network failure or uncertain outcome.
- Published immutable Review/reply.
- Offline local draft, not a server-published Review.

## 5. API and write path

Architecture v1.0.1 Section 19.3 records these initial /api/v1 routes:

| Method | Path | Purpose |
|---|---|---|
| GET | /providers/{providerId}/reviews | Read published Provider Reviews. |
| POST | /bookings/{bookingId}/review | Publish an eligible Booking Review. |
| POST | /reviews/{reviewId}/reply | Publish Provider reply. |

These are initial route descriptions, not frozen complete DTOs. Follow SH-API-01 and the Backend Reviews context for request fields, errors, query ordering, idempotency and response mapping.

Important boundary rules:

- All Review/Provider reply business writes go through Flask.
- Do not add direct Flutter Firestore writes.
- Backend authenticates the caller, resolves the authoritative role/account, verifies Booking/Review relationship and state, and enforces the one-review/one-reply invariant.
- Review is an independent Aggregate Root. Do **not** attach Booking `expectedVersion` semantics to Review commands.
- Review duplicate protection and transaction consistency follow the Reviews API contract, not an invented Flutter-generated sequence.
- Do not assume an API response schema or add fields not specified by the finalized contract.

## 6. Atomic publication and rating consistency

Publishing a Review is not merely a local form save. Backend publication must atomically coordinate:

1. Customer identity and Completed Booking eligibility.
2. One-Review-per-Booking uniqueness.
3. Review creation.
4. RatingSummary update (`ratingSum`, `reviewCount`, `averageRating`).
5. The affected Discovery projection update required by the approved transaction design.

These writes must succeed or fail as one consistency unit. A RatingSummary/projection failure must not leave a published Review with an inconsistent aggregate. Idempotency/concurrency protection must prevent double-counting.

Flutter does not calculate, persist or patch RatingSummary locally. It refreshes/displays the authoritative response/read model after a confirmed submission.

## 7. Offline and Draft behavior

Follow the shared Offline & Sync context:

- Provider Reviews/replies may be cached as read-only data with a 30-minute TTL.
- Cached content may be stale; retain it after a failed refresh and show freshness/last-sync status as applicable.
- Review submission and Provider reply are business-changing operations and require online Backend validation.
- The user may save an unsent Review or reply as a local Draft under the shared Draft policy.
- A Draft is not published and must not be presented as part of the public Review list or RatingSummary.
- Reconnection refreshes reads; it must not auto-submit Review/reply drafts.
- User opens, reviews and explicitly submits a draft.
- Failed/uncertain submission retains the draft until explicit reconciliation or user deletion.
- Scope local drafts to owner_uid; no cross-account leakage.
- Logout retain-vs-clear encrypted disk policy remains open; do not choose destructive automatic deletion or indefinite retention.

## 8. Privacy and authorization

- A Review can be published only by the Customer participant after Completed.
- A Provider reply can be published only by the Provider associated with the Review.
- A user cannot choose an arbitrary Provider ID to review a Provider without an eligible Booking.
- Private Booking address, problem description, media, Customer email/phone and other unrelated private fields must not leak into public Review details.
- Only approved display-safe identity fields may be shown.
- No image URLs, media references or attachment payloads belong to Review/reply.
- Do not use local cached role, route arguments or button visibility as authorization.
- All writes remain Backend-authoritative.

## 9. Testing requirements

### Customer Review

- Completed eligible Booking allows the participating Customer to open the form.
- Pending/Clarification/Accepted/In Progress/Cancelled/Rejected or another Customer's Booking does not allow publication.
- One Review per Booking; duplicate submit is rejected without double counting.
- 1-star and 5-star values are accepted; values outside 1–5 rejected.
- Optional comment supports empty/no comment and the 1,000-character boundary; over-limit rejected.
- Dismissed form can be reopened from Booking History.
- Published Review shows immutable display state; no edit/delete action.

### Provider reply

- Only the Provider associated with the Review may reply.
- One reply only; second attempt rejected.
- Text-only, with 1,000-character boundary.
- Published reply is immutable; no edit/delete action.

### RatingSummary and integration

- Review publication updates ratingSum, reviewCount and averageRating correctly.
- Concurrent/duplicate submissions do not double count or create two Reviews.
- Review, RatingSummary and affected Discovery projection succeed/fail atomically.
- Provider Details displays published Review/reply and no-review states correctly.
- Review never exposes phone/email/address/private Booking fields.

### UI, API and Offline

- Loading, empty, error, validation, duplicate, submission, published and immutable states.
- Arabic RTL and accessibility semantics.
- Correct 401/403/404/409 or validation mapping per finalized API contract.
- Offline draft is retained but not shown as published.
- Connectivity restoration never auto-publishes.
- Failed/uncertain submit preserves the draft for explicit user review.

## 10. Related WBS and gates

Relevant Task Board v1.2 items — verify current Owner, dependencies, status and acceptance criteria before execution:

- SH-FL-01 — Flutter foundation.
- SH-API-02 — Flutter API client and error mapping.
- SH-DS-01 — Design System.
- BE-REV-01 — Backend Reviews and Provider reply APIs; RatingSummary update.
- FL-REV-01 — Customer Review form and Provider reply UI.
- INT-BOOK-01 — Booking completion behavior prerequisite.
- INT-REV-01 — Two-role Review and Provider reply integration.
- TEST-UNIT-01 — Backend Review rules, transaction and duplicate command tests.
- TEST-E2E-01 — End-to-end journey through completion and Review.
- TEST-REG-01 — Android/network regression.
- FL-OFF-01 / FL-OFF-02 / INT-OFF-01 / TEST-OFF-01 — shared local persistence and Draft integration.

The Task Board owns WBS allocation and status. Do not invent a Reviews/Flutter task beyond the listed IDs.

## 11. Open implementation items and status caveats

- Final OpenAPI request/response DTOs, validation, error catalogue, query order and pagination remain subject to SH-API-01.
- Exact Review/ProviderReply/RatingSummary field schemas, collection paths and indexes follow the accepted database design.
- Review publication transaction implementation, duplicate/concurrency tests and Discovery projection verification remain pending.
- The exact Provider Details review loading/pagination behavior must follow the approved read contract; do not invent unlimited load-all behavior.
- This context does not prove that Review UI, Backend, transaction or integration tests are complete.

## 12. Change traceability

- **SRS v2.1:** Sections 8.4, 10 and 12; Appendix E FR-REV-001 through FR-REV-008.
- **Architecture v1.0.1 EN:** Sections 5, 7–12, 18.6–18.8, 19.3–19.7 and 20–21.
- **Task Board v1.2:** SH-FL-01, SH-API-02, SH-DS-01, BE-REV-01, FL-REV-01, INT-BOOK-01, INT-REV-01, TEST-UNIT-01, TEST-E2E-01 and Offline/Regression tasks.
- **Related contexts:** Backend Reviews & Ratings; Booking; Discovery; Identity & Access; cross-cutting API Client & Contracts; Firebase & Security; Offline & Sync; Design System & Localization; Testing & Observability.

# Backend Module Context — Reviews & Ratings

**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Status:** Derived implementation guidance — Domain rules approved; detailed persistence/API contracts and executable verification remain pending.  
**Canonical sources:** Architecture v1.0.1 EN; SRS v2.1; MVP Scope Baseline v1.1; Task Board v1.2; Handoff v1.0.1.

> Reviews & Ratings owns Review, ProviderReply, and the Review-owned RatingSummary. Booking owns the eligibility fact that a Booking has reached Completed. Discovery consumes rating summaries but must not update them.

## 1. Purpose and ownership

The Reviews & Ratings module accepts an eligible Customer review after a Booking is completed, permits the Provider to add one reply, and maintains the Provider's aggregate rating data for display.

### Owns

- `Review` as an independent Aggregate Root.
- The optional single `ProviderReply` Value Object contained within a Review.
- Review publication and immutability rules.
- The Review-owned `RatingSummary` read model: `ratingSum`, `reviewCount`, and `averageRating`.
- Consistency between Review publication, RatingSummary, and the affected Discovery projection.

### Does not own

- Booking lifecycle state or the decision that a Booking is completed.
- Provider identity/profile, services, coverage, or schedule.
- Discovery query behavior or Discovery projection ownership.
- Media storage or image/file attachments.
- Moderation, fraudulent-review reporting, or edit/delete workflows (not in MVP).

Booking exposes the completion/eligibility contract that Reviews must use. Reviews must not infer eligibility from a client screen or mutate Booking state.

## 2. Approved Domain model

### 2.1 Review — Aggregate Root

- One Review is allowed per eligible Completed Booking.
- The Customer who participated in that Booking is the only actor allowed to publish the review.
- A Review contains a rating from **1 to 5 stars**.
- An optional text comment may be included, up to **1,000 characters**.
- No image or file attachments are supported.
- A published Review is immutable: no edit and no delete in MVP.
- The first review may be submitted at any time after completion; there is no review-submission deadline.
- If the Customer dismisses the post-completion review form, it may be reopened from Booking History.

The Review is an independent Aggregate Root. Booking's `version` field is not the concurrency mechanism for Review writes.

### 2.2 ProviderReply — Value Object

- A Provider may publish at most one text reply for a Review.
- The reply is optional and may contain up to **1,000 characters**.
- The reply is immutable after submission; no edit/delete in MVP.
- It is modeled as a single optional Value Object within the Review, not as an independently lifecycle-owning Aggregate Root.

### 2.3 RatingSummary

Reviews owns the derived aggregate read model:

- `ratingSum`
- `reviewCount`
- `averageRating`

Provider cards display average rating and review count. Provider Details displays the published Reviews and their Provider replies. Discovery consumes the Review-owned summary; it must never calculate and write the authoritative summary itself.

Do not invent additional persisted rating fields, rating buckets, moderation flags, or review status states unless they are approved in the canonical design.

## 3. Eligibility and authorization

### Publish a Review

The Backend must verify all of the following:

1. The caller has an authenticated Firebase identity.
2. The authoritative `UserAccount` resolves to the Customer role.
3. The caller is the Customer participant of the target Booking.
4. Booking's authoritative state is `Completed`.
5. No Review already exists for that Booking.
6. Rating and optional comment satisfy the approved validation limits.

The client must not submit an arbitrary Provider ID and use it to bypass the Booking relationship. The target Booking establishes which Provider is being reviewed.

### Publish a Provider reply

The Backend must verify:

- The caller resolves to the Service Provider role.
- The caller is the Provider associated with the Review's Booking/Provider relationship.
- The Review exists and no Provider reply has already been published.
- The reply is text-only and within the 1,000-character limit.

The exact lookup/relationship path must follow the approved data mapping; do not accept a client-supplied owner relationship as proof.

### Privacy

- Published Reviews/replies are readable through the approved authenticated Provider Details/Reviews path.
- Private Booking data, Customer phone/email, and full Booking address must not be exposed as Review display data.
- Use only the display-safe identity fields allowed by the Architecture.
- No attachment or media URL should be added to Review DTOs.

## 4. MVP behavior and exclusions

| Area | Approved MVP behavior |
|---|---|
| Eligibility | Customer may review only after Booking reaches Completed. |
| Cardinality | One Review per Completed Booking. |
| Rating | Integer/star value from 1 to 5. |
| Comment | Optional text, maximum 1,000 characters. |
| Provider reply | Optional one text reply, maximum 1,000 characters. |
| Edit/delete | Published Review and reply are immutable. |
| Timing | No deadline for first Review submission; reply timing follows the approved Domain rule. |
| Attachments | No images or files. |
| Fraud reporting | Excluded from MVP. |
| Moderation | No moderation workflow is defined for MVP. |
| Payment | Review does not confirm or track external payment. |

Do not add an edit/delete API, second Provider reply, image-upload field, review deadline, or fraudulent-review report feature.

## 5. Publication consistency and persistence

### 5.1 Atomic publication

Review publication and aggregate updates must form one atomic consistency unit:

1. Validate the Booking completion/participant eligibility.
2. Validate that the Booking has no previously published Review.
3. Create the Review.
4. Update the Reviews-owned ProviderRatingSummary.
5. Update the affected Discovery projection entries as required by the approved cross-Domain transaction design.
6. Commit all required writes together.

If the RatingSummary update fails, the Review must not be published. If the transaction fails, no partial Review/rating state may remain.

Idempotency must prevent a duplicate command from counting the same Review twice. Transaction callbacks must remain safe if Firestore retries them.

### 5.2 Ownership boundaries

- Reviews owns Review, ProviderReply, and RatingSummary.
- Discovery reads the rating summary and may use it for Provider cards, details, and sort behavior; it does not write it.
- Booking owns the completion state and supplies eligibility.
- The exact physical Firestore paths, field catalogue, indexes, and query patterns must use Architecture Section 18 and the finalized DB design. The context file is not a substitute schema.

### 5.3 Offline behavior

- Review publication is a business-changing operation and requires online Backend validation.
- The user may retain an unsent local Review draft under the shared Offline/Draft policy.
- A local draft is not a published Review.
- Reconnection refreshes permitted cached data; it does not automatically publish the draft.
- The user explicitly opens, reviews, and submits the draft.
- Provider Review data may be read from the approved cache according to the Offline baseline; cached content is read-only and may be stale.

## 6. Initial API inventory and contract status

Architecture v1.0.1 Section 19.3 records these initial routes:

| Method | Relative path | Purpose | Access |
|---|---|---|---|
| GET | `/providers/{providerId}/reviews` | Read published Provider Reviews. | Authenticated |
| POST | `/bookings/{bookingId}/review` | Publish an eligible Booking Review. | Customer |
| POST | `/reviews/{reviewId}/reply` | Publish Provider reply. | Provider |

The routes are an initial design inventory, not proof that every request/response DTO, validation/error code, idempotency rule, query order, or test has been frozen. Review is an independent Aggregate Root: do not attach Booking `expectedVersion` semantics to Review writes. Define its own duplicate protection/consistency contract under `SH-API-01`.

Do not invent field names, response shapes, status codes for individual cases, or extra endpoints. Freeze the exact contract through the API Capability Gate.

## 7. Dependencies and WBS map

Relevant WBS IDs — always re-check the current Task Board for Owner, dependencies, deliverables, acceptance criteria, and status:

- `BE-REV-01` — Backend Review publication and Provider reply APIs; updates RatingSummary atomically.
- `FL-REV-01` — Customer Review and Provider reply UI.
- `INT-REV-01` — Connect Review publication/reply to Completed Booking state and Provider Details.
- `TEST-UNIT-01` — Backend Domain/transaction/API tests include Review rules and duplicate command behavior.
- `TEST-E2E-01` — End-to-end Customer/Provider journey through completion and Review.

Key upstream dependency: Booking completion behavior from `BE-BOOK-03` / Booking integration. Shared API contract work (`SH-API-01`) is required before capability implementation. Review changes that affect Discovery must coordinate with the Reviews-owned RatingSummary and Discovery projection transaction boundary.

## 8. Required verification scenarios

### Positive

- Eligible Customer publishes a 1-star and a 5-star Review for different Completed Bookings.
- A Review without a comment is accepted.
- Optional comment at the 1,000-character boundary is accepted.
- Provider can publish one reply for a Review.
- Published Review/reply appears in the relevant Provider Details view.
- Review count, sum, average, and affected Discovery projection remain consistent after publication.
- Customer can return to the Review form from Booking History if the form was dismissed.

### Negative and boundary

- Non-Customer or non-participant cannot publish the Review.
- Review cannot be published before Booking reaches Completed.
- A second Review for the same Booking is rejected.
- Rating outside 1–5 is rejected.
- Comment or reply over 1,000 characters is rejected.
- Provider cannot reply to another Provider's Review.
- A second Provider reply is rejected.
- Published Review and reply cannot be edited or deleted.
- Review does not accept image/file attachments.
- Fraud-reporting/moderation endpoints are not introduced.

### Transaction/idempotency

- Review, RatingSummary, and affected Discovery projection update succeed or fail atomically.
- Injected RatingSummary/projection failure does not leave a published Review without its aggregate update.
- Replaying the same protected command does not double-increment `ratingSum` or `reviewCount`.
- A concurrent duplicate Review submission cannot create two Reviews for one Booking.

### Offline

- A Review draft can be saved locally.
- A draft is not shown as a published Review before server confirmation.
- Network restoration does not auto-submit it.
- Failed submission retains the draft for explicit user review/retry.

## 9. Open implementation details

- Exact Review/ProviderReply/RatingSummary document fields and paths remain subject to the approved database mapping and final field catalogue.
- Required composite indexes and Provider Reviews query ordering/pagination remain to be validated.
- Full request/response DTOs, validation catalogue, error mapping and idempotency coverage remain part of `SH-API-01`.
- Exact transaction read/write set and Firestore Emulator evidence remain to be implemented and tested.
- No implementation or acceptance gate is considered complete because this context document exists.

## 10. Change traceability

- **Architecture v1.0.1 EN:** Sections 7, 9.6, 10–12, 18.6–18.8, 19.3–19.7, and 20–21.
- **SRS v2.1:** Section 10 (Reviews and Ratings), relevant Booking completion requirements, and Section 12 (performance/security/offline requirements).
- **MVP Scope Baseline v1.1:** Section 13 (Review reporting/attachments exclusions) and Section 14 (BR-15).
- **Task Board v1.2:** `BE-REV-01`, `FL-REV-01`, `INT-REV-01`, `TEST-UNIT-01`, `TEST-E2E-01`.
- **Handoff v1.0.1:** API Capability, security, transaction, and integration evidence requirements.
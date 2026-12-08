# Cross-Cutting Context — Design System & Localization

**Version:** 0.1  
**Baseline date:** 08 December 2026  
**Status:** Figma UI/UX is complete; MVP implementation is limited to the approved Design System and reusable components. Exact visual tokens must be taken from the approved Figma/source design assets, not guessed from this context.  
**Canonical sources:** Architecture v1.0.1 EN Sections 3–6; SRS v2.1; Task Board v1.2; Implementation Handoff v1.0.1.

> The design work is already complete. This context guides faithful implementation of the approved Figma and shared Design System; it does not authorize redesign, new screens, or a new visual direction.

## 1. Purpose and scope

This context governs reusable Flutter UI foundations, visual tokens, component behavior, Arabic localization, and right-to-left layout across Customer and Service Provider journeys.

### Included

- Implement the existing Figma UI/UX and approved Design System.
- Centralize theme, typography, colors, spacing and reusable component styles.
- Build shared fields, buttons, cards, dialogs, and loading/empty/error states.
- Support Arabic-only MVP content and RTL layout.
- Provide accessible labels/semantics for reusable controls.
- Keep shared components consistent across feature screens.
- Verify visual fidelity against the supplied Figma.

### Excluded

- Redesigning or replacing completed Figma screens.
- New user journeys, new feature scope, or a different theme/branding direction.
- Adding English-language UI in the MVP.
- Introducing new UI behavior that conflicts with the SRS or Backend business rules.
- Hiding a domain/authorization issue through visual affordances.

## 2. Source of truth for design

The approved Figma files and the existing Design System are the visual source of truth for:

- Color values and semantic color roles.
- Typography families, weights, sizes and hierarchy.
- Spacing scale, dimensions, radii, borders, elevations and shadows.
- Component variants, sizes, states and interaction affordances.
- Iconography, illustration, imagery and screen composition.
- Navigation patterns, layouts and responsive behavior for the supported Android phone target.

Extract actual token values from the approved design assets. Do not invent hex colors, font sizes, spacings, radii, or component measurements because they are absent from this derived context file. If an approved Figma frame/component is ambiguous or inconsistent, record the exact issue and request a design-owner decision instead of silently creating a new visual rule.

The Task Board records that Figma UI/UX is already complete. Only implementation of the existing Design System/reusable components is in scope.

## 3. Flutter architecture boundaries

Follow the Architecture v1.0.1 application layers:

| Layer | Responsibility | Boundary |
|---|---|---|
| Presentation | Screens, widgets, navigation, forms, visual rendering. | No business persistence or domain rules hidden in widgets. |
| Application / State | Bloc/Cubit, user-action orchestration, UI state and use-case invocation. | State management does not replace Backend validation. |
| Domain | Client models, UX validation, feature use-case abstractions. | Client-side validation is advisory; server validation is authoritative. |
| Data / Integrations | Repositories, API clients, Firebase adapters, Drift database, DTO mapping. | No FCM server credentials or privileged Firebase Admin SDK in the app. |

Shared UI components should render inputs/state and report user interaction. They should not make network/database calls, perform hidden business mutations, decide Booking eligibility, or own authorization.

Use Bloc/Cubit conventions for application state. Keep design tokens and reusable components in the shared UI/core layer, with feature-specific composition under the relevant Flutter feature.

## 4. Shared Design System implementation

The `SH-DS-01` deliverable includes:

- Flutter theme and semantic theme roles.
- Typography styles and hierarchy matching Figma.
- Color tokens from the approved design.
- Spacing/layout tokens and shared dimensions.
- Reusable form fields and input decorations.
- Buttons and approved variants/states.
- Cards and shared content containers.
- Dialogs and confirmation surfaces.
- Loading, empty, and error states.
- RTL support and accessibility labels/semantics.
- A preview/demo screen showing the reusable components for visual review.

Centralize tokens rather than scattering literal values through feature widgets. Reuse a component when its design and interaction contract are genuinely shared; do not force feature-specific layouts into a highly configurable generic widget that obscures the Figma design.

### Component state consistency

Shared components should handle their documented states consistently, such as:

- Enabled / disabled.
- Loading / busy.
- Validation error.
- Empty content.
- General error and retry affordance when the feature supports retry.
- Read-only / immutable presentation where relevant.

Do not assume all components need every state. Follow the approved design and the relevant feature behavior.

## 5. Arabic localization and RTL

### MVP language and direction

- Arabic is the only MVP UI language.
- Right-to-left layout is required across supported screens.
- English UI is deferred; do not add a partially translated English mode as an unapproved MVP feature.
- User-facing validation messages should explain what is invalid and how to correct it, consistent with SRS usability requirements.
- Backend error codes remain stable machine-readable English codes; user-facing error messages may be Arabic under the shared API contract.

### RTL implementation guidance

- Use Flutter directionality-aware layout primitives rather than hard-coded left/right assumptions.
- Use start/end alignment and directional padding/margins.
- Mirror only directional elements whose meaning changes with reading/navigation direction; do not mirror logos or non-directional artwork without design guidance.
- Verify back/forward affordances, navigation arrows, progress order, breadcrumbs/step order, list alignment, form labels, and icon placement against the approved Figma.
- Check mixed Arabic/Latin content (such as email addresses, phone numbers, IDs, prices, or technical labels) for correct text direction and readability.
- Numeric formats, currency display, and date/time formatting must follow the approved product/API conventions; do not alter stored values to compensate for UI direction.

### Text and resource management

- Keep user-facing Arabic copy in centralized localization/resource files rather than duplicating literals across screens.
- Reuse approved wording and validation messages consistently.
- Do not hard-code English backend codes as visible UI text.
- Preserve server field-error meaning when mapping errors to Arabic field-level messages.
- Do not translate or rename domain/API identifiers in a way that changes their technical contract.

## 6. Accessibility and interaction semantics

The Design System work item requires accessibility labels. At minimum:

- Provide meaningful semantic labels for icon-only buttons and interactive controls.
- Maintain a logical TalkBack traversal order aligned with the visual RTL flow.
- Ensure labels are associated with their form controls and validation feedback.
- Do not communicate status or validation solely through color; use text/semantics as well.
- Verify focusability and enabled/disabled semantics for reusable components.
- Preserve text legibility and interaction affordances from the approved Figma.

Do not claim full WCAG conformance from these checks; no such formal conformance target is established by the current project references.

## 7. Feature integration principles

- Feature screens compose shared components but retain their feature-specific behavior and state.
- Forms display clear field-level messages based on feature validation/API errors.
- Loading, error, empty, success, read-only and offline/stale states should use the shared component system where applicable.
- Booking and Provider actions must reflect the authoritative role/status rules; a visually enabled action is not permission.
- Read-only/closed Chat and immutable Reviews/replies must be visually represented without offering prohibited edit controls.
- Media selection controls must enforce the consumer feature's approved image count and attachability; Shared Media owns file storage, not the consumer's business limit.
- Offline indicators and last-sync labels should use shared status components while preserving the Offline context's stale-data semantics.

## 8. Platform and compatibility baseline

The MVP UI targets Android smartphones running Android 10 (API level 29) or later. iOS and tablets are outside MVP scope.

The minimum guaranteed/performance-tested baseline is smartphones with at least 3 GB RAM; this is not necessarily an installation block on lower-memory devices. Avoid implying tablet/iOS support through responsive layouts or QA claims unless the project scope is explicitly changed.

## 9. WBS and acceptance

Relevant WBS IDs — check the current Task Board for their human Owner, dependencies, deliverables, acceptance criteria, and status:

- `SH-DS-01` — Design System implementation from completed Figma.
- `SH-FL-01` — Flutter application foundation, routing, DI, Bloc/Cubit conventions, Arabic RTL app shell.
- Feature UI work such as `FL-AUTH-01`, `FL-PROV-01`, `FL-DISC-01`, `FL-BOOK-01`, `FL-BOOK-02`, `FL-CHAT-01`, `FL-REV-01`, `FL-NOTIF-01`, and `FL-MEDIA-01`.

### SH-DS-01 acceptance evidence

- Theme, typography, colors, spacing, reusable fields/buttons/cards/dialogs and loading/empty/error states match the supplied Figma.
- Shared components compile and are reusable by feature screens.
- A preview/demo screen is available.
- RTL and accessibility labels are supported.
- Visual review against supplied Figma is completed by the responsible human reviewer.

Automated widget tests and analyzer results support the gate, but they do not replace visual comparison against Figma.

## 10. Required verification scenarios

### Design fidelity and reuse

- Compare representative component states with approved Figma references.
- Verify token use is centralized and consistent.
- Verify components are reused without changing feature-specific layout/behavior.
- Check Loading, Empty, Error, Disabled, Validation and read-only states where applicable.
- Ensure no unapproved redesign, screen, brand change or feature behavior has been introduced.

### RTL and localization

- Run key screens in Arabic RTL.
- Verify alignment, padding, ordering, arrows, navigation, icons and mixed-direction text.
- Confirm no unintended English user-facing text remains in MVP flows, except appropriate technical values that are intentionally displayed.
- Verify field-level validation and server errors appear in clear Arabic.
- Ensure long Arabic labels/content do not overflow or clip in supported phone layouts.

### Accessibility and platform

- Verify meaningful semantic labels for icon-only controls.
- Check TalkBack order and control labels.
- Check status/error information is not color-only.
- Verify layout and interaction on the supported Android phone baseline, including Android 10/API 29+.
- Keep visual review and actual device/emulator evidence attached to the relevant WBS task.

## 11. Open / do-not-invent details

- This context does not contain the Figma token catalogue. Exact token values must be extracted from the approved design assets.
- Any unresolved Figma measurement/state/component variant requires design-owner clarification; do not guess.
- Exact app localization package/ARB file organization is an implementation choice, provided the shared rules above are respected.
- No formal WCAG certification target is established.
- No English MVP localization, tablet/iOS UI, or UI redesign is approved.

## 12. Change traceability

- **Architecture v1.0.1 EN:** Sections 3–6 (technology, Flutter layers and feature grouping).
- **SRS v2.1:** Section 12 (Arabic-only RTL, Android platform, usability and validation feedback).
- **Task Board v1.2:** Governance row noting Figma is complete; `SH-DS-01`, `SH-FL-01`, and relevant Flutter UI WBS items.
- **Handoff v1.0.1:** Section 2 (Figma completed; only Design System/reusable component implementation is in scope).
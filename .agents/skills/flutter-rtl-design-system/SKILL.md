---
name: flutter-rtl-design-system
description: Implements and reviews the Home Services Marketplace Flutter UI against approved Figma, Design System, Arabic-only localization, RTL, accessibility, and Android constraints. Use whenever creating or changing Flutter screens, widgets, forms, layout, themes, localization, navigation, or visual states.
---

# Flutter Arabic RTL & Design-System Implementation

Use this skill whenever implementing or reviewing Flutter UI, screens, widgets, forms, shared components, themes, navigation, Arabic localization, right-to-left layout, or visual behavior.

The Figma UI/UX is already complete. This skill is for faithful implementation, not design exploration or redesign.

## 1. Load approved UI context

Read:
- `/AGENTS.md` and `docs/agent/START_HERE.md`.
- `docs/agent/modules/cross-cutting/design-system-and-localization.md`.
- `docs/agent/ENGINEERING_STANDARDS.md` and `QUALITY_GATES.md`.
- The relevant Flutter feature module context and WBS task record.
- Relevant Figma screens/components and actual repository Design System source files.
- SRS v2.1 and Architecture v1.0.1 for supported platform, behavior, and layer constraints.

Inspect existing widgets, themes, typography, colors, spacing tokens, localization setup, and navigation before creating alternatives.

## 2. Non-negotiable UI constraints

- MVP UI is Arabic-only and RTL.
- Supported client target is Android smartphones on Android 10 / API 29 or later.
- Implement the completed Figma screens and approved Design System; do not redesign, add screens, change branding, or invent feature behavior.
- Extract exact colors, typography, dimensions, spacing, radii, shadows, iconography, and component variants from approved Figma/design assets or existing tokens. Never guess missing values.
- Use Flutter with the project's Bloc/Cubit architecture and established Presentation/Application/Domain/Data boundaries.
- UI validation improves usability; Flask remains authoritative for business validation and authorization.
- Do not add iOS, tablet, English-MVP, or new journey scope.

## 3. Implementation approach

1. Identify the WBS task, Owner, acceptance criteria, and relevant screen/user journey.
2. Map the screen to the approved Figma frame and existing shared components.
3. Identify whether a shared component/token already exists; reuse it where the interaction/design contract matches.
4. Keep widgets focused on rendering and user interaction. Do not put HTTP calls, persistence, authorization, or Booking business rules inside widgets.
5. Use Bloc/Cubit and repository/use-case conventions already present in the codebase.
6. Preserve loading, empty, validation, disabled, read-only, error, and retry states where required by the design and feature contract.
7. Keep feature-specific composition in its feature module; put genuinely reusable tokens/components in the shared UI layer.

Avoid both duplicated style literals and over-generalized widgets with so many options that they obscure the Figma design. Reuse only where meaningful.

## 4. Arabic and RTL details to inspect

Verify the full experience, not merely a right-aligned page:
- App locale/direction is Arabic/RTL using the repository's localization approach.
- Leading/trailing alignment, padding, row ordering, navigation direction, and screen transitions match the approved design.
- Directional icons (back/forward, arrows, progress indicators) use the correct direction; non-directional icons are not mirrored without reason.
- Mixed-direction values such as email addresses, URLs, phone numbers, IDs, and numeric technical strings remain readable and correctly isolated.
- Text fields, cursor movement, selection, keyboard actions, validation labels, and focus order work naturally in Arabic.
- Long Arabic strings, errors, helper text, and dynamic content do not clip or overflow in supported phone sizes.
- Dialogs, bottom sheets, snackbars, menus, and empty/error states are also RTL and visually consistent.
- Semantics and TalkBack labels are meaningful, particularly for icon-only controls. Do not rely on color alone for status/error communication.

Use the actual approved component and locale patterns found in the repository; do not introduce a second localization/theme mechanism.

## 5. Verification

Run checks required by the WBS DoD and Quality Gates, as applicable:
- `dart format` on changed Dart files.
- `flutter analyze`.
- Widget tests for rendering, validation, loading/error/disabled states, accessibility semantics, and user interaction.
- RTL-focused tests or widget inspections for alignment, order, mixed-direction values, and long content.
- Visual comparison against approved Figma references using emulator/device screenshots.
- Android 10/API 29+ compatibility/device check where the task requires it.

Report which checks were automated, which were visual/manual, the emulator/device details, and exact outcomes. A successful analyzer does not prove visual fidelity or correct RTL behavior.

## 6. Stop and escalate when

- A required Figma frame, component state, measurement, or token is missing or contradictory.
- The proposed UI change alters approved business behavior, role/permission decisions, navigation scope, or API contracts.
- A feature asks for a new screen/journey or redesign outside the assigned WBS and no human approval exists.
- The UI seems to require an API/data field that is not part of an approved contract.

State the exact frame, token, behavior, or contract gap and request the relevant human decision. Do not fill it with a guess.

## 7. Completion report

Report WBS ID/Owner, Figma frames/components implemented, shared tokens/components reused or added, changed files, analyzer/test commands and results, screenshots/device evidence, accessibility/RTL limitations, and any unresolved design decisions.

# Agent Skills — Team Setup and Usage

**Status:** Active team guidance  
**Baseline date:** 08 December 2026  
**Applies to:** Antigravity users working from this repository.

## 1. Purpose

This project uses shared workspace Skills to make common Agent behavior consistent across team members. Workspace Skills are committed to the repository under `.agents/skills/`; after a member pulls the repository and opens the repository root in Antigravity, Antigravity can discover the skills and activate relevant ones based on the user's request.

Skills are procedural helpers, not new sources of product or architecture authority. Always follow `/AGENTS.md`, `START_HERE.md`, the document authority hierarchy, canonical project references, and the exact WBS task record.

## 2. Skills committed to this repository

| Skill | Location | Intended use |
|---|---|---|
| WBS Task Workflow | `.agents/skills/wbs-task-workflow/SKILL.md` | Explain, plan, implement, or review a task from `TASK_REGISTER.md` using project dependencies, gates, module contexts, and completion reporting. |
| Simplify | `.agents/skills/simplify/SKILL.md` | Focused, behavior-preserving simplification of in-scope code when requested or when a clear low-risk cleanup is useful. |
| Superpowers Project Adapter | `.agents/skills/superpowers-project-adapter/SKILL.md` | Applies project-specific WBS, scope, gate, and team-ownership guardrails when upstream Superpowers is installed and relevant. |

### Automatic activation

Antigravity discovers the available skill names and descriptions when a conversation starts. It reads the full `SKILL.md` only when a skill is relevant to the request. Team members should not need to write a special prompt to activate a relevant project skill. A skill can also be invoked explicitly with its slash command, for example `/wbs-task-workflow` or `/simplify`, where supported by the Antigravity surface/version.

Open the repository root as the workspace. Do not open only a nested Flutter or Backend subfolder if you expect the repository-level `.agents/skills/` to be discovered.

## 3. Superpowers plugin — separate per-member installation

The upstream Superpowers project provides a broader set of development-methodology skills and an Antigravity plugin. This repository does **not** vendor or silently install the upstream plugin. Each team member must install it in their own Antigravity environment; committing this repository cannot automatically install a local plugin on another person's machine.

**Upstream repository:** https://github.com/obra/superpowers  
**Antigravity install command documented upstream:**

```bash
agy plugin install https://github.com/obra/superpowers
```

Each member should:
1. Pull the latest project repository and open its root in Antigravity.
2. In the local Antigravity environment, run the installation command above using the Antigravity CLI.
3. Check the Antigravity Customizations / Skills area and confirm that Superpowers skills appear.
4. Confirm the project Skills in Section 2 are also discovered.
5. Use the project adapter when Superpowers skills are activated.

The upstream repository states that rerunning the same install command updates the plugin. Coordinate updates across the team and verify the installed version in Antigravity; do not assume every member has the same version merely because they share this Git repository.

**Version/licence note:** The upstream `.antigravity-plugin/plugin.json` was inspected on 08 December 2026 and identified Superpowers version **7.0.2**, under the MIT License. This is the reviewed upstream version, not a promise that the install command pins that version or that future upstream releases preserve the same behavior. Review upstream changes before coordinated upgrades.

## 4. Recommended Superpowers usage in this project

Superpowers is useful as a set of optional engineering methods. Apply methods proportionately and always through `superpowers-project-adapter`.

| Upstream capability | Project recommendation |
|---|---|
| `brainstorming` | Use for genuinely new product ideas, unresolved requirements, or design choices. Do not reopen approved SRS, Scope, Architecture, or WBS decisions for an existing task. |
| `writing-plans` | Use for multi-step tasks. Keep the plan in the current session and integrate it with the runtime Task Execution Brief; do not create a plan file per WBS task by default. |
| `test-driven-development` | Prefer test-first for behavior that can be reliably tested. Do not force the ritual for generated code, config, visual-only work, or cases where a pre-code test is impractical; follow the task DoD and Quality Gates. |
| `systematic-debugging` | Strongly recommended for bugs, failing tests, build failures, and integration issues. Find and verify the root cause before changing code. |
| `verification-before-completion` | Strongly recommended before any completion claim. Fresh command output and direct evidence are required. |
| `requesting-code-review` / `receiving-code-review` | Use for substantial changes and before merge when the platform/repository process supports review. Verify reviewer comments against project sources and code. |
| `subagent-driven-development` | Optional only when Antigravity supports the required subagent tools and the work is genuinely separable. Preserve one accountable WBS Owner and do not delegate scope/security decisions. |
| `using-git-worktrees` / branch-finishing skills | Follow only the repository's approved branch/PR conventions. Do not invent a convention, commit to the default branch, or push/merge without authorization. |

### Where Superpowers must not overrule this project

- A request to understand or plan a task is read-only.
- A WBS task's approved record and canonical sources are the specification; do not start a new brainstorming interview when the requirement is already settled.
- Do not create `docs/superpowers/plans/` or one task-context file per WBS item by default.
- Do not autonomously resolve a product, architecture, data, API, security, billing, or scope decision that requires human approval.
- Do not continue through a failed dependency/gate, an irreversible action, a security-sensitive action, or a required human decision.
- Do not claim completion without the verification evidence required by `AGENTS.md` and `QUALITY_GATES.md`.
- The human task Owner and required reviewer retain acceptance authority.

## 5. Additional project-specific Skills worth considering later

Do not add a large catalogue of overlapping Skills. Add a new one only when the team repeatedly performs that workflow and the skill can be validated against project sources.

| Candidate | Priority | Why it may help |
|---|---|---|
| Firebase Security Rules & Authorization Review | High | Protects the approved Flutter direct-read allowlist, Firebase Auth identity, role/status checks, owner/participant isolation, and Emulator Gate. |
| API Contract & Integration Testing | High | Keeps Flask API envelopes, DTOs, idempotency, expectedVersion, pagination, and Flutter API client behavior aligned. |
| Flutter Arabic RTL & Design-System Implementation | Medium | Helps implement completed Figma screens with approved tokens/components, Arabic RTL, accessibility, and widget tests without redesign. |
| Offline Cache & Draft Safety Review | Medium | Protects SQLCipher/Keystore, owner_uid isolation, cache TTLs, explicit draft submission, and prohibition on automatic business-write replay. |

These are proposals only; they are not yet approved or installed Skills. Their requirements must continue to come from the canonical Architecture, SRS, Scope Baseline, and approved decisions.

## 6. Maintenance

- Keep shared Skills short and focused; move long supporting material into referenced files where useful.
- Update the project adapter when the approved WBS workflow, Quality Gates, or canonical architecture changes.
- Do not duplicate authoritative requirements or copy entire project specifications into Skills.
- Review third-party plugins before installation and after upstream upgrades. Never grant broad permissions or expose project secrets simply to enable a Skill.
- Record shared project Skills in Git. Record third-party plugin installation and version in each member's local Antigravity environment.

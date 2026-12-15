# Comparison with two reference frameworks

This framework started as a two-stage flow (analyse and specify, then build). It was then checked practice by practice against two published frameworks, and the gaps it found became the eight-step loop in [flow.md](flow.md). This page records that check.

References:
- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), Anthropic, 21 Aug 2026
- [AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle), AWS, 31 Jul 2025, with its [open-source adaptive workflows](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc), 29 Nov 2025

All three were read on 14 Dec 2026.

## Practice by practice

| Practice | Earlier two-stage flow | Anthropic AI-native SDLC | AWS AI-DLC | Verdict | In this framework |
|---|---|---|---|---|---|
| Stages | A. Analyse and specify, B. Build | Plan, Design, Build, Test, Deploy, Maintain, as a loop | Inception, Construction, Operations | Gap: no deploy or maintain stage, no loop back | Eight steps, ending in Learn, which feeds the next Intent |
| Intent | A product brief, not committed | `intent.md`, written with Claude, committed by the product owner | AI turns business intent into requirements in Mob Elaboration | Close | `templates/intent.md`, step 1, owner gate |
| Requirements | Capability list and acceptance criteria | `spec.md`, drafted by Claude under org skills, reviewed by the product owner | Requirements, user stories and units of work | Close | `templates/spec.md` with testable acceptance criteria, `CONTEXT.md` for domain terms, step 2, owner gate |
| Plan per change | ADRs for big choices only | Plan mode, then a committed `plan.md` before code | AI plans and asks clarifying questions, then builds after approval | Gap: no per-change plan or question step | Step 3: open questions first, then `plan.md`, owner gate |
| Human gates | Owner approves requirements and the final diff | A person approves every gate; hooks enforce gates | Approval at every decision point, with an audit trail | Partly: gates written down, not enforced | Four owner gates; approvals live in git as committed artifacts |
| Work size | Days, from a weekly plan | Each accepted artifact triggers the next stage | Bolts of hours to days; units of work in place of epics | Gap: no unit size | RICE backlog: phases, epics and tasks with effort in days |
| Depth by size | Every feature runs the whole analysis | Not stated | AI proposes which stages to run and how deep; a person approves | Adopt | "Depth by size" in flow.md: small fixes start at Plan |
| Tests and evals | Evals first, tests first, verify step | Each session checks its own work; evals run in CI when agent config changes | AI writes tests during Construction | Strong; add CI | Steps 4 and 5; `.github/workflows/ci.yml` |
| Review | Review agents, then the owner | Claude reviews PRs against `REVIEW.md`; the author agent never approves its own code | Mob Construction | Close; add `REVIEW.md` | `templates/REVIEW.md`, step 6; the author never approves its own work |
| Enforcement | Skills, `CLAUDE.md`, standard hooks | Skills are advisory; pair each policy with a hook; keep `CLAUDE.md` under a page | Rules and steering files | Gap: data rules rested on a skill | `.claude/hooks/privacy_guard.py`, a PreToolUse hook that blocks private terms |
| CI and deploy | None | Headless runs in CI; a release manager authorises production | Infrastructure as code and deployments in Operations | Gap: no CI | CI runs the tests on every push and pull request. Deploy is project-specific and not in this repo |
| Maintain | None | Monitoring finds a problem; Claude writes it back as a new `intent.md` | Operations carries the context forward | Gap: no learn step | Step 8: the task log and the backlog are renewed after every change |
| Metrics | Delegation log, exam score | First-pass success, change failure rate, DORA metrics, review time | Not stated | Gap, now closed | The task log records the four DORA metrics' fields, first-pass success and review minutes ([dora.md](dora.md)) |
| Local models | A local worker for routine tasks, a fallback model | Not covered | Not covered | Beyond both | `delegate-local`, `local-model-ops`, `local-worker` agent; another agent always reviews local output |

## What this framework does not cover yet

- **Deploy and operations.** Neither a release process nor monitoring is in the templates. Projects add their own, and findings from them enter at step 8.
- **EU DORA compliance.** [dora.md](dora.md) maps the framework to the Digital Operational Resilience Act. It supports change management, development and the audit trail; incident handling, resilience testing and the register of ICT third-party providers stay with the financial entity.
- **Mob sessions.** AI-DLC's Mob Elaboration and Mob Construction assume a team in the room. This framework is written for one owner with agents; a team would run steps 1 to 3 together.
- **Use on a real project.** The flow has not yet run end to end. Results will be added as it does.

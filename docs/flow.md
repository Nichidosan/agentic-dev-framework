# The flow

## What counts as agentic development

Development is agentic when a model works in a loop toward a goal it was given: it chooses its next step, uses tools on the real project (files, shell, tests, git), checks the result against something objective, and keeps going until the goal is met or a person stops it. People set the goal, approve the gates and own the judgment calls.

| Activity | Agentic? |
|---|---|
| Claude Code plans a change, edits files, runs the tests and fixes failures | Yes |
| A worker agent takes a scoped task, edits files, runs the tests and returns a diff | Yes |
| A headless run in CI that reviews a pull request or fixes a failing check | Yes |
| Autocomplete, or pasting a chat answer into the code | No, assisted |
| A script that calls a model once with fixed inputs | No, a workflow step |
| An agent that edits code with no tests or other check | Agentic in form, poor practice |

## Steps and gates

| Step | What happens | Artifact | Gate |
|---|---|---|---|
| 1. Intent | Claude drafts why the change matters and who gains, with the owner | `intent.md` | Owner approves |
| 2. Spec | Requirements, constraints, open points marked as open, testable acceptance criteria | `spec.md`, `CONTEXT.md` | Owner approves |
| 3. Plan | Claude asks its open questions first, then writes the plan in plan mode | `plan.md`, ADRs | Owner approves |
| 4. Build | Tests first, then code. Routine, checkable tasks may go to the local worker | Code, tests | |
| 5. Verify | Tests, evals, lint, types, security; CI repeats the tests | Verify report | |
| 6. Review | Review agents check the diff against `REVIEW.md` | Review notes | |
| 7. Merge | Pull request merged after the owner's approval | Commit | Owner approves |
| 8. Learn | Task log gets first-pass success and review minutes; backlog re-scored | `BACKLOG.md`, `ARCHIVE.md` | |

## Depth by size

| Change | Steps |
|---|---|
| Typo, config value, one-line fix | 3 (short plan), 4, 5, 7 |
| Bug fix | 3 to 8 |
| Feature | 1 to 8 |
| New project | 1 to 8, plus a first ADR set and `CONTEXT.md` |

## Rules

1. Each gate is approved by a person. An approval from another agent does not count.
2. The author of a change never approves it. The local worker never reviews its own output.
3. Policies that must hold are hooks; skills and `CLAUDE.md` guide, hooks enforce.
4. Private terms stay in the project's uncommitted `.claude/private-terms.txt`; the privacy hook blocks them in files and commands.
5. Nothing is pushed without the owner's approval.
6. Work typed by hand into a model's chat page is logged as assisted.

## Mapping to other frameworks

| This flow | Anthropic AI-native SDLC | AWS AI-DLC |
|---|---|---|
| 1. Intent | Plan (`intent.md`) | Inception |
| 2. Spec | Design (`spec.md`) | Inception (requirements, units of work) |
| 3. Plan | Build: plan mode, `plan.md` | Construction: plan and clarifying questions |
| 4. Build, 5. Verify | Build, Test | Construction |
| 6. Review, 7. Merge | Deploy: review against `REVIEW.md`, gates | Construction, Operations |
| 8. Learn | Maintain: findings become a new `intent.md` | Operations |

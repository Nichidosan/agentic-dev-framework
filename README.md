# Agentic development framework

A working method for building software with Claude Code as the orchestrator and an optional local model as a worker for routine tasks. It holds the flow, the gates, the review rules, the project skills, a privacy hook and a RICE backlog, as files a project can copy.

**Status: draft, 14 Dec 2026.** The tests in `tests/` pass. The flow has not yet been used end to end on a project; results will be added here as it is.

## The flow

![Detailed flow: eight steps, four owner gates, the ECC v2.2.3 skills and agents at each step, the hooks that enforce, and the local Qwen4 worker](docs/flow.png)

The diagram's source is [docs/flow-source.html](docs/flow-source.html).

Every change runs the same loop. Claude proposes which steps a change needs, and the owner approves that before work starts. Small fixes start at Plan.

| Step | Output | Owner gate |
|---|---|---|
| 1. Intent | `intent.md`: the problem, who gains, what success looks like | Yes |
| 2. Spec | `spec.md` with testable acceptance criteria; `CONTEXT.md` for domain terms | Yes |
| 3. Plan | Open questions answered, then `plan.md`; an ADR for each hard-to-reverse choice | Yes |
| 4. Build | Tests first. Claude Code writes the code, or hands a routine task to the local worker | |
| 5. Verify | Tests, evals and the CI check pass | |
| 6. Review | Review agents work from `REVIEW.md`; the author agent never approves its own work | |
| 7. Merge | Pull request merged; nothing is pushed without approval | Yes |
| 8. Learn | Task log updated; the RICE backlog is re-scored | |

Full description, with what counts as agentic development: [docs/flow.md](docs/flow.md). How it was checked against Anthropic's AI-native SDLC and AWS AI-DLC, practice by practice, and what it does not cover yet: [docs/reference-comparison.md](docs/reference-comparison.md). DORA metrics, and how the flow supports the EU Digital Operational Resilience Act for banking projects: [docs/dora.md](docs/dora.md).

## What is in the repo

| Path | Purpose |
|---|---|
| `templates/` | `CLAUDE.md`, `REVIEW.md`, `intent.md`, `spec.md`, `plan.md`, `CONTEXT.md`, `BACKLOG.md`, `ARCHIVE.md`, `TASK-LOG.md` to copy into a project |
| `.claude/settings.json` | Wires the privacy hook and sets permissions |
| `.claude/hooks/privacy_guard.py` | PreToolUse hook: blocks writes, edits and commands that contain a term from the project's own, uncommitted `.claude/private-terms.txt` |
| `.claude/skills/` | `backlog-rice`, `delegate-local`, `local-model-ops`, `publish-runs` |
| `.claude/agents/local-worker.md` | A subagent that only hands scoped tasks to the local model |
| `scripts/rice.py` | Scores, sorts and archives backlog tasks |
| `scripts/start-local-model.sh` | Starts llama-server for the local worker, bound to loopback |
| `config/local-model.env.example` | Endpoint settings for Qwen Code and other OpenAI-compatible clients |
| `.github/workflows/ci.yml` | Runs the tests on every push and pull request |

## Use it in a project

1. Copy `templates/`, `.claude/` and `scripts/rice.py` into the project.
2. Write the project's private terms, one per line, in `.claude/private-terms.txt`. It is in `.gitignore`.
3. Fill in `CLAUDE.md` and `REVIEW.md` for the project.
4. Start each piece of work from `BACKLOG.md`: `python3 scripts/rice.py checklist BACKLOG.md`.

## Built with

[Claude Code](https://claude.com/claude-code) and [ECC](https://github.com/affaan-m/ECC) v2.2.3. The local worker setup is measured in [Local LLM for Coding Testing Lab](https://github.com/Nichidosan/local-llm-for-coding-testing-lab).

## References

- [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), Anthropic, Aug 2026
- [AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle), AWS, Jul 2025, and its [adaptive workflows](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc), Nov 2025
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic, Dec 2024

MIT licence.

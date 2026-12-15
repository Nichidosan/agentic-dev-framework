# Project rules

<!-- Keep this under one page. Add a rule when Claude makes the same mistake twice. -->

- Flow: follow docs/flow.md. Propose which steps a change needs; wait for the owner's approval at each gate.
- Artifacts: intent.md, spec.md, plan.md and CONTEXT.md live in docs/ and are committed.
- Tests first. Run the verify step before each commit.
- Review: work from REVIEW.md. Never approve your own change.
- Local worker: hand only routine, checkable tasks to it through the delegate-local skill. Check its diff like any other.
- Privacy: never write a term from .claude/private-terms.txt into a file, commit or command. The hook blocks it.
- Pushing: never push without the owner's approval.
- Backlog: after every major change, run the backlog-rice skill: show the backlog with tick boxes, tick what is done, re-score.
- Task log: after every change, add its row to the task log (TASK-LOG.md), with the DORA metrics' fields.
- Model providers: <list every external model provider this project sends code or data to, for example Anthropic for Claude Code; "none" for the local worker>.
- Financial entity projects: spec.md lists the entity's security requirements and REVIEW.md checks them (docs/dora.md).

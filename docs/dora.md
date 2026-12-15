# DORA in this framework

"DORA" names two different things, and a team building banking software needs both.

1. **DORA metrics** (DevOps Research and Assessment): four measures of software delivery. Anthropic's AI-native SDLC playbook asks teams to track them.
2. **DORA, the EU Digital Operational Resilience Act**: [Regulation (EU) 2022/2554](https://eur-lex.europa.eu/eli/reg/2022/2554/oj), which has applied to EU financial entities since 17 January 2025. It sets rules for ICT risk management, ICT incidents, resilience testing and ICT third-party risk. Its technical standard on the ICT risk management framework, [Delegated Regulation (EU) 2024/1774](https://eur-lex.europa.eu/eli/reg_del/2024/1774/oj), covers ICT project management, systems development and change management in detail.

This page shows how the framework records the first and supports the second. It is not legal advice. Using the framework does not make a financial entity compliant; the entity's own ICT risk management framework decides what it must do.

## 1. DORA metrics

Every change gets one row in the task log ([`templates/TASK-LOG.md`](../templates/TASK-LOG.md)), written at step 8, Learn. The four measures come from those rows.

| Metric | Measures | From the task log |
|---|---|---|
| Deployment frequency | How often changes reach production | Count of rows with a deploy date, per week |
| Lead time for changes | Time from first commit to production | Deploy date minus first-commit date, median |
| Change failure rate | Share of deployments that cause a failure needing a fix or rollback | Rows marked as failed, divided by rows deployed |
| Time to restore | Time from a production failure to the fix | Restore time on failed rows, median |

Two more columns come from the framework itself: **first-pass success** (the change passed step 5, Verify, without rework) and **review minutes** (owner time at the gates). Both show whether agent work saves time, or only moves it to review.

Projects without a production deploy (labs, prototypes) record merge in place of deploy and say so.

## 2. EU DORA: what the framework supports

| DORA area | What the regulation expects, in short | What this framework provides | What the project or entity still has to do |
|---|---|---|---|
| ICT risk management (Chapter II) | A documented ICT risk management framework, with protection and prevention controls, including ICT change management (Article 9) | A written flow with owner gates; rules in `CLAUDE.md`; policies enforced by hooks | Fit the flow into the entity's own ICT risk management framework and get it approved there |
| ICT systems development (Delegated Regulation 2024/1774) | Requirements, including security requirements, specified and approved before development; systems tested and approved before first use and before changes reach production; protection against unintended or deliberate alteration | `spec.md` with acceptance criteria approved at gate 2; evals and tests first; CI on every push; review by a different agent against `REVIEW.md`; the privacy hook | Add the entity's security requirements to `spec.md` and `REVIEW.md`; separate test and production environments |
| ICT change management (Delegated Regulation 2024/1774) | Changes recorded, tested, assessed, approved, implemented and verified in a controlled way | Every change runs steps 3 to 8: `plan.md`, tests, verify report, review notes, owner approval at gate 4, and git history as the record | Link the pull request to the entity's change ticket; define rollback for each deploy |
| ICT-related incidents (Chapter III) | Detect, classify, record and report ICT-related incidents | Not covered. Step 8 turns a production failure into a new `intent.md` and a backlog task | The entity's incident process; the task log's failed and restore columns feed it |
| Resilience testing (Chapter IV) | A testing programme, including threat-led penetration testing for some entities | Unit tests, evals and CI only | The entity's testing programme |
| ICT third-party risk (Chapter V) | Manage the risk of ICT third-party service providers: a register of contracts, contract terms, exit strategies | Each model provider is listed in the project's `CLAUDE.md`. A local model can do the routine work, so code need not leave the machine, and the work does not depend on one cloud provider | Add cloud AI providers, including Anthropic for Claude Code, to the register of information; review their terms; keep an exit plan, which the local model path helps with |
| Logging and audit trail | Records that show what changed, who approved it and why | `intent.md`, `spec.md`, `plan.md`, ADRs, verify reports and review notes in git; ECC's `governance-capture` hook; the task log | Keep the records for the entity's retention period |

## 3. Rules added to the flow

1. Step 8 writes one task-log row per change, with the four DORA metrics' fields.
2. For a project that runs in a financial entity, `spec.md` lists the entity's security requirements, and `REVIEW.md` checks them.
3. The project's `CLAUDE.md` names every external model provider the project uses.
4. A production failure is logged with its restore time and becomes a backlog task at step 8.

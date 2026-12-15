# Task log

One row per change, written at step 8 (Learn). Dates as YYYY-MM-DD. The four DORA metrics come from these rows (see docs/dora.md in the framework).

| Task | Track | Size | First commit | Merged | Deployed | First-pass success | Review minutes | Failed in production | Restore time |
|---|---|---|---|---|---|---|---|---|---|
| T1 | cloud or local | typo, bug, feature, project | | | | yes / no | | yes / no | hours |

- **Track:** cloud when Claude Code wrote the change, local when the local worker did.
- **Deployed:** empty for projects without production; write "merge only" in place of a date.
- **First-pass success:** the change passed step 5, Verify, with no rework.
- **Review minutes:** the owner's time at the gates for this change.

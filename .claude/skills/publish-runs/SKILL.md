---
name: publish-runs
description: Turn the delegation log and model runs into a public summary. Use at the end of a run period, only when the owner asks.
---

# Publish runs

1. Read `logs/delegation-log.csv`. Keep only tasks on public code.
2. Summarise: tasks by type, first-pass success, accepted / edited / rejected, median minutes, review minutes.
3. Run `python3 .claude/hooks/privacy_guard.py --scan <draft files>`. It names files and term numbers, never the terms. Remove every hit, and check by eye for names, paths and hostnames.
4. Show the draft to the owner. Push nothing until the owner approves.

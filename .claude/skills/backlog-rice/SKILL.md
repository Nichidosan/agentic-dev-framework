---
name: backlog-rice
description: Keep the project's RICE backlog current and show it after every major change. Use after each merged change or finished task, at the end of each phase, and when the owner asks what to do next.
---

# Backlog with RICE

The backlog is its own artifact, kept apart from plans, specs and review documents. It is either a shared spreadsheet (preferred where the team has one) or `BACKLOG.md` with `ARCHIVE.md` in the repo (templates in `templates/`, scored by `scripts/rice.py`).

Columns: Done (tick box), ID, Task, Status, RICE, Track (Cloud / Local / Owner), Phase, Epic, Reach, Impact, Confidence, Effort (days). RICE = Reach x Impact x Confidence / Effort, worked out by formula or by `rice.py`, never typed.

## After every major change
1. Show the owner the backlog: the open tasks the change touched, then the top five by RICE, each with its tick box.
2. Write the change's row in the task log (`templates/TASK-LOG.md`): track, size, dates, first-pass success, review minutes, and for production changes whether it failed and the restore time.
3. Ask which tasks are done. Tick those, and move them to the Done list with the date (`python3 scripts/rice.py done BACKLOG.md ARCHIVE.md <ID>` for the file form).
4. Update the Status of tasks the change started or blocked.
5. Add each new task the change revealed, with its Phase, Epic, Track and the four RICE inputs. Say which numbers are first estimates.
6. Re-sort by RICE (`python3 scripts/rice.py rescore BACKLOG.md` for the file form).

## At the end of a phase
Re-score every open task in the next phase, split any task over 3 days, drop tasks that no longer serve the intent (move them to Done marked "Dropped"), and ask the owner to approve the new order.

## Scales
Reach 1 to 10 (later tasks, sessions or users served next quarter) · Impact 3, 2, 1, 0.5, 0.25 · Confidence 100%, 80%, 50% · Effort in working days, above 0.

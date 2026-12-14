"""Score, sort, tick off and archive backlog tasks with RICE.

RICE = Reach x Impact x Confidence / Effort.

    python3 scripts/rice.py rescore BACKLOG.md            # fill the RICE column, sort high first
    python3 scripts/rice.py done BACKLOG.md ARCHIVE.md F3 # move task F3 to the archive with today's date
    python3 scripts/rice.py checklist BACKLOG.md          # print open tasks as tick boxes by phase and epic

Standard library only. The backlog is the first Markdown table whose header starts with "| ID |".
"""
import argparse
import datetime
import sys
from pathlib import Path

COLUMNS = ["ID", "Task", "Phase", "Epic", "Track", "Reach", "Impact", "Confidence", "Effort", "RICE"]


def score(reach, impact, confidence, effort):
    return reach * impact * confidence / effort


def parse_confidence(text):
    text = text.strip()
    value = float(text[:-1]) / 100 if text.endswith("%") else float(text)
    if not 0 < value <= 1:
        raise ValueError(f"confidence must be in (0, 1] or (0%, 100%]: {text!r}")
    return value


def parse_effort(text):
    value = float(text)
    if value <= 0:
        raise ValueError(f"effort must be above 0: {text!r}")
    return value


def fmt(value):
    return f"{value:.1f}".rstrip("0").rstrip(".") if value != int(value) else str(int(value))


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _row(cells):
    return "| " + " | ".join(cells) + " |"


def _find_table(text):
    """Return (lines, header index, first row index, end index) of the backlog table."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("| ID |"):
            if _cells(line) != COLUMNS:
                raise ValueError(f"backlog header must be: {_row(COLUMNS)}")
            end = i + 2
            while end < len(lines) and lines[end].startswith("|"):
                end += 1
            return lines, i, i + 2, end
    raise ValueError("no backlog table found (a header starting with '| ID |')")


def _scored(cells):
    reach, impact = float(cells[5]), float(cells[6])
    value = score(reach, impact, parse_confidence(cells[7]), parse_effort(cells[8]))
    return cells[:9] + [fmt(value)], value


def rescore(text):
    lines, head, first, end = _find_table(text)
    rows = [_scored(_cells(l)) for l in lines[first:end]]
    rows.sort(key=lambda r: r[1], reverse=True)
    out = lines[:first] + [_row(c) for c, _ in rows] + lines[end:]
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def mark_done(backlog, archive, task_id, day):
    lines, head, first, end = _find_table(backlog)
    for i in range(first, end):
        cells = _cells(lines[i])
        if cells[0] == task_id:
            scored, _ = _scored(cells)
            del lines[i]
            new_backlog = "\n".join(lines) + ("\n" if backlog.endswith("\n") else "")
            entry = _row([day, scored[0], scored[1], scored[2], scored[3], scored[4], scored[9]])
            new_archive = archive.rstrip("\n") + "\n" + entry + "\n"
            return new_backlog, new_archive
    raise KeyError(task_id)


def checklist(text):
    lines, head, first, end = _find_table(text)
    out, phase, epic = [], None, None
    rows = sorted((_scored(_cells(l)) for l in lines[first:end]), key=lambda r: (_cells_phase(r[0]), -r[1]))
    for cells, value in rows:
        if cells[2] != phase:
            phase, epic = cells[2], None
            out.append(f"Phase {phase}")
        if cells[3] != epic:
            epic = cells[3]
            out.append(f"  {epic}")
        out.append(f"    - [ ] {cells[0]} {cells[1]} (RICE {fmt(value)}, {cells[4]})")
    return "\n".join(out) + "\n"


def _cells_phase(cells):
    try:
        return float(cells[2])
    except ValueError:
        return float("inf")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rescore")
    r.add_argument("backlog", type=Path)
    d = sub.add_parser("done")
    d.add_argument("backlog", type=Path)
    d.add_argument("archive", type=Path)
    d.add_argument("task_id", nargs="+")
    c = sub.add_parser("checklist")
    c.add_argument("backlog", type=Path)
    args = p.parse_args(argv)

    if args.cmd == "rescore":
        args.backlog.write_text(rescore(args.backlog.read_text()))
    elif args.cmd == "done":
        backlog, archive = args.backlog.read_text(), args.archive.read_text()
        today = datetime.date.today().isoformat()
        for task_id in args.task_id:
            backlog, archive = mark_done(backlog, archive, task_id, today)
        args.backlog.write_text(backlog)
        args.archive.write_text(archive)
    else:
        sys.stdout.write(checklist(args.backlog.read_text()))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""PreToolUse hook: block writes, edits and shell commands that contain a private term.

Terms live in .claude/private-terms.txt in the project, one per line, and that file is
never committed (see .gitignore). Lines starting with '#' are comments. A line
'path:<text>' blocks any tool input that mentions that path. Matching ignores case.

As a command, `privacy_guard.py --scan FILE...` lists files that contain a term, by term
number only, and exits 1 if any do.

Exit 0 lets the tool run. Exit 2 blocks it and tells Claude why on stderr, without
repeating the term. Input that cannot be read blocks too (fail closed).
"""
import json
import os
import sys
from pathlib import Path

CHECKED_FIELDS = ("content", "new_string", "command", "file_path", "notebook_path", "new_source")


def load_terms(project_dir):
    path = Path(project_dir) / ".claude" / "private-terms.txt"
    if not path.is_file():
        return []
    terms = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        terms.append(line[5:].strip() if line.startswith("path:") else line)
    return [t.lower() for t in terms if t]


def texts(tool_input):
    for key in CHECKED_FIELDS:
        value = tool_input.get(key)
        if isinstance(value, str):
            yield value
    for edit in tool_input.get("edits", []) or []:
        if isinstance(edit, dict) and isinstance(edit.get("new_string"), str):
            yield edit["new_string"]


def scan(paths):
    terms = load_terms(os.environ.get("CLAUDE_PROJECT_DIR", "."))
    found = 0
    for p in paths:
        low = Path(p).read_text(errors="replace").lower()
        for n, term in enumerate(terms, 1):
            if term in low:
                print(f"{p}: private term #{n}")
                found += 1
    return 1 if found else 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--scan":
        return scan(sys.argv[2:])
    try:
        event = json.loads(sys.stdin.read())
        tool_input = event.get("tool_input") or {}
    except (json.JSONDecodeError, AttributeError):
        print("privacy guard: could not read the hook input, so the call is blocked", file=sys.stderr)
        return 2
    terms = load_terms(os.environ.get("CLAUDE_PROJECT_DIR", "."))
    if not terms:
        return 0
    for text in texts(tool_input):
        low = text.lower()
        for n, term in enumerate(terms, 1):
            if term in low:
                print(f"privacy guard: blocked, the input contains private term #{n} from "
                      ".claude/private-terms.txt. Remove it or use a neutral name.", file=sys.stderr)
                return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

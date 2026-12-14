"""Tests for .claude/hooks/privacy_guard.py, a PreToolUse hook."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude" / "hooks" / "privacy_guard.py"


def run(event, terms_dir):
    return subprocess.run(
        [sys.executable, str(HOOK)],
        input=json.dumps(event),
        capture_output=True,
        text=True,
        env={"CLAUDE_PROJECT_DIR": str(terms_dir), "PATH": "/usr/bin:/bin"},
    )


def make_terms(tmp_path, lines):
    d = tmp_path / ".claude"
    d.mkdir()
    (d / "private-terms.txt").write_text("\n".join(lines) + "\n")
    return tmp_path


def test_blocks_write_with_private_term(tmp_path):
    root = make_terms(tmp_path, ["# comment", "Acme Bank"])
    r = run({"tool_name": "Write", "tool_input": {"file_path": "a.md", "content": "Notes for acme bank"}}, root)
    assert r.returncode == 2
    assert "private term" in r.stderr
    assert "Acme Bank" not in r.stderr  # the hook never echoes the term itself


def test_blocks_edit_new_string(tmp_path):
    root = make_terms(tmp_path, ["Acme Bank"])
    r = run({"tool_name": "Edit", "tool_input": {"file_path": "a.md", "old_string": "x", "new_string": "ACME BANK"}}, root)
    assert r.returncode == 2


def test_blocks_git_commit_message(tmp_path):
    root = make_terms(tmp_path, ["Acme Bank"])
    r = run({"tool_name": "Bash", "tool_input": {"command": "git commit -m 'fix for Acme Bank'"}}, root)
    assert r.returncode == 2


def test_allows_clean_write(tmp_path):
    root = make_terms(tmp_path, ["Acme Bank"])
    r = run({"tool_name": "Write", "tool_input": {"file_path": "a.md", "content": "Generic notes"}}, root)
    assert r.returncode == 0


def test_allows_when_no_terms_file(tmp_path):
    r = run({"tool_name": "Write", "tool_input": {"file_path": "a.md", "content": "anything"}}, tmp_path)
    assert r.returncode == 0


def test_blocks_write_to_private_path(tmp_path):
    root = make_terms(tmp_path, ["path:private/"])
    r = run({"tool_name": "Write", "tool_input": {"file_path": "/repo/docs/x.md", "content": "see private/kb/notes.md"}}, root)
    assert r.returncode == 2


def test_bad_json_fails_closed(tmp_path):
    r = subprocess.run([sys.executable, str(HOOK)], input="not json", capture_output=True, text=True,
                       env={"CLAUDE_PROJECT_DIR": str(tmp_path), "PATH": "/usr/bin:/bin"})
    assert r.returncode == 2


def test_scan_reports_files_with_terms_by_number(tmp_path):
    root = make_terms(tmp_path, ["Acme Bank", "Secret Project"])
    clean = tmp_path / "clean.md"
    clean.write_text("nothing here")
    dirty = tmp_path / "dirty.md"
    dirty.write_text("about the secret project")
    r = subprocess.run([sys.executable, str(HOOK), "--scan", str(clean), str(dirty)], capture_output=True, text=True,
                       env={"CLAUDE_PROJECT_DIR": str(root), "PATH": "/usr/bin:/bin"})
    assert r.returncode == 1
    assert "dirty.md: private term #2" in r.stdout
    assert "clean.md" not in r.stdout
    assert "Secret Project" not in r.stdout + r.stderr


def test_scan_clean_files_exit_zero(tmp_path):
    root = make_terms(tmp_path, ["Acme Bank"])
    f = tmp_path / "a.md"
    f.write_text("fine")
    r = subprocess.run([sys.executable, str(HOOK), "--scan", str(f)], capture_output=True, text=True,
                       env={"CLAUDE_PROJECT_DIR": str(root), "PATH": "/usr/bin:/bin"})
    assert r.returncode == 0

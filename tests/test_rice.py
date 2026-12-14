"""Tests for scripts/rice.py: score, sort, tick off and archive backlog tasks."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import rice  # noqa: E402

BACKLOG = """# Backlog

Some intro text that must survive.

| ID | Task | Phase | Epic | Track | Reach | Impact | Confidence | Effort | RICE |
|---|---|---|---|---|---|---|---|---|---|
| A1 | Low task | 1 | Setup | Cloud | 2 | 1 | 50% | 2 | |
| A2 | High task | 1 | Setup | Local | 10 | 2 | 80% | 0.5 | |

Notes after the table stay too.
"""

ARCHIVE = """# Archive

| Done | ID | Task | Phase | Epic | Track | RICE |
|---|---|---|---|---|---|---|
"""


def test_score_is_reach_times_impact_times_confidence_over_effort():
    assert rice.score(10, 2, 0.8, 0.5) == pytest.approx(32.0)


def test_confidence_accepts_percent_text():
    assert rice.parse_confidence("80%") == pytest.approx(0.8)
    assert rice.parse_confidence("0.5") == pytest.approx(0.5)


@pytest.mark.parametrize("bad", ["0", "-1"])
def test_effort_must_be_positive(bad):
    with pytest.raises(ValueError):
        rice.parse_effort(bad)


def test_rescore_fills_rice_and_sorts_high_first():
    out = rice.rescore(BACKLOG)
    rows = [l for l in out.splitlines() if l.startswith("| A")]
    assert rows[0].startswith("| A2 ") and rows[0].rstrip().endswith("| 32 |")
    assert rows[1].startswith("| A1 ") and rows[1].rstrip().endswith("| 0.5 |")


def test_rescore_keeps_text_around_the_table():
    out = rice.rescore(BACKLOG)
    assert "Some intro text that must survive." in out
    assert "Notes after the table stay too." in out


def test_done_moves_row_to_archive_with_date():
    backlog, archive = rice.mark_done(BACKLOG, ARCHIVE, "A2", "2026-12-14")
    assert "| A2 |" not in backlog
    assert "| A1 |" in backlog
    assert "| 2026-12-14 | A2 | High task | 1 | Setup | Local | 32 |" in archive


def test_done_unknown_id_raises():
    with pytest.raises(KeyError):
        rice.mark_done(BACKLOG, ARCHIVE, "Z9", "2026-12-14")


def test_checklist_groups_open_tasks_by_phase_and_epic():
    text = rice.checklist(rice.rescore(BACKLOG))
    assert "Phase 1" in text and "Setup" in text
    assert text.index("A2") < text.index("A1")
    assert "- [ ] A2 High task (RICE 32, Local)" in text


@pytest.mark.parametrize("bad", ["0%", "120%", "1.5"])
def test_confidence_out_of_range_raises(bad):
    with pytest.raises(ValueError):
        rice.parse_confidence(bad)

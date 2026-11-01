"""D-068: the reconciliation of the RCB record against gov.pl's list.

The list page below is shaped after the two pages read on 2026-11-01 (titles
verbatim); the first run on the host must be checked against the live page,
because a fixture written by the same hand as the parser proves only that the
two agree (learnings: fixtures written against implementation).
"""
from __future__ import annotations

import json
from pathlib import Path

from mavo.cli import main
from mavo.rcb_audit import parse_list
from mavo.store import EventStore

PAGE = """<ul>
<li><a href="/web/rcb/a">Alert RCB - trening systemu alarmowania (29.10)</a></li>
<li><a href="/web/rcb/b">Alert RCB - zagrożenie z powietrza (28.10)</a></li>
<li><a href="/web/rcb/c">Alert RCB - ostrzeżenie przed silnym wiatrem (25.10)</a></li>
<li><a href="/web/rcb/d">Alert RCB - zagrożenie z powietrza (23.10)</a></li>
</ul>"""


def _store(tmp_path: Path, rows: list[tuple[str, str, str]]) -> Path:
    path = tmp_path / "events"
    store = EventStore(path)
    import sqlite3
    conn = sqlite3.connect(path)
    for ident, title, valid_from in rows:
        fields = {"title": title, "shortcut": "UWAGA! Rosyjski atak powietrzny na terenie Ukrainy.",
                  "content": "", "valid_from": valid_from}
        conn.execute("INSERT INTO communiques VALUES (?,?,?,?,?,?)",
                     (f"d{ident}", "rso", ident, valid_from.replace(" ", "T") + "+00:00",
                      '[["lubelskie","Lubelskie",null]]', json.dumps(fields)))
    conn.commit()
    conn.close()
    del store
    return path


def test_titles_parse_with_their_kind() -> None:
    from datetime import date
    got = parse_list(PAGE, date(2026, 11, 1))
    assert [(i.day.isoformat(), i.air) for i in got] == [
        ("2026-10-29", False), ("2026-10-28", True), ("2026-10-25", False), ("2026-10-23", True)]


def test_a_day_gov_lists_and_the_store_lacks_fails(tmp_path: Path) -> None:
    page = tmp_path / "p.html"
    page.write_text(PAGE, encoding="utf-8")
    # Held on 23.10 only, which is outside the seven days before 1.11.
    store = _store(tmp_path, [("1", "ALERT RCB", "2026-10-23 12:04:00")])
    out = tmp_path / "audit.json"
    code = main(["rcb-audit", "--store", str(store), "--stub", str(page),
                 "--today", "2026-11-01", "--out", str(out)])
    verdict = json.loads(out.read_text(encoding="utf-8"))
    assert code == 3
    assert verdict["verdict"] == "mismatch"
    assert verdict["missing"] == ["2026-10-28"]


def test_the_f203_shape_is_caught(tmp_path: Path) -> None:
    page = tmp_path / "p.html"
    page.write_text(PAGE, encoding="utf-8")
    store = _store(tmp_path, [])
    assert main(["rcb-audit", "--store", str(store), "--stub", str(page),
                 "--today", "2026-11-01"]) == 3


def test_a_match_passes_and_a_store_only_day_is_reported_not_fatal(tmp_path: Path) -> None:
    page = tmp_path / "p.html"
    page.write_text(PAGE, encoding="utf-8")
    store = _store(tmp_path, [("1", "ALERT RCB", "2026-10-28 10:14:00"),
                              ("2", "ALERT RCB / SPO-13", "2026-10-23 12:04:00"),
                              ("3", "ŻW - utrata drona", "2026-10-27 14:16:00")])
    out = tmp_path / "a.json"
    assert main(["rcb-audit", "--store", str(store), "--stub", str(page),
                 "--today", "2026-11-01", "--out", str(out)]) == 0
    # A drone notice gov.pl does not list (pomorskie, 27.10) is an extra day.
    assert json.loads(out.read_text(encoding="utf-8"))["extra"] == ["2026-10-27"]


def test_a_page_with_no_rcb_title_is_refused_not_quiet(tmp_path: Path) -> None:
    page = tmp_path / "p.html"
    page.write_text("<html><body>Przerwa techniczna</body></html>", encoding="utf-8")
    store = _store(tmp_path, [])
    assert main(["rcb-audit", "--store", str(store), "--stub", str(page),
                 "--today", "2026-11-01"]) == 3

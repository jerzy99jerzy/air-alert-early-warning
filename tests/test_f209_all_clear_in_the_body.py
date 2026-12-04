"""F209 and D-071: RCB's all-clear of 2026-12-04, written in the body alone.

On 2026-12-04 RCB raised an air alert for lubelskie at 21:03 Warsaw, at
21:43:14 rewrote the same record into its all-clear and at 21:45:19 edited it
again, the body alone changing: the title stayed "ALERT RCB" and `valid_to`
stayed 23:59. The body said
"UWAGA! Odwołano zagrożenie atakiem z powietrza.", which no all-clear term
read and `z powietrza` did, so 0.63.3.0 published the ended alert in
`pl_warnings` and the map painted it until midnight `[measured 2026-12-04
22:10 Warsaw, in RSO and in mavo.org.pl's state.json]`.

The fixture is the `atak-z-powietrza` body RSO served at 22:15:11 Warsaw (its
`Date` header, 21:15:11 GMT), byte for byte, read in a browser on the
operator's machine: the 21:45:19 version. The record's other versions, the
alert of 21:03 and the rewrite of 21:43:14, were read from the production
store afterwards (F210) and are not recorded here. Where a test needs the
alert, September's wording stands in with this record's stamps, and the test
says so.
"""

from __future__ import annotations

import hashlib
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from mavo import poland
from mavo.sources import rso
from mavo.store import EventStore
from tests.test_poland import ALERT, _rows
from tests.test_rcb_recent import alerts, changed, clears, value
from tests.test_timeline import serve

RECORDED = Path(__file__).parent / "fixtures" / "rso_atak-z-powietrza_2026-12-04.xml"
RECORDED_SHA256 = "25175be9919167435f717164d32c353308c6b408601ea95b30e0a0952c3de803"

#: 21:50 Warsaw: after the rewrite, before `valid_to`.
AFTER = datetime(2026, 12, 4, 20, 50, tzinfo=UTC)


def _rewrite() -> rso.Communique:
    (item,) = rso.parse_page(RECORDED.read_bytes()).communiques
    return item


def test_the_recorded_body_is_the_one_rso_served() -> None:
    raw = RECORDED.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == RECORDED_SHA256
    item = _rewrite()
    assert (item.id, item.fields["title"], item.fields["valid_to"]) == (
        "23571701", "ALERT RCB", "2026-12-04 23:59:00")
    assert (item.fields["created_at"], item.fields["updated_at"]) == (
        "2026-12-04 21:04:44", "2026-12-04 21:45:19")
    assert [p.slug for p in item.provinces] == ["lubelskie"]


def test_the_rewrite_is_an_all_clear_on_its_body_alone() -> None:
    item = _rewrite()
    assert "odwołan" not in str(item.fields["title"]).lower()
    assert poland.classify(item.fields["title"], poland._body(item.fields)) == (
        "all_clear", "odwołano zagrożenie")


def test_the_rewrite_paints_nothing_and_is_published_as_cleared() -> None:
    painted, cleared = poland.warnings_rows(_rows(RECORDED.read_bytes()), AFTER)
    assert painted == []
    assert [row["slug"] for row in cleared] == ["lubelskie"]
    (item,) = cleared[0]["communiques"]
    assert (item["id"], item["air_term"], item["ended"]) == (
        "23571701", "odwołano zagrożenie", [])


def test_the_register_ends_the_alert_at_rcbs_rewrite(tmp_path: Path) -> None:
    """The alert from its first read at 21:06 Warsaw, then the fixture's
    version from a read after 21:45:19, in the air category where RSO listed
    it. **Both versions stand in for the night's**: the alert is September's
    wording with this record's stamps, and the all-clear is the 21:45:19 edit,
    not the 21:43:14 rewrite that ended the painting in production (F210).
    The end is RCB's `updated_at` of the all-clear the list holds."""
    store = EventStore(tmp_path / "events")
    rewrite = _rewrite()
    alert = changed(rewrite, shortcut=ALERT[0], content=ALERT[1],
                    updated_at="2026-12-04 21:04:44")
    assert poland.classify(alert.fields["title"], poland._body(alert.fields)) == (
        "threat", "powietrzn")
    t0 = datetime(2026, 12, 4, 20, 6, tzinfo=UTC)
    step = timedelta(minutes=10)
    for index, listed in enumerate([[alert]] * 4 + [[rewrite]] * 3):
        serve(store, t0 + step * index, [], air=listed)
    summary = value(store, t0 + step * 6)
    ended = alerts(summary)[("lubelskie", "23571701")]
    assert ended["painted"] == [{"from": "2026-12-04T20:06:00+00:00",
                                 "to": "2026-12-04T20:46:00+00:00"}]
    assert ended["ended"] == {"reason": "rewritten", "at": "2026-12-04T20:45:19+00:00",
                              "clock": "rcb", "by": "23571701"}
    assert clears(summary)[("lubelskie", "23571701")]["announced"] == (
        "2026-12-04T20:45:19+00:00")


@pytest.mark.parametrize(("title", "text"), [
    ("Alert RCB", "UWAGA! Zagrożenie atakiem z powietrza. Odwołano zajęcia w szkołach."),
    ("ALERT RCB", "UWAGA! Nie odwołano zagrożenia atakiem z powietrza."),
], ids=["a-side-matter-called-off", "negated"])
def test_an_alert_that_calls_off_something_else_stays_a_threat(title: str, text: str) -> None:
    """Constructed: whether RCB writes either sentence is not established.
    What is measured is that the term does not read them as an end."""
    verdict = poland.classify(title, text)
    assert verdict is not None and verdict[0] == "threat", verdict


def test_a_cancellation_that_is_not_about_the_air_is_not_an_air_all_clear() -> None:
    assert poland.classify("Alert RCB", "UWAGA! Odwołano zagrożenie powodziowe.") is None

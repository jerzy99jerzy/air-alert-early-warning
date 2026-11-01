"""Reconciliation of the RCB record against the publisher's own list (D-068).

F203 was seen by eye two days late, and F205 was a non-RCB notice counted as an
RCB alert for five days: both were disagreements between this store and what
RCB published, and no control compared the two. This module does, every
three days over the last seven, so each day is checked two or three times.

**What is compared, and why only days.** gov.pl/web/rcb/komunikaty publishes
one entry per day and kind ("Alert RCB - zagrożenie z powietrza (28.10)"),
while RSO carries one record per voivodeship and dispatch, several a day in
lubelskie [measured 2026-11-01: 45 air records 2026-10-14..28 against 13
gov.pl entries]. Neither list is a copy of the other, so the comparison is on
the one unit both carry: the Warsaw day on which an air-threat alert was issued.

- `missing`: a day gov.pl lists an air-threat alert and the store holds no RCB
  threat record issued that day. This is the loss F203 was. Exit 3.
- `extra`: a day the store holds an RCB threat record and gov.pl lists none.
  Reported, never fatal: gov.pl has been seen to lag, and the store holds
  per-voivodeship dispatches gov.pl folds into one entry.
- A page that yields no "Alert RCB" title of any kind is refused rather than
  read as a quiet week (the canary principle of D-065): exit 3, `unreadable`.
"""

from __future__ import annotations

import json
import re
from contextlib import closing
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from html import unescape
from typing import Any

from mavo import poland
from mavo.store import EventStore

LIST_URL = "https://www.gov.pl/web/rcb/komunikaty?page={page}&size=20"
WINDOW_DAYS = 7
#: "Alert RCB - zagrożenie z powietrza (28.10)", "Alert RCB - zagrożenie atakiem
#: z powietrza (16.10)" [measured 2026-11-01, two pages of the list].
_TITLE = re.compile(r"Alert\s+RCB\s*[-–—]\s*([^<>\"()]{3,120}?)\s*\((\d{1,2})\.(\d{1,2})\)",
                    re.IGNORECASE)
_AIR = ("powietrz",)
_NOT_AIR = ("trening", "ćwiczen", "test")


@dataclass(frozen=True, slots=True)
class Listed:
    day: date
    title: str
    air: bool


def parse_list(html: str, today: date) -> list[Listed]:
    """Every "Alert RCB - ... (DD.MM)" title on a page; the year is the one that
    puts the date at or before `today`."""
    out: list[Listed] = []
    seen: set[tuple[date, str]] = set()
    for match in _TITLE.finditer(unescape(html)):
        what = " ".join(match.group(1).split())
        d, m = int(match.group(2)), int(match.group(3))
        try:
            day = date(today.year, m, d)
        except ValueError:
            continue
        if day > today:
            day = day.replace(year=today.year - 1)
        low = what.lower()
        air = any(a in low for a in _AIR) and not any(n in low for n in _NOT_AIR)
        if (day, low) not in seen:
            seen.add((day, low))
            out.append(Listed(day=day, title=what, air=air))
    return out


def store_days(store: EventStore, first: date, last: date) -> dict[date, list[str]]:
    """Warsaw days with at least one RCB air-threat record issued, and their ids."""
    days: dict[date, list[str]] = {}
    since = (datetime.combine(first, datetime.min.time()) - timedelta(days=2)).isoformat()
    with closing(store._connect()) as conn:  # noqa: SLF001 - read-only scan
        rows = conn.execute(
            "SELECT source_id, fields FROM communiques WHERE feed = ? AND ts_ingest >= ?",
            ("rso", since)).fetchall()
    for source_id, raw in rows:
        fields = json.loads(raw)
        verdict = poland.classify(fields.get("title"), poland._body(fields))  # noqa: SLF001
        if verdict is None or verdict[0] != "threat":
            continue
        stamp = fields.get("valid_from") or fields.get("created_at")
        if not stamp:
            continue
        try:
            day = datetime.fromisoformat(str(stamp)).date()  # feed stamps are Warsaw-local
        except ValueError:
            continue
        if first <= day <= last:
            ids = days.setdefault(day, [])
            if str(source_id) not in ids:
                ids.append(str(source_id))
    return days


def audit(pages: list[str], store: EventStore, today: date,
          window_days: int = WINDOW_DAYS) -> dict[str, Any]:
    """The verdict as a JSON-ready mapping. `today` is excluded: gov.pl lags."""
    last = today - timedelta(days=1)
    first = today - timedelta(days=window_days)
    listed = [item for page in pages for item in parse_list(page, today)]
    base = {"checked_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "window": {"first": first.isoformat(), "last": last.isoformat()},
            "source": LIST_URL.format(page=1)}
    if not listed:
        return {**base, "verdict": "unreadable", "missing": [], "extra": [],
                "note": "no 'Alert RCB' title found on the list; its shape may have changed"}
    if min(item.day for item in listed) > first:
        base["coverage_note"] = (f"the pages read reach back only to "
                                 f"{min(item.day for item in listed).isoformat()}")
    gov = sorted({item.day for item in listed if item.air and first <= item.day <= last})
    held = store_days(store, first, last)
    missing = [d.isoformat() for d in gov if d not in held]
    extra = [d.isoformat() for d in sorted(held) if d not in gov]
    return {**base,
            "verdict": "mismatch" if missing else "ok",
            "gov_days": [d.isoformat() for d in gov],
            "store_days": {d.isoformat(): ids for d, ids in sorted(held.items())},
            "missing": missing, "extra": extra}

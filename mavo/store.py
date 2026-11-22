"""Append-only event store.

Transitions are stored, never snapshots: any past moment must be reconstructible
from the log, because the backtest and the live correlator run the same code
over the same rows.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from collections.abc import Generator, Iterable, Iterator, Sequence
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from mavo.errors import NaiveTimestamp, SchemaMismatch
from mavo.schema import (
    AlertState,
    AreaRole,
    KindEvent,
    KindState,
    LevelEvent,
    Provenance,
    ThreatEvent,
    ThreatKind,
    is_clear,
    state_precedence,
)

#: SQLite's default parameter ceiling is 999; a query naming one area per
#: placeholder stays well under it at any population this project has seen, and
#: chunking here means it stays under it at populations it has not.
_QUERY_CHUNK = 500

# Bumped whenever a column is added. A store written by an older version is
# refused rather than migrated: D-013 already says a re-reading is done by
# rebuilding from the raw corpus, so an in-place migration would invent values
# for columns the old rows never carried and the invented value would be
# indistinguishable from a measured one.
#
# **That rule holds for two of the four tables and destroys the other two
# (F124).** `events` and `kind_events` are derived: D-013 calls the store a
# derived artefact and the remedy - rebuild from the raw corpus - restores
# every row. `communiques` and `feed_attempts` are not derived from anything.
# A poll attempt is a record of what this program did at a moment that will
# not come again, and no corpus, endpoint or re-read reconstructs it. Refusing
# a store because a *recorded* table lacks a column names a remedy whose
# execution deletes the only copy of the evidence, which is the opposite of
# what a guard is for. The two lists below are therefore separate, and
# `_refuse_an_older_schema` treats them differently: see D-036.
DERIVED_TABLES = ("events", "kind_events")
#: `alert_levels` is recorded, not derived (0.53.4.0): a level declaration
#: comes off an API snapshot this project does not archive, so no corpus
#: rebuilds it. It is extended additively like the other two, never refused.
RECORDED_TABLES = ("communiques", "feed_attempts", "alert_levels")
#: D-054 (0.55.0.0). Three more recorded tables, kept in their own tuple so the
#: order of the first three - which `_tables_this_version_adds` walks - does
#: not move. `feed_snapshots` is what an endpoint served, as an ordered list,
#: written when the list changed; `airspace_zones` and `airspace_geometries`
#: are the UUP's structures as read. None of them is derived from anything this
#: project archives: the plan PAŻP serves at 03:10 is gone at 03:15, so no
#: corpus and no re-read rebuilds them, and D-036's additive rule applies.
RECORDED_TABLES_0_55 = ("feed_snapshots", "airspace_zones", "airspace_geometries")
#: D-056 (0.56.0.0). One more recorded table, in its own tuple for the reason
#: the tuple above has one: the order `_tables_this_version_adds` walks must
#: not move when a version adds a table. `strike_tallies` holds the Air Force's
#: own summaries as this package read them. The channel is their archive and a
#: re-read rebuilds a row, but not the reading: the rule that read it may have
#: changed, which is why every row carries `reader`. Additive under D-036, so a
#: store written by 0.55.x opens here and gains the table.
RECORDED_TABLES_0_56 = ("strike_tallies",)

EXPECTED_KIND_COLUMNS = (
    "content_hash", "area_id", "oblast", "kind", "state",
    "ts_source", "ts_ingest", "source_id", "raw_fields",
)
EXPECTED_COLUMNS = (
    "content_hash", "area_id", "state", "ts_source", "ts_ingest",
    "source_id", "kind", "provenance", "raw_fields", "oblast", "role",
)
EXPECTED_COMMUNIQUE_COLUMNS = (
    "digest", "feed", "source_id", "ts_ingest", "provinces", "fields",
)
EXPECTED_ATTEMPT_COLUMNS = (
    "started_at", "feed", "url", "outcome", "items", "unreadable", "detail",
    "elapsed_s", "first_id", "last_id",
)
EXPECTED_LEVEL_COLUMNS = (
    "content_hash", "area_id", "oblast", "kind", "level", "level_at", "ts_ingest", "source_id",
    "first_read", "last_read",
)
EXPECTED_SNAPSHOT_COLUMNS = ("observed_at", "feed", "url", "digest", "members")
EXPECTED_ZONE_COLUMNS = (
    "digest", "feed", "designator", "kind", "geometry", "reservations", "ts_ingest",
)
EXPECTED_GEOMETRY_COLUMNS = ("digest", "geometry", "ts_ingest")

#: Column definitions for the recorded tables, so a column missing from an
#: older store can be added rather than refused. Every one of them is nullable
#: and none carries a default: a row written before the column existed gets
#: NULL, which reads as "not measured" everywhere in this project and is the
#: only honest value. A migration that supplied a default would be inventing
#: the measurement the refusal was written to prevent.
RECORDED_COLUMN_TYPES: dict[str, dict[str, str]] = {
    "communiques": {},
    "feed_attempts": {
        "elapsed_s": "REAL",
        "first_id": "INTEGER",
        "last_id": "INTEGER",
    },
    # D-063 (0.60.0.0). Which read listed a declaration first and last: the
    # presence the published level is decided by. NULL on every row written
    # before the columns, which reads as "no read listed it since", exactly.
    "alert_levels": {
        "first_read": "TEXT",
        "last_read": "TEXT",
    },
    "feed_snapshots": {},
    "airspace_zones": {},
    "airspace_geometries": {},
}

_SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
    content_hash TEXT PRIMARY KEY,
    area_id      TEXT NOT NULL,
    state        TEXT NOT NULL,
    ts_source    TEXT NOT NULL,
    ts_ingest    TEXT NOT NULL,
    source_id    TEXT NOT NULL,
    kind         TEXT NOT NULL,
    provenance   TEXT NOT NULL,
    raw_fields   TEXT NOT NULL,
    oblast       TEXT NOT NULL,
    role         TEXT NOT NULL
);

-- T16. The second stream, in its own table rather than a discriminator column
-- on the first. An alert and a declaration of a means of attack have different
-- lifetimes and different states; sharing a `state` column between them would
-- be the modelling error F25 recorded, expressed in SQL.
CREATE TABLE IF NOT EXISTS kind_events (
    content_hash TEXT PRIMARY KEY,
    area_id      TEXT NOT NULL,
    oblast       TEXT NOT NULL,
    kind         TEXT NOT NULL,
    state        TEXT NOT NULL,
    ts_source    TEXT NOT NULL,
    ts_ingest    TEXT NOT NULL,
    source_id    TEXT NOT NULL,
    raw_fields   TEXT NOT NULL
);
-- T67. The third stream, and the third table, for the reason the second one
-- exists: a Polish communique has a different issuer, a different scope and a
-- different lifetime from a Ukrainian alert, and a shared `state` column
-- between them is the modelling error F25 recorded.
--
-- `feed` names the endpoint the row was read from and is written by the
-- caller, not by the publisher. The RSO payload carries no issuer field at
-- all; this column records our reading. If the feed ever names an issuer,
-- that is a different column and it is not this one.
--
-- Every field the publisher sent is kept in `fields` as JSON, unfiltered.
-- Nothing is dropped by category here, the rule `mavo/sources/rso.py`
-- states; until 0.55.0.1 this line cited D-034, a different decision (F171).
-- A row this project cannot classify is a row it stores and cannot classify,
-- which is a different object from a row that was never published.
CREATE TABLE IF NOT EXISTS communiques (
    digest     TEXT PRIMARY KEY,
    feed       TEXT NOT NULL,
    source_id  TEXT NOT NULL,
    ts_ingest  TEXT NOT NULL,
    provinces  TEXT NOT NULL,
    fields     TEXT NOT NULL
);

-- FEED-SPEC property nine, owed by this project to itself. RSO publishes no
-- heartbeat, so an hour with no communiques and an hour in which this
-- collector was dead are the same empty set in `communiques` and no care at
-- rendering time recovers the difference.
--
-- `items` is NULL for a refusal and 0 for a page that was read and held
-- nothing. Those are two different facts and the schema has to make them
-- representable differently or the distinction collapses at the first
-- timeout. The two writers below exist so that the wrong combination cannot
-- be expressed by a caller.
--
-- `elapsed_s` is how long the attempt took, added at 0.41.0.0 under D-036.
-- T55 put the same figure in the refusal line for the reason it is here: a
-- stall that hit the ten-second ceiling and a rejection that bounced in
-- twenty milliseconds are different failures, and a table of attempts that
-- cannot tell them apart answers no question the journal could not already
-- answer worse. NULL where the caller did not time itself, never 0.0: a
-- fetch that took no time is not a fetch nobody timed.
--
-- `first_id` and `last_id` are the post-id bounds of the page that was read,
-- added at 0.42.0.0 to close F123. They are the cursor two invocations can
-- both reach: `mavo collect` is a `oneshot`, so the in-process `_last_id` on
-- the source object was never carried from one poll to the next on the host
-- and `skipped` read `unknown` on every poll the machine has ever made. The
-- bounds live here rather than in a cursor file because a cursor records only
-- where we are and this records where we have been, which is the difference
-- between resuming and auditing.
--
-- NULL on a refusal and on a page carrying no ids, which is what a hostile or
-- restructured page looks like. A zero would claim the channel is at post 0.
-- D-050, the second half taken (0.53.4.0). The fourth stream, in its own
-- table for the reason the second one has its own: a level is a property of
-- an open alert and changes inside it, so it is neither a transition of the
-- alert nor a column of the alert row, where it would be frozen at the start
-- (P2). One row per declaration the source made, keyed on the word and the
-- moment; a declaration that stands is one row however many polls see it.
-- D-063 (0.60.0.0). `first_read` and `last_read` are the first and the newest
-- successful API read that listed the declaration, stamped exactly as that
-- read's `feed_attempts.started_at`. Observation, outside the identity: the
-- hash still names the word and the moment. NULL on a row no read has listed
-- since the columns existed, which on an older store is every row until its
-- next listing; nothing is backfilled, because nothing observed it.
CREATE TABLE IF NOT EXISTS alert_levels (
    content_hash TEXT PRIMARY KEY,
    area_id      TEXT NOT NULL,
    oblast       TEXT NOT NULL,
    kind         TEXT NOT NULL,
    level        TEXT NOT NULL,
    level_at     TEXT NOT NULL,
    ts_ingest    TEXT NOT NULL,
    source_id    TEXT NOT NULL,
    first_read   TEXT,
    last_read    TEXT
);
-- D-054 (0.55.0.0). What an endpoint served at a read, as the ordered list of
-- the digests of the records on it, written only when that list differs from
-- the newest one held for the same `(feed, url)`. Not keyed on `digest`: a
-- plan that goes A, B and back to A is three rows, and a primary key on the
-- list would keep the first A and lose the return. The rows between two
-- snapshots are the reads that saw no change, and `feed_attempts` is what says
-- those reads happened; a stretch with no read is not a stretch with no change.
CREATE TABLE IF NOT EXISTS feed_snapshots (
    observed_at TEXT NOT NULL,
    feed        TEXT NOT NULL,
    url         TEXT NOT NULL,
    digest      TEXT NOT NULL,
    members     TEXT NOT NULL
);

-- D-054. One airspace structure as the UUP stated it, keyed on its content, so
-- a reservation that changes status or window lands as a second row and both
-- readings survive. `geometry` is the digest of a row in `airspace_geometries`:
-- a polygon does not change when a reservation on it does, and repeating it on
-- every change would store the same shape once per activation.
CREATE TABLE IF NOT EXISTS airspace_zones (
    digest       TEXT PRIMARY KEY,
    feed         TEXT NOT NULL,
    designator   TEXT NOT NULL,
    kind         TEXT NOT NULL,
    geometry     TEXT NOT NULL,
    reservations TEXT NOT NULL,
    ts_ingest    TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS airspace_geometries (
    digest    TEXT PRIMARY KEY,
    geometry  TEXT NOT NULL,
    ts_ingest TEXT NOT NULL
);
-- D-056 (0.56.0.0). One summary of `@kpszsu` as this package read it, keyed on
-- the digest of the post id and its text, so an edited post lands as a second
-- row and both readings survive (the pattern of `airspace_zones`). `tally` is
-- the whole reading as JSON and `checks` the reasons any of them failed, empty
-- when the arithmetic closed. A post that is not a summary is counted on the
-- attempt row and stored nowhere: the channel is its own archive, and a table
-- of everything a channel said is a corpus, which lives on the operator's
-- machine. `reader` is the version of the rules that produced `tally`, so a
-- figure read by an older rule can be told apart from one read by this rule.
CREATE TABLE IF NOT EXISTS strike_tallies (
    digest     TEXT PRIMARY KEY,
    post_id    INTEGER NOT NULL,
    posted_at  TEXT NOT NULL,
    ts_ingest  TEXT NOT NULL,
    kind       TEXT,
    status     TEXT NOT NULL,
    night      TEXT,
    as_of      TEXT,
    tally      TEXT,
    checks     TEXT NOT NULL,
    raw_text   TEXT NOT NULL,
    source_url TEXT NOT NULL,
    reader     TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS feed_attempts (
    started_at TEXT NOT NULL,
    feed       TEXT NOT NULL,
    url        TEXT NOT NULL,
    outcome    TEXT NOT NULL,
    items      INTEGER,
    unreadable INTEGER,
    detail     TEXT,
    elapsed_s  REAL,
    first_id   INTEGER,
    last_id    INTEGER
);
"""

# **Separate from `_SCHEMA`, and the separation is load-bearing.** An index
# names columns, so `CREATE INDEX` against a table written by an older version
# raises `OperationalError: no such column` from inside `executescript`, before
# the refusal below can run. The caller then gets a message naming a column and
# nothing about which version wrote the store or what to do next. Tables first,
# columns checked, indexes last.
_INDEXES = """
CREATE INDEX IF NOT EXISTS idx_events_ts_source ON events (ts_source);
CREATE INDEX IF NOT EXISTS idx_events_area ON events (area_id, ts_source);
-- D-044. `idx_events_area` carries neither `kind` nor `state`, so the newest
-- clear per `(area, kind)` - asked on every collect cycle - was an area seek
-- followed by a scan. Separate from `_SCHEMA` for the reason stated above: an
-- index names columns, and this one names `kind` and `state`.
CREATE INDEX IF NOT EXISTS idx_events_area_kind_state
    ON events (area_id, kind, state, ts_source);
CREATE INDEX IF NOT EXISTS idx_communiques_feed ON communiques (feed, ts_ingest);
CREATE INDEX IF NOT EXISTS idx_attempts_feed ON feed_attempts (feed, started_at);
-- 0.43.0.0. `newest_page_id` runs once per poll, before the fetch, so its cost
-- is inside the warning budget. Without this index `MAX(last_id) WHERE feed=?`
-- walks every row of the feed: measured at 112 ms over one synthetic year
-- (955,570 rows) against ~0 ms with it. Covering, so the read never touches
-- the table at all.
CREATE INDEX IF NOT EXISTS idx_attempts_feed_last ON feed_attempts (feed, last_id);
-- 0.53.4.0. The newest declaration per `(area, kind)` is the read every
-- compose cycle will make once a level is shown; covering, like the one above.
CREATE INDEX IF NOT EXISTS idx_levels_area_kind ON alert_levels (area_id, kind, level_at);
-- 0.60.0.0 (D-063). Every compose cycle asks which declarations the newest
-- read listed: a range over `last_read`. Here and not in `_SCHEMA`, because an
-- older store gains the column only when `_extend_the_recorded_tables` runs.
CREATE INDEX IF NOT EXISTS idx_levels_last_read ON alert_levels (last_read);
-- 0.60.0.0 (D-063). And where the presence record starts, `MIN(first_read)`:
-- without the index a scan of the whole table every cycle: 38 to 41 ms over
-- 200,000 declarations, a synthetic year, against under 20 microseconds with it
-- (measured by the release's review and re-run before it was tagged).
CREATE INDEX IF NOT EXISTS idx_levels_first_read ON alert_levels (first_read);
-- 0.55.0.0. The newest snapshot of one address is read on every compose cycle
-- and again on every poll that decides whether to write one.
CREATE INDEX IF NOT EXISTS idx_snapshots_feed_url ON feed_snapshots (feed, url, observed_at);
-- 0.56.0.0. The latest night is read on every compose cycle and the column is
-- the one it orders by. Covering, so the read never touches the table.
CREATE INDEX IF NOT EXISTS idx_strike_night ON strike_tallies (kind, status, night, posted_at);
"""


def _stored_form(ts: datetime, label: str) -> str:
    """ISO text in UTC, refusing a timestamp that has no offset to normalize.

    ``replay`` orders by this text. Lexicographic order over ISO strings is
    chronological only when every string shares one offset, so every timestamp
    is normalized to UTC here, at the single point of entry, rather than trusted
    to arrive uniform. A naive datetime cannot be normalized without inventing
    an offset for it, which is why it is a refusal and not a repair (F52).
    """
    if ts.tzinfo is None:
        raise NaiveTimestamp(
            f"{label} has no UTC offset; the store orders lexicographically by ISO "
            "text, which is chronological only in one uniform offset"
        )
    return ts.astimezone(UTC).isoformat()


def migration_lines(store: EventStore) -> list[str]:
    """One printable line per schema move `store` made when it was opened.

    Written here rather than in `cli.py` at 0.55.0.0 (F168), because the
    sentences were beside two of the seven commands that open a store and the
    other five - `report`, which runs on the host as a long-lived unit, among
    them - created tables without a word. A migration announced only by the
    command that happens to open the store first is announced by chance.

    Two shapes since 0.53.4.0: a column added to a recorded table reads NULL
    for every row written before it, and a table added to a recorded store is
    empty until the first cycle writes it. The sentences differ because the
    facts do, and "NULL for every earlier row" said about a table would be a
    claim about rows that do not exist.
    """
    lines: list[str] = []
    for entry in store.migrations_applied:
        if entry.endswith(" (table)"):
            lines.append(
                f"[STORE-MIGRATED] created {entry[: -len(' (table)')]}, "
                "empty until the first cycle writes it"
            )
        else:
            lines.append(f"[STORE-MIGRATED] added {entry}, NULL for every earlier row")
    return lines


class EventStore:
    """SQLite-backed append-only log with idempotent writes."""

    #: Columns added to a recorded table when this store was opened, newest
    #: caller last. Empty on every ordinary open. It is an attribute rather
    #: than a log line because this module prints nothing, and a migration
    #: that leaves no trace is the silent repair this project refuses: the
    #: commands that open a store read this and say so on stdout, once, at the
    #: moment it happens.
    migrations_applied: tuple[str, ...]

    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.migrations_applied = ()
        with closing(self._connect()) as conn:
            # A table this version creates in a store an older version wrote
            # is a schema move, and a schema move that leaves no trace is the
            # silent repair this module refuses (0.53.4.0). Read before the
            # script that would create it, so the fact is not lost to
            # `IF NOT EXISTS`.
            created = self._tables_this_version_adds(conn)
            conn.executescript(_SCHEMA)
            conn.commit()
            self._refuse_an_older_schema(conn)
            self.migrations_applied = created + self._extend_the_recorded_tables(conn)
            conn.executescript(_INDEXES)
            conn.commit()

    @staticmethod
    def _tables_this_version_adds(conn: sqlite3.Connection) -> tuple[str, ...]:
        """Recorded tables absent from a store that already holds the others.

        Empty on a fresh store (nothing is a migration when nothing existed)
        and on a store this version has already opened. Named like a column
        migration - `alert_levels (table)` - so the caller prints it on the
        same line it prints those.
        """
        present = {
            str(row[0])
            for row in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
        }
        if "events" not in present:
            return ()
        return tuple(
            f"{table} (table)"
            for table in RECORDED_TABLES + RECORDED_TABLES_0_55 + RECORDED_TABLES_0_56
            if table not in present
        )

    @staticmethod
    def _refuse_an_older_schema(conn: sqlite3.Connection) -> None:
        """Refuse a store whose *derived* tables predate this version.

        ``CREATE TABLE IF NOT EXISTS`` is silent about a table that already
        exists with fewer columns, so without this check an older store would
        open cleanly and then fail one row at a time, or worse, read back events
        with fields that were never written. The refusal names the missing
        columns and the remedy, which is a rebuild rather than a migration.

        **Narrowed to the derived tables at 0.41.0.0 (F124).** Until then this
        method refused on all four, and the remedy it named - rebuild from the
        raw corpus - restores `events` and `kind_events` and deletes
        `communiques` and `feed_attempts`, which no corpus can reconstruct. A
        guard whose prescribed repair destroys the evidence it was protecting
        is not a guard, and it would have fired on this very release: adding
        one column to the attempts table would have made the production store
        unopenable and the documented fix would have thrown away every poll
        record on the host. D-036 records the split; recorded tables are
        extended below instead.
        """
        found = tuple(row[1] for row in conn.execute("PRAGMA table_info(events)"))
        missing = [column for column in EXPECTED_COLUMNS if column not in found]
        kind_found = tuple(row[1] for row in conn.execute("PRAGMA table_info(kind_events)"))
        missing += [
            f"kind_events.{column}"
            for column in EXPECTED_KIND_COLUMNS
            if column not in kind_found
        ]
        if missing:
            raise SchemaMismatch(
                f"store is missing column(s) {', '.join(missing)}; it was written by an "
                "older version. Rebuild it from the raw corpus rather than migrating "
                "it, so no row carries a value that was never observed (D-013). This "
                f"applies to the derived tables {', '.join(DERIVED_TABLES)} only"
            )

    @staticmethod
    def _extend_the_recorded_tables(conn: sqlite3.Connection) -> tuple[str, ...]:
        """Add a missing column to a recorded table, and say which.

        A recorded table holds what this program did, not what it derived, so
        the D-013 remedy does not apply to it (F124). The migration is
        additive and nothing else: a column named in ``RECORDED_COLUMN_TYPES``
        and absent from the table is appended, nullable, with no default, so
        every row written before this release reads NULL rather than a value
        nobody observed.

        **A column this version does not know how to add is still a refusal.**
        Silently accepting a recorded table that lacks a column would put the
        store back in the state the refusal exists to prevent, one table over.
        """
        added: list[str] = []
        for table, expected in (
            ("communiques", EXPECTED_COMMUNIQUE_COLUMNS),
            ("feed_attempts", EXPECTED_ATTEMPT_COLUMNS),
            ("alert_levels", EXPECTED_LEVEL_COLUMNS),
            ("feed_snapshots", EXPECTED_SNAPSHOT_COLUMNS),
            ("airspace_zones", EXPECTED_ZONE_COLUMNS),
            ("airspace_geometries", EXPECTED_GEOMETRY_COLUMNS),
        ):
            present = tuple(row[1] for row in conn.execute(f"PRAGMA table_info({table})"))
            for column in expected:
                if column in present:
                    continue
                declared = RECORDED_COLUMN_TYPES[table].get(column)
                if declared is None:
                    raise SchemaMismatch(
                        f"store is missing {table}.{column} and this version has no "
                        f"column type for it, so it cannot be added without inventing "
                        f"one; {table} holds records that cannot be rebuilt, so copy "
                        "the file aside before doing anything else (D-036)"
                    )
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {declared}")
                added.append(f"{table}.{column}")
        if added:
            conn.commit()
        return tuple(added)

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=FULL")
        return conn

    def append(self, events: Iterable[ThreatEvent]) -> int:
        """Insert events, ignoring ones already present. Returns rows added.

        Idempotence is by content hash, so re-polling a feed that repeats an
        unchanged transition costs nothing and corrupts nothing.
        """
        rows = [
            (
                event.content_hash(),
                event.area_id,
                event.state.value,
                _stored_form(event.ts_source, "ts_source"),
                _stored_form(event.ts_ingest, "ts_ingest"),
                event.source_id,
                event.kind.value,
                event.provenance.name,
                json.dumps(event.raw_fields, sort_keys=True),
                event.oblast,
                event.role.value,
            )
            for event in events
        ]
        if not rows:
            return 0
        with closing(self._connect()) as conn:
            before = conn.total_changes
            conn.executemany(
                "INSERT OR IGNORE INTO events (content_hash, area_id, state, ts_source, "
                "ts_ingest, source_id, kind, provenance, raw_fields, oblast, role) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                rows,
            )
            conn.commit()
            return conn.total_changes - before

    #: Rows read per connection by the streaming readers. Large enough that a
    #: replay of any store this project has produced is one or two round trips,
    #: small enough that a chunk is never a materialisation of the whole log.
    CHUNK = 500

    def _chunks(
        self, columns: str, table: str
    ) -> Iterator[tuple[tuple[Any, ...], ...]]:
        """Rows in ``(ts_source, area_id)`` order, a connection per chunk.

        **F94.** The readers below used to hold one connection open across
        every ``yield``. A caller that started the iterator and did not finish
        it - ``next()`` once, an early ``break``, storing it for later - left
        the connection open for as long as it held the generator, and garbage
        collection did not reliably take it back: measured 2026-08-11, 201
        descriptors for 100 started-and-retained iterators, of which 102 were
        still held after ``del`` and an explicit ``gc.collect()``.

        Keyset pagination rather than ``LIMIT``/``OFFSET``: resuming from the
        last key read cannot skip or repeat a row the way an offset can when a
        write lands between chunks. What it can do is include a row appended
        mid-replay, which the single-connection version could do as well -
        neither took a transaction - so this is not a change in that guarantee,
        only a change in how long a file handle lives.

        The key is ``(ts_source, area_id, content_hash)``, and the third
        column is load-bearing. The schema is unique on ``content_hash``
        alone; ``(ts_source, area_id)`` legitimately ties, because one message
        can clear an area and list the same area as still under alert (T37) -
        two rows, one timestamp. A strict comparison on the tied pair drops
        whichever row the chunk boundary cuts off, and the dropped row can be
        the one saying the area is still dangerous. The hash also makes the
        order within a tie a property of the content rather than of insertion,
        so two stores rebuilt from the same corpus replay identically.
        """
        last: tuple[Any, Any, Any] | None = None
        while True:
            with closing(self._connect()) as conn:
                if last is None:
                    cursor = conn.execute(
                        f"SELECT {columns}, content_hash FROM {table} "  # noqa: S608
                        "ORDER BY ts_source, area_id, content_hash LIMIT ?",
                        (self.CHUNK,),
                    )
                else:
                    cursor = conn.execute(
                        f"SELECT {columns}, content_hash FROM {table} "  # noqa: S608
                        "WHERE (ts_source, area_id, content_hash) > (?, ?, ?) "
                        "ORDER BY ts_source, area_id, content_hash LIMIT ?",
                        (last[0], last[1], last[2], self.CHUNK),
                    )
                rows = tuple(cursor.fetchall())
            if not rows:
                return
            yield rows
            if len(rows) < self.CHUNK:
                return
            tail = rows[-1]
            ts_at, area_at = (
                (self._KIND_TS_SOURCE, self._KIND_AREA_ID)
                if table == "kind_events"
                else (self._TS_SOURCE, self._AREA_ID)
            )
            # content_hash is appended by `_chunks` itself as the final SELECT
            # column, so its position is `-1` for either table and the reader's
            # own column indices are untouched.
            last = (tail[ts_at], tail[area_at], tail[-1])

    # Column positions of the sort key inside the SELECT lists below. Named
    # rather than written as literals at the point of use, because a reordered
    # SELECT would otherwise page from the wrong column and lose rows silently.
    _AREA_ID = 0
    _TS_SOURCE = 2
    _KIND_AREA_ID = 0
    _KIND_TS_SOURCE = 4

    def replay(self) -> Iterator[ThreatEvent]:
        """Yield every stored event in source-time order.

        Still an iterator, and still not a materialisation of the whole log:
        rows are read a chunk at a time (see ``_chunks``), so an abandoned
        replay costs one chunk of tuples and no open connection.
        """
        for rows in self._chunks(
            "area_id, state, ts_source, ts_ingest, source_id, kind, "
            "provenance, raw_fields, oblast, role",
            "events",
        ):
            for row in rows:
                yield ThreatEvent(
                    area_id=row[0],
                    state=AlertState(row[1]),
                    ts_source=datetime.fromisoformat(row[2]),
                    ts_ingest=datetime.fromisoformat(row[3]),
                    source_id=row[4],
                    kind=ThreatKind(row[5]),
                    provenance=Provenance[row[6]],
                    raw_fields=json.loads(row[7]),
                    oblast=row[8],
                    role=AreaRole(row[9]),
                )


    def newest_by_area_kind(self) -> dict[tuple[str, ThreatKind], ThreatEvent]:
        """The newest event per `(area_id, kind)`, by the fold's own ordering.

        The primitive, since D-044. `compose` folds on this key and everything
        an area-level caller wants is derived from it here, so `reconcile` and
        the picture cannot hold two opinions about one log. Reuses `replay` and
        the exact comparison `compose` folds with - `(ts_source, ts_ingest)`,
        later wins, ties to the later ingest.
        """
        latest: dict[tuple[str, ThreatKind], ThreatEvent] = {}
        for event in self.replay():
            key = (event.area_id, event.kind)
            current = latest.get(key)
            if current is None or (event.ts_source, event.ts_ingest) >= (
                current.ts_source, current.ts_ingest
            ):
                latest[key] = event
        return latest

    def newest_by_area(self) -> tuple[ThreatEvent, ...]:
        """The event that names each area, by the same rule the picture uses.

        Derived from `newest_by_area_kind` rather than folded a second time
        (D-044). An area is named by its loudest *live* kind - `state_precedence`,
        ties to the later stamp - and by its newest kind only when every kind is
        clear, because an area whose kinds are all clear has nothing live to be
        named by and the caller still needs a row to read the closure off.

        Before D-044 this folded on `area_id` alone, which meant the clear of
        one threat kind erased the area: fifteen areas rendered calm during
        alarms on 2026-08-30 (F133). Callers wanting per-kind truth should ask
        for it directly; this stays for the ones that genuinely want one row per
        area.
        """
        by_area: dict[str, list[ThreatEvent]] = {}
        for (area_id, _kind), event in self.newest_by_area_kind().items():
            by_area.setdefault(area_id, []).append(event)
        named: list[ThreatEvent] = []
        for area_id in sorted(by_area):
            standing = by_area[area_id]
            live = [event for event in standing if not is_clear(event.state)]
            named.append(
                max(
                    live or standing,
                    key=lambda event: (
                        state_precedence(event.state),
                        event.ts_source,
                        event.ts_ingest,
                    ),
                )
            )
        return tuple(named)

    def newest_clear_by_area_kind(
        self, keys: Iterable[tuple[str, ThreatKind]]
    ) -> dict[tuple[str, ThreatKind], datetime]:
        """The newest stored CLEAR stamp for each requested key, where one exists.

        D-044 part 2's evidence, and the reason part 2 does not query the
        snapshot: `reconcile` writes CLEAR rows and never touches the snapshot,
        so a snapshot field would answer this from a population missing every
        closure that command has ever made.

        Batched and indexed rather than a fold. `newest_by_area_kind` is a full
        `replay` through Python object construction, and this runs on every
        collect cycle at a 121 s cadence against a store whose open-path cost is
        already an open finding. `idx_events_area_kind_state` covers the seek;
        the maximum is taken over parsed datetimes rather than over ISO text, so
        a row written before that normalization was uniform cannot win by
        spelling.
        """
        wanted = set(keys)
        if not wanted:
            return {}
        areas = sorted({area_id for area_id, _kind in wanted})
        newest: dict[tuple[str, ThreatKind], datetime] = {}
        with closing(self._connect()) as conn:
            for start in range(0, len(areas), _QUERY_CHUNK):
                batch = areas[start:start + _QUERY_CHUNK]
                placeholders = ",".join("?" * len(batch))
                rows = conn.execute(
                    "SELECT area_id, kind, ts_source FROM events "
                    f"WHERE state = ? AND area_id IN ({placeholders})",
                    (AlertState.CLEAR.value, *batch),
                ).fetchall()
                for area_id, kind_value, ts_text in rows:
                    key = (str(area_id), ThreatKind(kind_value))
                    if key not in wanted:
                        continue
                    stamp = datetime.fromisoformat(ts_text)
                    if key not in newest or stamp > newest[key]:
                        newest[key] = stamp
        return newest

    def count(self) -> int:
        """Number of stored events."""
        with closing(self._connect()) as conn:
            result: int = conn.execute("SELECT COUNT(*) FROM events").fetchone()[0]
            return result

    def append_kinds(self, events: Iterable[KindEvent]) -> int:
        """Persist declarations and liftings. Idempotent by content hash, as alerts are."""
        rows = [
            (
                event.content_hash,
                event.area_id,
                event.oblast,
                event.kind.value,
                event.state.value,
                _stored_form(event.ts_source, "ts_source"),
                _stored_form(event.ts_ingest, "ts_ingest"),
                event.source_id,
                json.dumps(event.raw_fields, sort_keys=True),
            )
            for event in events
        ]
        if not rows:
            return 0
        with closing(self._connect()) as conn:
            before = conn.execute("SELECT COUNT(*) FROM kind_events").fetchone()[0]
            conn.executemany(
                "INSERT OR IGNORE INTO kind_events (content_hash, area_id, oblast, kind, "
                "state, ts_source, ts_ingest, source_id, raw_fields) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                rows,
            )
            conn.commit()
            after = conn.execute("SELECT COUNT(*) FROM kind_events").fetchone()[0]
        return int(after - before)

    def replay_kinds(self) -> Iterator[KindEvent]:
        """Every declaration in source order, for building a `KindIndex`.

        Chunked for the same reason as ``replay`` (F94); the sort key sits at a
        different column here, which is why the positions are named constants.
        """
        for rows in self._chunks(
            "area_id, oblast, kind, state, ts_source, ts_ingest, "
            "source_id, raw_fields",
            "kind_events",
        ):
            for row in rows:
                yield KindEvent(
                    area_id=row[0],
                    oblast=row[1],
                    kind=ThreatKind(row[2]),
                    state=KindState(row[3]),
                    ts_source=datetime.fromisoformat(row[4]),
                    ts_ingest=datetime.fromisoformat(row[5]),
                    source_id=row[6],
                    raw_fields=json.loads(row[7]),
                )

    def append_levels(self, events: Iterable[LevelEvent], *,
                      read_at: datetime | None = None) -> int:
        """Persist level declarations. One row per declaration, however often seen.

        Idempotent by content hash like the other streams, and here the
        idempotence is the mechanism rather than a safeguard: the adapter
        hands over every open alert's current declaration on every poll, and
        a hash the table already holds is the declaration standing unchanged.
        The return value is therefore the number of *new* declarations - a
        level change, or an alert first seen with a level - and zero is the
        ordinary reading.

        **`read_at` records presence (D-063, 0.60.0.0).** The read that listed
        these declarations, stamped as that read's `feed_attempts.started_at`
        will be: every row handed over gets it as `last_read`, and as
        `first_read` when it has none. The hash cannot say a declaration is
        still listed - the same word at the same moment hashes the same on
        every poll - so without this a declaration the source stopped listing
        and one it still lists were the same row. `last_read` only moves
        forward, so a read replayed late cannot pull a newer listing back.
        Without `read_at` nothing is recorded about presence, which is the
        state of every row written before 0.60.0.0.
        """
        rows = [
            (
                event.content_hash,
                event.area_id,
                event.oblast,
                event.kind.value,
                event.level,
                _stored_form(event.level_at, "level_at"),
                _stored_form(event.ts_ingest, "ts_ingest"),
                event.source_id,
            )
            for event in events
        ]
        if not rows:
            return 0
        read = _stored_form(read_at, "read_at") if read_at is not None else None
        with closing(self._connect()) as conn:
            before = conn.execute("SELECT COUNT(*) FROM alert_levels").fetchone()[0]
            conn.executemany(
                "INSERT OR IGNORE INTO alert_levels (content_hash, area_id, oblast, kind, "
                "level, level_at, ts_ingest, source_id, first_read, last_read) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [(*row, read, read) for row in rows],
            )
            if read is not None:
                hashes = [(row[0],) for row in rows]
                conn.executemany(
                    "UPDATE alert_levels SET last_read = ? WHERE content_hash = ? "
                    "AND (last_read IS NULL OR last_read < ?)",
                    [(read, digest, read) for (digest,) in hashes],
                )
                conn.executemany(
                    "UPDATE alert_levels SET first_read = ? WHERE content_hash = ? "
                    "AND first_read IS NULL",
                    [(read, digest) for (digest,) in hashes],
                )
            conn.commit()
            after = conn.execute("SELECT COUNT(*) FROM alert_levels").fetchone()[0]
        return int(after - before)

    def listed_levels(
        self, read: datetime, until: datetime | None = None
    ) -> list[tuple[str, ThreatKind, str, datetime, datetime]]:
        """Declarations some read started at or after `read` listed (D-063).

        `(area_id, kind, word, level_at, last_read)`, declared at or before
        `until` when it is given. The population a picture at a moment whose
        read in effect is `read` can be drawn from: a declaration whose newest
        listing is older than that read was not listed by it.
        """
        clauses = ["last_read IS NOT NULL", "last_read >= ?"]
        values: list[Any] = [_stored_form(read, "read")]
        if until is not None:
            clauses.append("level_at <= ?")
            values.append(_stored_form(until, "until"))
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT area_id, kind, level, level_at, last_read FROM alert_levels "
                f"WHERE {' AND '.join(clauses)}",
                values,
            ).fetchall()
        return [
            (str(row[0]), ThreatKind(row[1]), str(row[2]),
             datetime.fromisoformat(row[3]), datetime.fromisoformat(row[4]))
            for row in rows
        ]

    def levels_listed_since(self) -> datetime | None:
        """The stamp of the first read that recorded which declarations it listed.

        The start of the presence record (D-063): before that read took effect
        no row says what any read listed, and a level there is unrecorded
        rather than absent. None while no read has recorded one.
        """
        with closing(self._connect()) as conn:
            found = conn.execute(
                "SELECT MIN(first_read) FROM alert_levels WHERE first_read IS NOT NULL"
            ).fetchone()[0]
        return None if found is None else datetime.fromisoformat(found)

    def iter_reads_back(
        self, feed: str, at: datetime
    ) -> Generator[tuple[datetime, float | None], None, None]:
        """Successful reads started at or before `at`, newest first.

        `(started_at, elapsed_s)`: the stamp that names a read and how long it
        took to have the page in hand, which together say from when the read
        speaks (`mavo.levels.Read`). A cursor rather than a list, over
        `idx_attempts_feed`: the reader stops at the first read it needs.
        """
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT started_at, elapsed_s FROM feed_attempts "
                "WHERE feed = ? AND outcome = 'read' AND started_at <= ? "
                "ORDER BY started_at DESC, rowid DESC",
                (feed, _stored_form(at, "at")),
            )
            for row in rows:
                yield datetime.fromisoformat(row[0]), row[1]

    def iter_reads_from(
        self, feed: str, at: datetime
    ) -> Generator[tuple[datetime, float | None], None, None]:
        """Successful reads started at or after `at`, oldest first, as above."""
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT started_at, elapsed_s FROM feed_attempts "
                "WHERE feed = ? AND outcome = 'read' AND started_at >= ? "
                "ORDER BY started_at ASC, rowid ASC",
                (feed, _stored_form(at, "at")),
            )
            for row in rows:
                yield datetime.fromisoformat(row[0]), row[1]

    def replay_levels(self) -> Iterator[LevelEvent]:
        """Every declaration, oldest declared first, then by first observation."""
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT area_id, oblast, kind, level, level_at, ts_ingest, source_id "
                "FROM alert_levels ORDER BY level_at, ts_ingest"
            ).fetchall()
        for row in rows:
            yield LevelEvent(
                area_id=row[0],
                oblast=row[1],
                kind=ThreatKind(row[2]),
                level=row[3],
                level_at=datetime.fromisoformat(row[4]),
                ts_ingest=datetime.fromisoformat(row[5]),
                source_id=row[6],
            )

    def newest_level_by_area_kind(self) -> dict[tuple[str, ThreatKind], LevelEvent]:
        """The most recent declaration for every `(area, kind)` that ever had one.

        Newest by `level_at`, the source's stamp, never by observation order:
        two declarations can be observed in one poll and the later-declared
        one is current whichever the payload listed first (D-050).

        **Not the level a reader is shown, and not to be joined to one (D-063,
        MT18).** It knows nothing of which declarations the source still
        lists: joined on the key alone it paints a new alarm with the colour
        its predecessor ended on, and keeps a level the source stopped listing
        beside an alarm that goes on. The published level is `mavo.levels`,
        decided by `listed_levels` and the API's reads.
        """
        newest: dict[tuple[str, ThreatKind], LevelEvent] = {}
        for event in self.replay_levels():
            key = (event.area_id, event.kind)
            held = newest.get(key)
            if held is None or event.level_at > held.level_at:
                newest[key] = event
        return newest

    def count_levels(self) -> int:
        with closing(self._connect()) as conn:
            return int(conn.execute("SELECT COUNT(*) FROM alert_levels").fetchone()[0])

    def append_communiques(self, feed: str, communiques: Iterable[Any]) -> int:
        """Insert communiques, ignoring ones already present. Returns rows added.

        Idempotence is by the communique's own content digest and not by its
        identifier, because the feed edits in place: `updated_at` moves and the
        identifier does not, so a store keyed on the identifier could not tell
        a re-publication from a rewrite. Keying on content means an edit lands
        as a second row and both readings survive, which is what a record is
        for.

        `feed` is stated by the caller. Nothing here infers it, because the
        payload does not carry it.
        """
        now = _stored_form(datetime.now(UTC), "ts_ingest")
        rows = [
            (
                item.digest(),
                feed,
                item.id,
                now,
                json.dumps(
                    [[p.slug, p.name, p.city] for p in item.provinces],
                    sort_keys=True,
                    ensure_ascii=False,
                ),
                json.dumps(item.fields, sort_keys=True, ensure_ascii=False),
            )
            for item in communiques
        ]
        if not rows:
            return 0
        with closing(self._connect()) as conn:
            before = conn.total_changes
            conn.executemany(
                "INSERT OR IGNORE INTO communiques (digest, feed, source_id, ts_ingest, "
                "provinces, fields) VALUES (?, ?, ?, ?, ?, ?)",
                rows,
            )
            conn.commit()
            return conn.total_changes - before

    def count_communiques(self, feed: str | None = None) -> int:
        """Rows held, for the whole table or one feed."""
        with closing(self._connect()) as conn:
            if feed is None:
                return int(conn.execute("SELECT COUNT(*) FROM communiques").fetchone()[0])
            return int(
                conn.execute(
                    "SELECT COUNT(*) FROM communiques WHERE feed = ?", (feed,)
                ).fetchone()[0]
            )

    def replay_communiques(self, feed: str) -> Iterator[dict[str, Any]]:
        """Every communique held for one feed, oldest reading first.

        Ordered by ingest time and then by digest, because ingest time ties
        whenever one poll stored several rows and a tie broken by nothing is a
        different order on every read.
        """
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT source_id, ts_ingest, provinces, fields FROM communiques "
                "WHERE feed = ? ORDER BY ts_ingest, digest",
                (feed,),
            ).fetchall()
        for row in rows:
            yield {
                "source_id": row[0],
                "ts_ingest": row[1],
                "provinces": json.loads(row[2]),
                "fields": json.loads(row[3]),
            }

    def communiques_by_digest(self, digests: Sequence[str]) -> dict[str, dict[str, Any]]:
        """The communique rows a snapshot names, keyed on the digest it names them by.

        A digest the store does not hold is absent from the result rather than
        mapped to an empty row, so a caller can tell a snapshot it can fully
        read from one pointing at a row nobody wrote (0.55.0.0).
        """
        found: dict[str, dict[str, Any]] = {}
        wanted = list(dict.fromkeys(digests))
        with closing(self._connect()) as conn:
            for chunk in self._plain_chunks(wanted):
                marks = ", ".join("?" for _ in chunk)
                for row in conn.execute(
                    "SELECT digest, source_id, ts_ingest, provinces, fields "
                    f"FROM communiques WHERE digest IN ({marks})",
                    tuple(chunk),
                ):
                    found[str(row[0])] = {
                        "digest": row[0],
                        "source_id": row[1],
                        "ts_ingest": row[2],
                        "provinces": json.loads(row[3]),
                        "fields": json.loads(row[4]),
                    }
        return found

    @staticmethod
    def _plain_chunks(items: list[str]) -> Iterator[list[str]]:
        for start in range(0, len(items), _QUERY_CHUNK):
            yield items[start:start + _QUERY_CHUNK]

    @staticmethod
    def snapshot_digest(members: Sequence[str]) -> str:
        """The digest of an ordered member list, as `feed_snapshots.digest` holds it."""
        payload = json.dumps(list(members), ensure_ascii=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("ascii")).hexdigest()

    def record_snapshot(
        self,
        feed: str,
        url: str,
        observed_at: datetime,
        members: Sequence[str],
    ) -> bool:
        """Write what one read served, when it differs from the newest list held.

        Returns True when a row was written. **Compared against the newest row
        for the same address and nothing else (D-054)**: a list equal to one
        seen an hour earlier but different from the one seen five minutes
        earlier is a change and is written, which is the return a primary key
        on the digest would have swallowed.

        An empty list is a list. A page that was read and held nothing is the
        ordinary quiet day on this feed and is recorded as one; a refusal
        never reaches this method, because there was no page to list.
        """
        ordered = [str(member) for member in members]
        digest = self.snapshot_digest(ordered)
        stamp = _stored_form(observed_at, "observed_at")
        with closing(self._connect()) as conn:
            newest = conn.execute(
                "SELECT digest FROM feed_snapshots WHERE feed = ? AND url = ? "
                "ORDER BY observed_at DESC, rowid DESC LIMIT 1",
                (feed, url),
            ).fetchone()
            if newest is not None and str(newest[0]) == digest:
                return False
            conn.execute(
                "INSERT INTO feed_snapshots (observed_at, feed, url, digest, members) "
                "VALUES (?, ?, ?, ?, ?)",
                (stamp, feed, url, digest, json.dumps(ordered, ensure_ascii=True)),
            )
            conn.commit()
        return True

    def newest_snapshot(
        self, feed: str, url: str, at: datetime | None = None
    ) -> dict[str, Any] | None:
        """The newest list one address served at or before ``at``.

        None when nothing was ever recorded for it, which is unknown and not
        an empty list. ``at`` defaults to the newest row of all; a caller
        reconstructing a past moment passes it, and whether the reads between
        that row and the moment actually happened is `feed_attempts`' answer,
        not this table's.
        """
        clauses = ["feed = ?", "url = ?"]
        values: list[Any] = [feed, url]
        if at is not None:
            clauses.append("observed_at <= ?")
            values.append(_stored_form(at, "at"))
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT observed_at, digest, members FROM feed_snapshots "
                f"WHERE {' AND '.join(clauses)} "
                "ORDER BY observed_at DESC, rowid DESC LIMIT 1",
                tuple(values),
            ).fetchone()
        if row is None:
            return None
        return {"observed_at": row[0], "digest": row[1], "members": json.loads(row[2])}

    def snapshots(
        self,
        feed: str,
        url: str,
        since: datetime | None = None,
        until: datetime | None = None,
    ) -> tuple[dict[str, Any], ...]:
        """Every list one address served between two moments, oldest first.

        The range form of `newest_snapshot`, for a caller that walks a window
        instead of asking about one moment (D-058). Same window semantics as
        `attempts`: ``since`` inclusive, ``until`` exclusive, both compared in
        stored form. A row is a change of list and not a read, so a window with
        no row is a window in which the list did not change *as far as the
        reads went*; whether reads went at all is `feed_attempts`' answer.
        """
        clauses = ["feed = ?", "url = ?"]
        values: list[Any] = [feed, url]
        if since is not None:
            clauses.append("observed_at >= ?")
            values.append(_stored_form(since, "since"))
        if until is not None:
            clauses.append("observed_at < ?")
            values.append(_stored_form(until, "until"))
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT observed_at, digest, members FROM feed_snapshots "
                f"WHERE {' AND '.join(clauses)} "
                "ORDER BY observed_at, rowid",
                tuple(values),
            ).fetchall()
        return tuple(
            {"observed_at": row[0], "digest": row[1], "members": json.loads(row[2])}
            for row in rows
        )

    def count_snapshots(self, feed: str | None = None) -> int:
        """Rows held, for the whole table or one feed."""
        with closing(self._connect()) as conn:
            if feed is None:
                return int(conn.execute("SELECT COUNT(*) FROM feed_snapshots").fetchone()[0])
            return int(
                conn.execute(
                    "SELECT COUNT(*) FROM feed_snapshots WHERE feed = ?", (feed,)
                ).fetchone()[0]
            )

    def append_airspace_zones(self, feed: str, zones: Iterable[Any]) -> int:
        """Insert structures and their shapes, ignoring what is already held.

        Returns structure rows added. Idempotent on content, like
        `append_communiques` and for its reason: the plan edits a reservation
        in place, and a store keyed on the designator could not tell a
        re-publication from an activation. Shapes are written first and keyed
        on their own digest, so a zone row never points at a shape nobody
        wrote.
        """
        now = _stored_form(datetime.now(UTC), "ts_ingest")
        items = list(zones)
        if not items:
            return 0
        shapes = [
            (item.geometry_digest(), item.geometry_text(), now) for item in items
        ]
        rows = [
            (
                item.digest(),
                feed,
                item.designator,
                item.kind,
                item.geometry_digest(),
                item.reservations_text(),
                now,
            )
            for item in items
        ]
        with closing(self._connect()) as conn:
            conn.executemany(
                "INSERT OR IGNORE INTO airspace_geometries (digest, geometry, ts_ingest) "
                "VALUES (?, ?, ?)",
                shapes,
            )
            before = conn.total_changes
            conn.executemany(
                "INSERT OR IGNORE INTO airspace_zones (digest, feed, designator, kind, "
                "geometry, reservations, ts_ingest) VALUES (?, ?, ?, ?, ?, ?, ?)",
                rows,
            )
            conn.commit()
            return conn.total_changes - before

    def append_strike_tallies(self, rows: Iterable[Any]) -> int:
        """Insert readings of `@kpszsu`, ignoring what is already held.

        Returns rows added. Idempotent on content for the reason
        `append_airspace_zones` is: the reader polls every five minutes and the
        same summary stands on the page for hours, so a key on the post id
        would either refuse the second reading or overwrite the first. Keyed on
        the digest of the post and its text, an edited post lands beside its
        earlier reading and neither is lost.

        No `feed` column, unlike the tables above. This one holds one channel's
        posts and each row carries the post's own address, which is a stronger
        statement than a feed name: it says which message a figure came from.
        """
        now = _stored_form(datetime.now(UTC), "ts_ingest")
        items = list(rows)
        if not items:
            return 0
        payload = [
            (
                row.digest(),
                row.post_id,
                _stored_form(row.posted_at, "posted_at"),
                now,
                row.kind,
                row.status,
                row.night,
                _stored_form(row.as_of, "as_of") if row.as_of is not None else None,
                json.dumps(row.tally, ensure_ascii=False) if row.tally is not None else None,
                json.dumps(list(row.checks), ensure_ascii=False),
                row.raw_text,
                row.source_url,
                row.reader,
            )
            for row in items
        ]
        with closing(self._connect()) as conn:
            before = conn.total_changes
            conn.executemany(
                "INSERT OR IGNORE INTO strike_tallies (digest, post_id, posted_at, "
                "ts_ingest, kind, status, night, as_of, tally, checks, raw_text, "
                "source_url, reader) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                payload,
            )
            conn.commit()
            return conn.total_changes - before

    def newest_strike_night(self) -> dict[str, Any] | None:
        """The latest night that was read: `newest_strike` for the night."""
        return self.newest_strike("night")

    def newest_strike(self, kind: str) -> dict[str, Any] | None:
        """The latest night, or day, that was read, by the date it covers.

        Ordered by `night` and not by `posted_at`, because the summary of a
        night can be posted after a correction about an older one, and the
        reader shows the latest night rather than the latest message. Ties
        broken by `posted_at`, so a re-read of one night takes the later
        reading, and then by insertion, so a reading by a newer reader of the
        same post takes over from the older one (D-070). Refusals are excluded
        here rather than by the caller, because a correction carries no
        figures. The kind is a filter, never a mix: a day covers hours a night
        also covers (D-056 clause 7), and the two are published as two keys.
        """
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT post_id, posted_at, status, night, as_of, tally, checks, "
                "source_url, reader FROM strike_tallies "
                "WHERE kind = ? AND status IN ('ok', 'flagged') AND night IS NOT NULL "
                "ORDER BY night DESC, posted_at DESC, rowid DESC LIMIT 1",
                (kind,),
            ).fetchone()
        if row is None:
            return None
        return {
            "post_id": row[0],
            "posted_at": row[1],
            "status": row[2],
            "night": row[3],
            "as_of": row[4],
            "tally": json.loads(row[5]) if row[5] is not None else None,
            "checks": json.loads(row[6]),
            "source_url": row[7],
            "reader": row[8],
        }

    def strike_nights_since(self, start: str) -> tuple[dict[str, Any], ...]:
        """The nights from `start`: `strike_since` for the night."""
        return self.strike_since("night", start)

    def strike_since(self, kind: str, start: str) -> tuple[dict[str, Any], ...]:
        """One reading per night, or per day, from `start` onwards, oldest first (D-057).

        `newest_strike_night` answers which night is the latest; this answers
        which nights there are. The two share a filter, so the last entry here
        is the row that block publishes and a reader cannot find the tally
        above the windows disagreeing with the last column of the chart.

        **One row per night, and the latest reading of it.** A night can hold
        several rows - a summary re-read after an edit, a backfill run twice -
        and a series carrying both would draw the night twice. The order is
        the order `newest_strike_night` picks by, so the reading kept here is
        the reading published there.

        `start` is a Kyiv calendar date in the form the rows hold, YYYY-MM-DD.
        The comparison is lexicographic, which is chronological over ISO dates
        of one form, and the column holds no other form: `night` is written
        from `date.isoformat()` and from nothing else.
        """
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT post_id, posted_at, status, night, as_of, tally, checks, "
                "source_url, reader FROM strike_tallies "
                "WHERE kind = ? AND status IN ('ok', 'flagged') "
                "AND night IS NOT NULL AND night >= ? "
                "ORDER BY night DESC, posted_at DESC, rowid DESC",
                (kind, start),
            ).fetchall()
        kept: dict[str, dict[str, Any]] = {}
        for row in rows:
            night = str(row[3])
            if night in kept:
                continue
            kept[night] = {
                "post_id": row[0],
                "posted_at": row[1],
                "status": row[2],
                "night": night,
                "as_of": row[4],
                "tally": json.loads(row[5]) if row[5] is not None else None,
                "checks": json.loads(row[6]),
                "source_url": row[7],
                "reader": row[8],
            }
        return tuple(kept[night] for night in sorted(kept))

    def strike_posts_read_by_other(self, reader: str) -> tuple[dict[str, Any], ...]:
        """Every stored post whose newest reading was made by another reader.

        The input to `mavo kpszsu --reread` (D-070): the raw text a row keeps
        is the evidence, so a rule change re-reads it from here rather than
        from the network. A post is listed once, by its newest row, so a post
        already re-read is not read again, and a post edited after it was
        stored is listed by the text it carries now.
        """
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT post_id, posted_at, raw_text, reader FROM strike_tallies "
                "ORDER BY post_id, posted_at DESC, rowid DESC"
            ).fetchall()
        newest: dict[int, dict[str, Any]] = {}
        for row in rows:
            newest.setdefault(int(row[0]), {
                "post_id": int(row[0]), "posted_at": row[1],
                "raw_text": row[2], "reader": row[3]})
        return tuple(one for _, one in sorted(newest.items()) if one["reader"] != reader)

    def count_strike_tallies(self) -> int:
        with closing(self._connect()) as conn:
            return int(conn.execute("SELECT COUNT(*) FROM strike_tallies").fetchone()[0])

    def airspace_zones_by_digest(self, digests: Sequence[str]) -> dict[str, dict[str, Any]]:
        """The structure rows a snapshot names, each with its shape joined in.

        A zone whose shape row is missing is left out, like a digest the store
        does not hold, so the caller sees one kind of absence and refuses the
        snapshot rather than drawing a structure with no outline.
        """
        found: dict[str, dict[str, Any]] = {}
        wanted = list(dict.fromkeys(digests))
        with closing(self._connect()) as conn:
            for chunk in self._plain_chunks(wanted):
                marks = ", ".join("?" for _ in chunk)
                for row in conn.execute(
                    "SELECT z.digest, z.designator, z.kind, z.reservations, g.geometry "
                    "FROM airspace_zones AS z JOIN airspace_geometries AS g "
                    f"ON g.digest = z.geometry WHERE z.digest IN ({marks})",
                    tuple(chunk),
                ):
                    found[str(row[0])] = {
                        "digest": row[0],
                        "designator": row[1],
                        "kind": row[2],
                        "reservations": json.loads(row[3]),
                        "geometry": json.loads(row[4]),
                    }
        return found

    def count_airspace_zones(self) -> int:
        with closing(self._connect()) as conn:
            return int(conn.execute("SELECT COUNT(*) FROM airspace_zones").fetchone()[0])

    def record_read(
        self,
        feed: str,
        url: str,
        started_at: datetime,
        items: int,
        unreadable: int,
        elapsed_s: float | None = None,
        first_id: int | None = None,
        last_id: int | None = None,
        detail: str | None = None,
    ) -> None:
        """Log a poll that returned a page. `items` may legitimately be zero.

        ``detail`` is the same column a refusal writes its reason to. On a
        read it carries a note about the page that is not a failure - from
        0.52.0.0, the type strings the API sent that the adapter had no row
        for (T83) - and stays NULL when there is nothing to note.

        Separate from ``record_refusal`` so that a caller cannot write a
        refusal carrying `items=0`. That single confusion is the one this
        table exists to prevent, and a shared writer with optional arguments
        would leave it one keyword away.

        ``elapsed_s`` defaults to None rather than to 0.0 because a caller
        that does not time itself has not measured a duration of zero.
        """
        self._record(feed, url, started_at, "read", items, unreadable, detail,
                     elapsed_s, first_id, last_id)

    def record_refusal(
        self,
        feed: str,
        url: str,
        started_at: datetime,
        detail: str,
        elapsed_s: float | None = None,
    ) -> None:
        """Log a poll that returned nothing readable. `items` stays NULL.

        NULL is not zero here and the distinction is the property: zero means
        the publisher said there is nothing, NULL means we did not find out.
        """
        # No id bounds on a refusal: there was no page to bound. They stay NULL
        # rather than repeating the previous poll's, which would make a run of
        # refusals look like a run of identical pages.
        self._record(feed, url, started_at, "refused", None, None, detail,
                     elapsed_s, None, None)

    def _record(
        self,
        feed: str,
        url: str,
        started_at: datetime,
        outcome: str,
        items: int | None,
        unreadable: int | None,
        detail: str | None,
        elapsed_s: float | None,
        first_id: int | None,
        last_id: int | None,
    ) -> None:
        row = (
            _stored_form(started_at, "started_at"),
            feed,
            url,
            outcome,
            items,
            unreadable,
            detail,
            elapsed_s,
            first_id,
            last_id,
        )
        with closing(self._connect()) as conn:
            conn.execute(
                "INSERT INTO feed_attempts (started_at, feed, url, outcome, items, "
                "unreadable, detail, elapsed_s, first_id, last_id) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                row,
            )
            conn.commit()

    def attempts(
        self,
        feed: str,
        since: datetime | None = None,
        until: datetime | None = None,
    ) -> tuple[dict[str, Any], ...]:
        """Every poll logged for one feed, oldest first, materialised.

        For callers that want the whole window in hand - the RSO tests, a
        five-row day. `iter_attempts` is the same query streamed, and it is
        what `mavo attempts` reads, because "read by a person" stopped
        implying "small" the day the channel joined this table (D-036).

        ``since`` is inclusive and ``until`` exclusive, so two adjacent
        windows partition the rows between them instead of both claiming the
        row on the boundary. Both are compared in stored form - ISO text
        normalised to UTC - because that is what the column holds and what
        `ORDER BY` on it means.
        """
        clauses = ["feed = ?"]
        values: list[Any] = [feed]
        if since is not None:
            clauses.append("started_at >= ?")
            values.append(_stored_form(since, "since"))
        if until is not None:
            clauses.append("started_at < ?")
            values.append(_stored_form(until, "until"))
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT started_at, url, outcome, items, unreadable, detail, elapsed_s, "
                "first_id, last_id "
                f"FROM feed_attempts WHERE {' AND '.join(clauses)} "
                "ORDER BY started_at, rowid",
                tuple(values),
            ).fetchall()
        return tuple(
            {
                "started_at": row[0],
                "url": row[1],
                "outcome": row[2],
                "items": row[3],
                "unreadable": row[4],
                "detail": row[5],
                "elapsed_s": row[6],
                "first_id": row[7],
                "last_id": row[8],
            }
            for row in rows
        )

    def iter_attempts(
        self,
        feed: str,
        since: datetime | None = None,
        until: datetime | None = None,
    ) -> Iterator[dict[str, Any]]:
        """Every poll logged for one feed, oldest first, one row at a time.

        The streaming half of ``attempts`` (0.43.0.0). That method materialises
        the window as a tuple of dicts, which was written for RSO at five rows
        a run and is the wrong shape for the channel at 2,618 rows a day:
        measured at 3.6 s and ~248 MiB of dicts over one synthetic year. This
        yields instead, so `mavo attempts` over an unbounded window costs one
        row of memory however old the store grows. `attempts` remains for
        callers that want the tuple and says so.

        Same window semantics: ``since`` inclusive, ``until`` exclusive.
        """
        clauses = ["feed = ?"]
        values: list[Any] = [feed]
        if since is not None:
            clauses.append("started_at >= ?")
            values.append(_stored_form(since, "since"))
        if until is not None:
            clauses.append("started_at < ?")
            values.append(_stored_form(until, "until"))
        with closing(self._connect()) as conn:
            rows = conn.execute(
                "SELECT started_at, url, outcome, items, unreadable, detail, elapsed_s, "
                "first_id, last_id "
                f"FROM feed_attempts WHERE {' AND '.join(clauses)} "
                "ORDER BY started_at, rowid",
                tuple(values),
            )
            for row in rows:
                yield {
                    "started_at": row[0],
                    "url": row[1],
                    "outcome": row[2],
                    "items": row[3],
                    "unreadable": row[4],
                    "detail": row[5],
                    "elapsed_s": row[6],
                    "first_id": row[7],
                    "last_id": row[8],
                }

    def newest_attempt_at(
        self, feed: str, url: str | None = None, at: datetime | None = None
    ) -> str | None:
        """Stored form of the most recent poll of this feed, whatever happened.

        `ORDER BY started_at DESC LIMIT 1` over `idx_attempts_feed`, so it stops
        at the first row rather than walking the feed. The window forms in
        `attempts` and `iter_attempts` cannot answer this: a feed that has been
        stalled for a day and a half has no row inside any window short enough
        to be cheap, and an empty window would read as a feed that never
        existed. This is the tail, unbounded, and it costs one seek.

        None when this feed has never left a row, which is genuinely unknown.
        ``url`` narrows the tail to one address of the feed (0.55.0.0): RSO is
        five addresses under one feed name, and the one the map reads can be
        refused while the other four answer.

        ``at`` makes it the tail as it stood at that moment: the newest poll
        started at or before it (D-058). Omitted, it is the tail of the table,
        which is what every live caller wants; a caller composing a past moment
        passes it, or it describes that moment with polls made after it.
        """
        return self._tail(feed, None, url, at)

    def newest_read_at(
        self, feed: str, url: str | None = None, at: datetime | None = None
    ) -> str | None:
        """Stored form of the most recent poll of this feed that succeeded.

        The quantity a liveness check turns on: an attempt that happened proves
        a timer is running, and only a *read* proves data arrived. ``at`` as in
        `newest_attempt_at`.
        """
        return self._tail(feed, "read", url, at)

    def oldest_attempt_at(self, feed: str, url: str | None = None) -> str | None:
        """Stored form of the first poll of this feed ever recorded, or None.

        The start of the record, which is not the start of the world: before
        this row the store cannot say what the feed held, and a layer drawn
        from the feed has to say *not recorded* there rather than *nothing*
        (D-058). One seek over `idx_attempts_feed`, like the tail.
        """
        clauses = ["feed = ?"]
        values: list[Any] = [feed]
        if url is not None:
            clauses.append("url = ?")
            values.append(url)
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT started_at FROM feed_attempts "
                f"WHERE {' AND '.join(clauses)} "
                "ORDER BY started_at ASC, rowid ASC LIMIT 1",
                tuple(values),
            ).fetchone()
        return str(row[0]) if row and row[0] is not None else None

    def newest_refusal_detail(
        self, feed: str, url: str | None = None, at: datetime | None = None
    ) -> str | None:
        """`detail` of the most recent refusal, for classifying why.

        Reported, never load-bearing. A refusal that carried no detail returns
        None rather than an empty string, because "we did not record why" and
        "there was no reason given" are different and only one of them is a
        fact about the far end. ``at`` as in `newest_attempt_at`.
        """
        clauses = ["feed = ?", "outcome = ?"]
        values: list[Any] = [feed, "refused"]
        if url is not None:
            clauses.append("url = ?")
            values.append(url)
        if at is not None:
            clauses.append("started_at <= ?")
            values.append(_stored_form(at, "at"))
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT detail FROM feed_attempts "
                f"WHERE {' AND '.join(clauses)} "
                "ORDER BY started_at DESC, rowid DESC LIMIT 1",
                tuple(values),
            ).fetchone()
        return str(row[0]) if row and row[0] is not None else None

    def _tail(
        self,
        feed: str,
        outcome: str | None,
        url: str | None = None,
        at: datetime | None = None,
    ) -> str | None:
        clauses = ["feed = ?"]
        values: list[Any] = [feed]
        if outcome is not None:
            clauses.append("outcome = ?")
            values.append(outcome)
        if url is not None:
            clauses.append("url = ?")
            values.append(url)
        if at is not None:
            clauses.append("started_at <= ?")
            values.append(_stored_form(at, "at"))
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT started_at FROM feed_attempts "
                f"WHERE {' AND '.join(clauses)} "
                "ORDER BY started_at DESC, rowid DESC LIMIT 1",
                tuple(values),
            ).fetchone()
        return str(row[0]) if row and row[0] is not None else None

    def newest_read(
        self, feed: str, url: str | None = None, at: datetime | None = None
    ) -> dict[str, Any] | None:
        """The most recent successful read of a feed, or of one of its addresses.

        The row rather than its stamp, because the Polish blocks need what the
        read counted beside when it happened: `unreadable` is how many features
        that very page refused (0.55.0.0). None when no read is on record.

        ``at``: the newest read started at or before that moment (D-058), the
        rule `newest_snapshot` has had since 0.55.0.0. Until this release the
        composers passed a moment and read the table's tail whatever it was,
        so a past moment was drawn with a later list (F188).
        """
        clauses = ["feed = ?", "outcome = ?"]
        values: list[Any] = [feed, "read"]
        if url is not None:
            clauses.append("url = ?")
            values.append(url)
        if at is not None:
            clauses.append("started_at <= ?")
            values.append(_stored_form(at, "at"))
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT started_at, url, items, unreadable, detail FROM feed_attempts "
                f"WHERE {' AND '.join(clauses)} "
                "ORDER BY started_at DESC, rowid DESC LIMIT 1",
                tuple(values),
            ).fetchone()
        if row is None:
            return None
        return {
            "started_at": row[0],
            "url": row[1],
            "items": row[2],
            "unreadable": row[3],
            "detail": row[4],
        }

    def newest_page_id(self, feed: str) -> int | None:
        """The highest post id this feed has ever been observed to serve.

        The cursor `mavo collect` seeds itself from, and the reason F123 could
        not be fixed inside the source object: a `oneshot` process has no
        previous poll, so the baseline has to survive the process that measured
        it.

        **Highest, not most recent.** A page that came back short or out of
        order must not move the cursor backwards, because a cursor that
        retreats reports the messages between as newly skipped and counts the
        same window twice. `MAX` over the column is one expression and cannot
        drift from that sentence.

        None when no attempt for this feed has ever carried ids, which is the
        first poll and is genuinely unknown rather than zero.
        """
        with closing(self._connect()) as conn:
            row = conn.execute(
                "SELECT MAX(last_id) FROM feed_attempts WHERE feed = ?", (feed,)
            ).fetchone()
        return int(row[0]) if row and row[0] is not None else None

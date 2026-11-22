"""Command line entry point.

Subcommands are grouped under a single ``mavo`` prefix. Every command runs
without credentials and without network access; the repository must be usable by
somebody who has neither.
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
import time
from collections.abc import Sequence
from datetime import UTC, date, datetime
from pathlib import Path

from mavo import __version__, strike
from mavo.analysis import build as build_analysis
from mavo.areas import AreaTable
from mavo.attempts import main as attempts_main
from mavo.backfill import (
    DirectoryBusy,
    DirectoryLock,
    backfill,
    contiguity_gaps,
    lowest_on_disk,
)
from mavo.errors import SourceUnavailable
from mavo.evaluate import run_policy, run_rule
from mavo.latency import main as latency_main
from mavo.level_reading import main as level_reading_main
from mavo.levels import Horizon, LevelIndex, StoreLevels, live_index, read_horizon
from mavo.liveness import PRODUCTION_FEEDS, EventStamps, FeedLiveness
from mavo.liveness import liveness as measure_liveness
from mavo.obs import from_environment as sink_from_environment
from mavo.poland import FAILED as POLAND_FAILED
from mavo.poland import FAILED_BLOCK as STRIKE_FAILED
from mavo.poland import Block as StrikeBlock
from mavo.poland import PolandBlocks
from mavo.poland import measure as measure_poland
from mavo.policy import Regime, policy_of
from mavo.rcb_recent import measure as measure_rcb_recent
from mavo.recorder import main as record_week_main
from mavo.report import (
    DEFAULT_TRAILING_DAYS,
    DEFAULT_VALID_FOR_S,
    FEED_WINDOW_S,
    HISTORY_WINDOWS_DAYS,
    SCHEMA_VERSION,
    FeedState,
    Report,
    compose,
    publish,
    render_text,
    write_analysis,
    write_contract,
    write_feed,
    write_history,
    write_timeline,
)
from mavo.rules import CANDIDATE_RULES, conjunction, drone_conjunction
from mavo.schema import (
    AlertState,
    Provenance,
    ThreatEvent,
    ThreatKind,
    is_clear,
    redate_reassertions,
)
from mavo.sources import kpszsu
from mavo.sources.fixture import FixtureSource, generate_history
from mavo.sources.pansa import FEED as PANSA_FEED
from mavo.sources.pansa import SOURCE_URL as PANSA_URL
from mavo.sources.pansa import TIMEOUT_S as PANSA_TIMEOUT_S
from mavo.sources.pansa import poll_once as pansa_poll_once
from mavo.sources.rso import ALL_SCOPE_URL as RSO_ALL_SCOPE_URL
from mavo.sources.rso import CATEGORIES as RSO_CATEGORIES
from mavo.sources.rso import FEED as RSO_FEED
from mavo.sources.rso import SCOPE_OMITS as RSO_SCOPE_OMITS
from mavo.sources.rso import Page as RsoPage
from mavo.sources.rso import page_url as rso_page_url
from mavo.sources.rso import poll_once as rso_poll_once
from mavo.sources.rso import unseen_by_scope as rso_unseen_by_scope
from mavo.sources.rso import unwalked as rso_unwalked
from mavo.sources.telegram import CHANNEL_URL, poll_once
from mavo.sources.telegram import FEED as CHANNEL_FEED
from mavo.sources.ukrainealarm import API_BASE, read_key
from mavo.sources.ukrainealarm_source import (
    SNAPSHOT_MAX_AGE_S,
    UkrainealarmSource,
    _load_snapshot,
)
from mavo.store import EventStore, migration_lines
from mavo.strike import block as measure_strike
from mavo.strike import day_block as measure_strike_day
from mavo.strike import day_history as measure_strike_day_history
from mavo.strike import history as measure_strike_history
from mavo.timeline import WINDOW_DAYS as TIMELINE_DAYS
from mavo.timeline import build as build_timeline
from mavo.timeline import interval_counts, picture_from_file, picture_from_store
from mavo.transport import StubTransport, Transport, UrllibTransport


def _cmd_fixture(args: argparse.Namespace) -> int:
    nights = generate_history(weeks=args.weeks, seed=args.seed)
    store = EventStore(Path(args.out))
    _announce_migrations(store)
    added = store.append(FixtureSource(nights).poll())
    crossings = sum(1 for night in nights if night.had_crossing)
    print(f"nights={len(nights)} events_added={added} crossings={crossings}")
    print(f"store={args.out} total_events={store.count()}")
    return 0


def _cmd_gate(args: argparse.Namespace) -> int:
    nights = generate_history(weeks=args.weeks, seed=args.seed)
    print(f"synthetic history: {len(nights)} nights, "
          f"{sum(1 for n in nights if n.had_crossing)} crossings")
    print("NOTE: synthetic input. This validates the gate, not any hypothesis.\n")
    failures = 0
    for rule_id, rule in CANDIDATE_RULES.items():
        run = run_rule(rule_id, rule, nights)
        print(run.summary())
        if not run.verdict.passes:
            failures += 1
    print(f"\n{failures}/{len(CANDIDATE_RULES)} candidate rules fail the gate")
    return 0


CANDIDATE_REGIMES = [
    (Regime.MISSILE, "CONJ-missile", conjunction),
    (Regime.DRONE, "CONJ-drone", drone_conjunction),
]

DEFAULT_POLICY = policy_of(CANDIDATE_REGIMES)


def _cmd_policy(args: argparse.Namespace) -> int:
    nights = generate_history(weeks=args.weeks, seed=args.seed)
    print(f"synthetic history: {len(nights)} nights, "
          f"{sum(1 for n in nights if n.had_crossing)} crossings")
    print("NOTE: synthetic input. This validates the split, not any hypothesis.\n")
    print(run_policy(DEFAULT_POLICY, nights).summary())
    return 0


def _cmd_backfill(args: argparse.Namespace) -> int:
    transport: Transport = StubTransport(Path(args.stub).read_text(encoding="utf-8")) \
        if args.stub else UrllibTransport()
    out = Path(args.out)
    before = args.before
    if args.resume:
        if before is not None:
            print("REFUSED: --resume and --before both given; they name different cursors")
            return 2
        before = lowest_on_disk(out)
        # Stated, not inferred. A 2900-page run that is interrupted otherwise
        # costs a full re-walk of what is already on disk, and a command whose
        # start point depends on directory contents has to say where it started.
        print(f"resuming below id {before}" if before is not None
              else "resume requested; nothing on disk yet, starting from the newest page")
    def show_progress(pages: int, lowest: int) -> None:
        # stderr, so a redirected stdout still holds only the report. A run of
        # 2800 pages takes 25 minutes and printed nothing until it finished,
        # which made working and hung indistinguishable (F48).
        if pages % 25 == 0:
            print(f"  {pages} pages, at id {lowest}", file=sys.stderr, flush=True)

    lock = DirectoryLock(out)
    try:
        lock.acquire()
    except DirectoryBusy as busy:
        print(f"REFUSED: {busy}")
        return 6
    try:
        report = backfill(
            transport,
            out,
            max_pages=args.pages,
            before=before,
            delay_s=args.delay,
            stop_at_id=args.stop_at_id,
            progress=None if args.quiet else show_progress,
        )
    finally:
        lock.release()
    print(report.summary())

    gaps = list(contiguity_gaps(Path(args.out)))
    if gaps:
        # Printed, never summed away. A corpus with holes is usable; a corpus
        # with holes it does not name is not.
        print(f"\nCONTIGUITY: {len(gaps)} gap(s) in what is on disk")
        for first, last in gaps[:20]:
            print(f"  missing {first}..{last} ({last - first + 1} posts)")
        if len(gaps) > 20:
            print(f"  ... and {len(gaps) - 20} more")
        return 5
    print("\nCONTIGUITY: no gaps in what is on disk")
    return 0


#: Feed name for the attempts table. Its own, so a store holding both pipes can
#: say which one an observation came down and `mavo attempts` can read either.
API_FEED = "ukrainealarm"
API_URL = f"{API_BASE}/alerts"

def _announce_migrations(store: EventStore) -> None:
    """One line per schema move the open just made, in the journal a person greps.

    The sentences are `mavo.store.migration_lines`, so the two commands that
    open a store outside this module print the same words. **Every command in
    this module that constructs an `EventStore` calls this, and
    `tests/lint_domain.py` fails the build when one does not** (F168): until
    0.55.0.0 only the two collectors did, and `mavo report` - the one process
    that runs continuously on the host - created three tables in silence when
    it opened the store first after an install.
    """
    for line in migration_lines(store):
        print(line, flush=True)


def _vocabulary_detail(source: UkrainealarmSource) -> str | None:
    """What the last poll saw and could not read, for the attempt row (T83).

    Two vocabularies can drift: the type strings the kind map does not know,
    and the keys the adapter does not know. Both are persisted beside the
    attempt rather than only printed, because a journal nobody replays is not
    where a change in the source should first appear. None when neither
    drifted, never an empty string: an empty string is a claim of a reading.
    """
    parts: list[str] = []
    if source.unmapped_types:
        parts.append("unmapped types: " + ", ".join(source.unmapped_types))
    if source.unknown_keys:
        parts.append("unknown keys: " + ", ".join(source.unknown_keys))
    return "; ".join(parts) if parts else None


def _redate_against_stored_clears(
    store: EventStore, events: Sequence[ThreatEvent], observed_at: datetime
) -> tuple[ThreatEvent, ...]:
    """D-044 part 2, at the write boundary rather than inside the adapter.

    **Snapshot sources only, and the restriction is the whole correctness
    argument.** An assertion from a snapshot source means "this alarm is
    standing right now", so an ACTIVE arriving with a stamp older than a stored
    clear is a re-assertion of something this pipeline cleared in error, and
    dating it by the observation is the repair. An assertion from a *log*
    source means "a message existed at T", and an ACTIVE stamped before a later
    clear is then a historical claim that must lose the fold - re-dating it
    would resurrect an ended alert on every re-read of the same page, which is
    both wrong and not idempotent. The first draft of this function ran on both
    collectors and `test_sprint11` caught it: a repeated poll grew the log.

    Kept out of the adapter all the same. The store belongs to the collector,
    the `ThreatSource` protocol is `source_id` and `poll()`, and giving one
    adapter a database handle would put a store parameter on the fixture
    generator too. What travels into the adapter's module is nothing; what
    travels out is a decision made where both the store and the source model
    are already in scope.

    Only ACTIVE rows are asked about, so the query names the handful of keys a
    poll actually raised rather than the store.
    """
    keys = {
        (event.area_id, event.kind)
        for event in events
        if event.state is AlertState.ACTIVE
    }
    return redate_reassertions(
        events, store.newest_clear_by_area_kind(keys), observed_at
    )


def _cmd_collect(args: argparse.Namespace) -> int:
    """Poll the channel once, and leave a record that the poll happened.

    **The store is opened before the fetch, and the ordering is the point
    (D-036).** Until 0.41.0.0 it was opened after, so a refusal returned 3
    having written nothing: an hour the collector was blind and an hour the
    channel was quiet were the same empty set of rows, recoverable afterwards
    at no cost because the information was never written. That is the failure
    `_cmd_rso` was already written to avoid, in the command that polls the
    only source this project has.

    A store that cannot be opened is exit 7 whether or not the poll would have
    succeeded, because a poll nobody can record is not a poll this project can
    claim to have made.
    """
    transport: Transport = StubTransport(Path(args.stub).read_text(encoding="utf-8")) \
        if args.stub else UrllibTransport()
    store = None
    if args.store:
        try:
            store = EventStore(Path(args.store))
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
        # Once, at the moment it happens, in the journal a person greps. A
        # schema change that leaves no trace is the silent repair this project
        # refuses everywhere else (F124).
        _announce_migrations(store)
    # F123. The baseline for `skipped`, read from the store before the fetch
    # because a `oneshot` has no previous poll of its own. None on the very
    # first poll against a fresh store, and that case stays `unknown` rather
    # than becoming zero.
    last_seen_id = store.newest_page_id(CHANNEL_FEED) if store is not None else None
    started = datetime.now(UTC)
    try:
        body = transport.fetch(CHANNEL_URL)
    except SourceUnavailable as unreachable:
        # Unreachable is not quiet. The exit code distinguishes them so a cron
        # wrapper cannot read an outage as an empty sky.
        #
        # T55. The elapsed time is measured here as well as inside the
        # transport, because a stub or a future transport that refuses without
        # timing itself would otherwise produce a line with no duration at all,
        # and a diagnostic that is present for one implementation and absent
        # for another teaches a reader to stop trusting it. The transport's own
        # figure is the more precise one and appears inside the message; this
        # one bounds the whole attempt.
        waited = (datetime.now(UTC) - started).total_seconds()
        print(f"[UNREACHABLE] {unreachable} (attempt {waited:.2f}s)")
        if store is not None:
            try:
                store.record_refusal(
                    CHANNEL_FEED, CHANNEL_URL, started, str(unreachable), waited
                )
            except Exception as failure:  # noqa: BLE001
                # Printed and not swallowed, and the exit code stays 3. Two
                # things went wrong and the caller can only be told one; the
                # more urgent is that the sky was not observed. A 7 here would
                # report a broken store to a wrapper whose next decision is
                # about the channel.
                print(f"[ATTEMPT-UNLOGGED] {failure}")
        return 3
    fetch_s = (datetime.now(UTC) - started).total_seconds()
    if args.save_raw:
        # Live snapshots complement the backfilled corpus: `mavo backfill`
        # reaches history (0.5.0.0, F44 retired the belief that the corpus
        # could only be built forward), while --save-raw captures the page as
        # it looked at poll time, which history cannot reproduce. A snapshot
        # that silently fails to land is a quiet loss of evidence, hence the
        # loud refusal and its own exit code.
        stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%S%fZ")
        snapshot = Path(args.save_raw) / f"channel-{stamp}.html"
        try:
            snapshot.parent.mkdir(parents=True, exist_ok=True)
            snapshot.write_text(body, encoding="utf-8")
        except OSError as failure:
            print(f"[SNAPSHOT-FAILED] {failure}")
            return 4
        print(f"snapshot={snapshot}")
    source, events, _ = poll_once(StubTransport(body), last_seen_id=last_seen_id)
    report = source.report
    print(f"messages={report.messages} parsed={report.parsed} "
          f"unparsed={report.unparsed_count} {report.window_line()} "
          f"latency={fetch_s:.3f}s")
    if store is not None:
        # F96. Until 0.24.0.0 this command polled the channel, printed what it
        # understood, and dropped the events. There was no path in the product
        # from the live channel into the store: `fixture` writes a synthetic
        # history, `backfill` writes raw pages, `report` reads. The gap was
        # invisible for as long as every store was filled by hand on a laptop,
        # and it surfaced within an hour of the first real deployment.
        #
        # Both streams or neither. The alert stream and the declaration stream
        # are separate events with separate lifetimes (T16), and a caller that
        # stored one and forgot the other would produce a store whose kind
        # coverage silently read zero.
        #
        # The attempt row is written in the same block and before the events,
        # so a poll that read a page and then failed to store it still leaves
        # the record that it read a page. `items` is the message count on the
        # page and `unreadable` the count the parser refused, which are the
        # two figures `record_read` already means for RSO.
        try:
            store.record_read(
                CHANNEL_FEED,
                CHANNEL_URL,
                started,
                report.messages,
                report.unparsed_count,
                fetch_s,
                report.first_id,
                report.last_id,
            )
            # Deliberately no re-dating here: this is a log source. See
            # `_redate_against_stored_clears` for why the two source models take
            # opposite answers to the same-looking question.
            appended = store.append(events)
            kinds = store.append_kinds(source.kind_events)
        except Exception as failure:  # noqa: BLE001
            # A store that cannot be written is not a quiet poll. Its own exit
            # code, for the same reason --save-raw has one: a wrapper reading
            # only stdout must not mistake a lost write for an empty sky.
            print(f"[STORE-FAILED] {failure}")
            return 7
        print(f"stored={appended} new events, {kinds} new declarations "
              f"(seen={len(events)}/{len(source.kind_events)}; the difference is "
              "idempotence, not loss)")
    if not report.gap_is_known:
        # Two ways to get here now, and they are different facts. Without a
        # store there is nowhere to have kept a baseline; with one, an unknown
        # means either the first poll this store has seen or a page carrying no
        # post ids at all, which is what a restructured or hostile page looks
        # like. The old text asserted the first cause for every case and read
        # as a permanent property of the command rather than as a state (F123).
        if store is None:
            print("NOTE: skipped is unknown, not zero. Without --store there is "
                  "no baseline to measure a skipped window against.")
        elif last_seen_id is None:
            print("NOTE: skipped is unknown, not zero. This store has no earlier "
                  "page bound to measure against; the next poll will have one.")
        else:
            print(f"NOTE: skipped is unknown, not zero. The baseline is post "
                  f"{last_seen_id} and this page carried no post ids at all, "
                  "which is what a restructured page looks like.")
    for sample in report.unparsed[:5]:
        print(f"  unparsed: {sample}")
    if report.unparsed_count:
        print("NOTE: unparsed messages are counted, never dropped. A rising count "
              "means the pattern table is drifting from the channel.")
    return 0



def _cmd_attempts(args: argparse.Namespace) -> int:
    """Delegate to the instrument. The parsing above is the one owned here.

    `mavo.attempts.main` carries its own parser so the tools/ shim and older
    command lines keep working; this wrapper rebuilds the argv it expects
    rather than reaching into its internals, so the two stay honest about
    which one owns the option surface a caller sees.
    """
    argv = ["--store", args.store, "--feed", args.feed,
            "--cadence-s", str(args.cadence_s)]
    if args.since:
        argv += ["--since", args.since]
    if args.until:
        argv += ["--until", args.until]
    return attempts_main(argv)


def _cmd_latency(args: argparse.Namespace) -> int:
    """Delegate to the instrument, the same way `attempts` does (T84).

    Rebuilding the argv rather than reaching into the module keeps one owner
    for the option surface. The flags are passed through unchanged, including
    `--allow-short`, because a dry run over an afternoon is a legitimate thing
    to want and the instrument is the thing that marks it as not a measurement.
    """
    argv = ["--store", args.store, "--interval-s", str(args.interval_s)]
    if args.source is not None:
        argv += ["--source", args.source]
    if args.allow_short:
        argv.append("--allow-short")
    if args.json:
        argv.append("--json")
    return latency_main(argv)



#: Snapshot states after which `collect-api` closes, against its own read,
#: the API alarms the store still holds open (D-066). `disabled` is not one:
#: without a snapshot path there is no continuity to have lost.
GAP_STATES = frozenset({"missing", "corrupt", "stale"})

#: Sources whose ACTIVE rows an API read may close after a gap: the collector's
#: own, and `reconcile`'s unmasking rows, which the API licensed (D-041).
_API_OPENED = frozenset({"ukrainealarm", "reconcile"})


def _clears_after_gap(
    store: EventStore, source: UkrainealarmSource, events: Sequence[ThreatEvent]
) -> tuple[ThreatEvent, ...]:
    """CLEAR rows for API alarms the store holds open and this read does not list.

    D-066. Dated by the read (`source.polled_at`), never by anything inside
    the gap: the alarm was last seen standing before it and is seen absent
    now, and the record cannot say when between the two it ended. A row
    ingested after this read began is not touched, so an alarm another writer
    opened meanwhile cannot be closed by a list that predates it.
    """
    moment = source.polled_at
    if moment is None:
        return ()
    listed = source.current_keys
    cleared_now = {(event.area_id, event.kind) for event in events
                   if event.state is AlertState.CLEAR}
    out = []
    newest_rows = store.newest_by_area_kind()
    for key in sorted(newest_rows, key=_key_order):
        newest = newest_rows[key]
        if (newest.source_id not in _API_OPENED or newest.state is not AlertState.ACTIVE
                or key in listed or key in cleared_now or newest.ts_ingest > moment):
            continue
        out.append(ThreatEvent(
            area_id=newest.area_id,
            state=AlertState.CLEAR,
            ts_source=moment,
            ts_ingest=moment,
            source_id=source.source_id,
            kind=newest.kind,
            provenance=Provenance.INFERENCE,
            raw_fields={"api_region": newest.area_id,
                        "reason": "absent after observation gap",
                        "snapshot": source.snapshot_state,
                        "opened_at": newest.ts_source.isoformat()},
            oblast=newest.oblast,
        ))
    return tuple(out)


def _cmd_collect_api(args: argparse.Namespace) -> int:
    """Poll the API once and record both the attempt and what it observed.

    A second command rather than a flag on `collect`, and the separation is
    deliberate. `collect` is written against a page: it reads `newest_page_id`,
    carries `first_id` and `last_id`, and counts messages the parser refused.
    None of those exist for a snapshot API, and threading a second shape
    through that function would put the feed this project currently runs on at
    risk to add one it does not yet run on.

    The feed name is its own, so `mavo attempts --feed ukrainealarm` reads this
    path's cadence without mixing it into the channel's, and so a store holding
    both can say which pipe each observation came down.

    Exit codes match `collect` because a wrapper should not have to learn two
    vocabularies: 3 unreachable, 7 the store failed, 0 otherwise.
    """
    store = None
    if args.store:
        try:
            store = EventStore(Path(args.store))
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
        _announce_migrations(store)
    try:
        key = read_key(path=Path(args.key_file) if args.key_file else None)
    except (SourceUnavailable, OSError) as missing:
        # A missing key is a configuration fault, not an outage, and it is not
        # written to the attempts table: nothing was attempted.
        print(f"[NO-KEY] {missing}")
        return 2
    if args.store and not args.snapshot:
        # The invocation shaped like production, missing the one flag that
        # lets production ever clear. Loud on every run, because the failure
        # it names is invisible on the map: alerts raise normally and simply
        # never end.
        print("[NO-SNAPSHOT] every run is a first poll and no alert this "
              "source raises will ever clear; a timer-driven deployment "
              "needs --snapshot")
    source = UkrainealarmSource(
        key, snapshot=Path(args.snapshot) if args.snapshot else None
    )
    started = datetime.now(UTC)
    try:
        events = source.poll()
    except SourceUnavailable as unreachable:
        waited = (datetime.now(UTC) - started).total_seconds()
        print(f"[UNREACHABLE] {unreachable} (attempt {waited:.2f}s)")
        if store is not None:
            try:
                store.record_refusal(
                    API_FEED, API_URL, started, str(unreachable), waited
                )
            except Exception as failure:  # noqa: BLE001
                print(f"[ATTEMPT-UNLOGGED] {failure}")
        return 3
    fetch_s = (datetime.now(UTC) - started).total_seconds()
    active = sum(1 for event in events if event.state is AlertState.ACTIVE)
    cleared = len(events) - active
    aged = (f"({source.snapshot_age_s:.0f}s)"
            if source.snapshot_age_s is not None else "")
    print(f"active={active} cleared={cleared} "
          f"unresolved={len(source.unresolved)} "
          f"declined={len(source.declined)} "
          f"unparsed={len(source.unparsed)} "
          f"informational={len(source.informational)} "
          f"unmapped_types={len(source.unmapped_types)} "
          f"unknown_keys={len(source.unknown_keys)} "
          f"latency={fetch_s:.3f}s "
          f"snapshot={source.snapshot_state}{aged}")
    if source.snapshot_state in ("stale", "corrupt"):
        # The diff against the snapshot is withheld, and said so. What the
        # store still holds open is closed below against this read (D-066),
        # dated by it, never by the gap.
        print(f"  snapshot {source.snapshot_state}: the diff is withheld; "
              "alarms the store holds open and this read does not list are "
              "closed as of this read")
    for name in source.unresolved:
        # Named, not counted only. A region the map cannot resolve is a finding
        # about the map, and a number alone cannot be acted on.
        print(f"  unresolved: {name}")
    for name in source.declined:
        # Also named, and separately (F131): the register holds this name and
        # declines it. The repair is a disambiguation or a level, not a row,
        # and folding the two populations into one word hid a live one.
        print(f"  declined by register: {name}")
    if source.unparsed:
        # F135, and the note is the point: a rising count means the API's
        # type vocabulary is drifting away from this adapter's, which is the
        # channel path's own drift warning said for the primary source.
        print(f"  unparsed type on {len(source.unparsed)} region(s); "
              "a rising count means the type vocabulary is drifting")
        for name in source.unparsed:
            print(f"  unparsed: {name}")
    if source.unmapped_types:
        # T83. A well-formed type string this adapter has no row for is folded
        # into UNKNOWN and said so, by name: D-029's reopen condition is a
        # value outside the recorded vocabulary, and a fold with no counter is
        # a reopen condition nothing can observe.
        print(f"  unmapped type string(s): {len(source.unmapped_types)}, folded "
              "to UNKNOWN; a rising count means the API's type vocabulary "
              "has grown past this adapter's")
        for type_string, regions in source.unmapped_types.items():
            print(f"  unmapped: {type_string} on {len(regions)} region(s)")
    if source.overlapping:
        # Two alerts of one kind on one area fold into one store row. Named
        # here because the fold picks the earliest start, and an operator who
        # sees an episode dated from months back should be able to find out
        # from the journal that the API sent two, not one.
        print(f"  overlapping alerts on {len(source.overlapping)} key(s), folded "
              "to the earliest start")
        for (area_id, kind_name), count in source.overlapping.items():
            print(f"  overlapping: {area_id} {kind_name} x{count}")
    if source.unknown_keys:
        # A key with no reading is not an error and is not nothing: it is the
        # source changing shape, printed on the day it lands rather than found
        # weeks later in a payload capture (F148 landed on 2026-09-06 and was
        # found on 2026-09-08).
        print(f"  unknown key(s) on alert records: {len(source.unknown_keys)}, "
              "read by nothing; the source's vocabulary has changed")
        for name, count in source.unknown_keys.items():
            print(f"  unknown key: {name} x{count}")
    if store is not None:
        try:
            # D-063 (0.60.0.0). The level stream first, stamped with this
            # read, then the alert rows, then the read itself, and the order is
            # the rule: a level is decided by what the newest *recorded* read
            # listed, so the read must not be on record before what it listed
            # is. Recorded first, a report cycle landing between the two would
            # find a read that listed nothing and publish every alarm without
            # its level for one cycle; a failed append now leaves the read
            # unrecorded too, so the previous read and its listing still stand.
            # A declaration recorded for every open alert the poll saw with a
            # level, and the store keeps only the ones it has not seen; zero
            # new rows on a quiet cycle is the ordinary reading (D-050).
            levels_new = store.append_levels(source.levels, read_at=started)
            # D-066 (F204's sibling, the review's P-1). A gap withholds the
            # snapshot diff, and the diff is the only thing that ever ends an
            # API alarm, so an alarm that ended inside the gap used to stay
            # ACTIVE in the store for good. The fresh list just read is an
            # observation, so it licenses a clear dated by itself.
            gap_clears = (
                _clears_after_gap(store, source, events)
                if source.snapshot_state in GAP_STATES else ()
            )
            if gap_clears:
                print(f"  closed {len(gap_clears)} alarm(s) the API no longer lists, "
                      f"dated by this read after a {source.snapshot_state} snapshot")
                events = (*events, *gap_clears)
            # Before the append, and the order is the point: a row re-dated
            # after storage would already have lost to the clear it supersedes.
            redated = _redate_against_stored_clears(store, events, started)
            reasserted = sum(
                1 for event in redated if "superseded_clear" in event.raw_fields
            )
            if reasserted:
                # Loud, because a re-assertion means this pipeline cleared an
                # alarm that had not ended. The row repairs the map; the count
                # is the only place the fault itself is visible.
                print(f"  re-asserted {reasserted} alarm(s) dated by observation: "
                      "the API repeated an alert this pipeline had already cleared")
            appended = store.append(redated)
            store.record_read(
                API_FEED, API_URL, started, active + cleared,
                len(source.unresolved) + len(source.declined), fetch_s,
                # Persisted beside the attempt, not only printed (T83): drift
                # between sessions is read off the table, and a journal nobody
                # replays is not where a vocabulary change should first appear.
                detail=_vocabulary_detail(source),
            )
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
        print(f"stored={appended} new events (seen={len(events)}; "
              "the difference is idempotence, not loss)")
        print(f"levels={levels_new} new declaration(s) (observed={len(source.levels)}; "
              "a declaration that stands is one row however many polls see it)")
    # After the append, deliberately: a failed store keeps the old snapshot
    # standing, so the next run derives the same clears again rather than
    # losing them. The duplicate that retry can produce only nudges an
    # episode's recorded end by one cycle; a lost clear freezes it open.
    try:
        source.save_snapshot()
    except OSError as failure:
        # Loud but not fatal: the events are stored, and the degradation this
        # leaves behind - the next run withholding clears - points the safe
        # way. Invisible it must not be, because persistent write failure
        # here recreates the never-clearing map this flag exists to end.
        print(f"[SNAPSHOT-UNWRITTEN] {failure}")
    return 0


def _key_order(key: tuple[str, ThreatKind]) -> tuple[str, str]:
    """Total order over `(area_id, kind)`.

    `ThreatKind` is an Enum and Enums are unordered, so a plain tuple sort works
    until two keys share an area and then raises. Ordering on the *value* keeps
    the output stable and comparable between runs, which is what an operator
    diffing two dry-runs needs.
    """
    area_id, kind = key
    return (area_id, kind.value)


def _cmd_reconcile(args: argparse.Namespace) -> int:
    """Close channel-era episodes the API's fresh snapshot licenses closing.

    D-041's three conditions, executed: the area is in the table (candidates
    are read with their table names and anything outside would print as such);
    the API resolved and did not mention it - membership in the current
    snapshot is the test, and the snapshot must be `fresh`, because a stale or
    missing one is a gap in observation and a gap licenses nothing; and the
    parent condition is retired, its premise measured false on 2026-08-30,
    when the payload named eight Donetsk raions individually.

    **What this closes and what it only names.** Closed: rows whose newest
    event for their area is `telegram`/ACTIVE and whose area is absent from
    the fresh snapshot - an ended episode the API never saw alive and so will
    never clear (the true ghosts; twelve on 2026-08-30). Named, not touched:
    areas the snapshot holds whose newest row is *not* an API ACTIVE - the
    mirror population, a live alarm the fold may be rendering as calm, which
    is the worse direction and needs its own decision before any write.

    Dry-run is the default and prints exactly what `--apply` would write.
    Closures carry `source_id="reconcile"`, `provenance=INFERENCE`,
    `ts_source` = the snapshot's own `saved_at` (the observation that licensed
    the closure), and the ghost row's kind and oblast, so the episode ends as
    the thing it was. Idempotent by the store's content hash: a second apply
    stores nothing.
    """
    try:
        store = EventStore(Path(args.store))
        _announce_migrations(store)
    except Exception as failure:  # noqa: BLE001
        print(f"[STORE-FAILED] {failure}")
        return 7
    snapshot_path = Path(args.snapshot)
    state, age_s, previous, oblasts = _load_snapshot(
        snapshot_path, SNAPSHOT_MAX_AGE_S, datetime.now(UTC)
    )
    if state != "fresh" or previous is None:
        aged = f" ({age_s:.0f}s)" if age_s is not None else ""
        print(f"[SNAPSHOT-{state.upper()}]{aged} a gap in observation licenses "
              "no closure; nothing examined, nothing written")
        return 3
    raw = json.loads(snapshot_path.read_text(encoding="utf-8"))
    saved_at = datetime.fromisoformat(str(raw["saved_at"]))
    live_keys = set(previous)
    live_areas = {area_id for (area_id, _kind) in previous}
    newest = store.newest_by_area_kind()
    # D-044 part 3. The ghost test is per kind. A stale `telegram` ACTIVE on an
    # area the API is currently reporting under a *different* kind was outside
    # this command's reach entirely while the test asked about the area: the
    # area was present, so nothing about it was a ghost, and the stale row went
    # on holding the area's identity. Thirteen rows sat there on 2026-08-30.
    # D-066. An API alarm the fresh snapshot omits is a ghost too: before
    # 0.63.0.0 an alarm that ended inside an observation gap was never closed
    # by anything, and this is how the ones already on record are found. Only
    # a row stored before the snapshot was taken: one stored after it may be
    # an alarm the snapshot is simply too old to list.
    ghosts = [
        newest[key] for key in sorted(newest, key=_key_order)
        if newest[key].state is AlertState.ACTIVE
        and key not in live_keys
        and (newest[key].source_id == "telegram"
             or (newest[key].source_id in _API_OPENED
                 and newest[key].ts_ingest <= saved_at))
    ]
    # The mirror population, per kind: a `(area, kind)` the fresh snapshot is
    # reporting right now whose newest stored row is a clear, or which has no
    # row at all. These are the alarms the map was rendering as calm.
    unmasked_keys = [
        key for key in sorted(live_keys, key=_key_order)
        if key not in newest or is_clear(newest[key].state)
    ]
    now = datetime.now(UTC)
    closures = [
        ThreatEvent(
            area_id=ghost.area_id,
            state=AlertState.CLEAR,
            ts_source=saved_at,
            ts_ingest=now,
            source_id="reconcile",
            kind=ghost.kind,
            provenance=Provenance.INFERENCE,
            raw_fields={"reason": "absent from fresh snapshot", "opened_by": ghost.source_id,
                        "opened_at": ghost.ts_source.isoformat()},
            oblast=ghost.oblast,
        )
        for ghost in ghosts
    ]
    unmasks = [
        ThreatEvent(
            area_id=area_id,
            state=AlertState.ACTIVE,
            # The observation that licenses the row, not the alarm's own start.
            # The API's `began` is kept beside it because it is true and is a
            # different claim: this row says when we saw the alarm standing.
            ts_source=saved_at,
            ts_ingest=now,
            source_id="reconcile",
            kind=kind,
            provenance=Provenance.INFERENCE,
            raw_fields={
                "reason": "present in fresh snapshot, no live row for this kind",
                "began": previous[(area_id, kind)].isoformat(),
                "superseded": (
                    newest[(area_id, kind)].ts_source.isoformat()
                    if (area_id, kind) in newest else "none"
                ),
            },
            oblast=oblasts.get((area_id, kind), ""),
        )
        for (area_id, kind) in unmasked_keys
    ]
    mode = "apply" if args.apply else "dry-run"
    print(f"reconcile {mode}: ghosts={len(closures)} masked={len(unmasks)} "
          f"snapshot_areas={len(live_areas)} snapshot_keys={len(live_keys)} "
          f"saved_at={saved_at.isoformat()}")
    for closure in closures:
        print(f"  close {closure.area_id} kind={closure.kind.value} "
              f"oblast={closure.oblast or 'unknown'} "
              f"opened_at={closure.raw_fields['opened_at']}")
    for event in unmasks:
        verb = "unmask" if args.unmask else "MASKED"
        print(f"  {verb} {event.area_id} kind={event.kind.value} "
              f"began={event.raw_fields['began']} "
              f"superseded={event.raw_fields['superseded']}")
    # The gate, and it is a gate rather than a warning. Closing a per-kind ghost
    # on an area the snapshot is reporting removes that area's last live kind
    # unless the snapshot's own kind is written in the same breath. Refusing is
    # the only safe answer: the alternative is a command that takes an area dark
    # while reporting success.
    contested = sorted({ghost.area_id for ghost in ghosts} & live_areas)
    if args.apply and contested and not args.unmask:
        print(f"[REFUSED] {len(contested)} ghost(s) sit on areas the fresh snapshot "
              "is reporting; closing them without --unmask would take a live area "
              "dark. Re-run with --unmask, or with --store only to inspect.")
        for area_id in contested:
            print(f"  contested {area_id}")
        return 4
    writes = closures + (unmasks if args.unmask else [])
    if not args.apply:
        pending = "closures and unmasks" if args.unmask else "closures"
        print(f"nothing written (pass --apply to write the {pending} above)")
        return 0
    try:
        appended = store.append(writes)
    except Exception as failure:  # noqa: BLE001
        print(f"[STORE-FAILED] {failure}")
        return 7
    print(f"stored={appended} rows (seen={len(writes)}: {len(closures)} closures, "
          f"{len(unmasks) if args.unmask else 0} unmasks; the difference "
          "is idempotence, not loss)")
    return 0

def _cmd_rso(args: argparse.Namespace) -> int:
    """Poll the Polish civil-warning feed and record what happened.

    **Every category, or the reading is partial and says nothing about it.**
    The endpoint offers a scope called `wszystkie`, and measured 2026-08-22 it
    returned 156 communiques where the five categories hold 461 between them
    with no overlap. The 305 it drops are `stany-wod`, and nothing in the
    payload or the publisher's documentation mentions the omission. A default
    that reads `wszystkie` would be a partial answer shaped exactly like a
    complete one, so this command walks the list instead.

    **The attempt is logged before the exit code is chosen**, and that ordering
    is the point. A refusal that leaves no row behind is an hour this collector
    cannot distinguish from an hour Poland was quiet, and the distinction is
    unrecoverable afterwards at any cost, because the information was never
    written (FEED-SPEC nine).

    **A walk of every known category is not a reading of the feed (F203,
    D-065).** The publisher added `atak-z-powietrza` on 2026-10-21 and moved
    RCB's air-attack communiques into it, and for two days this command read
    five addresses without a failure and recorded none of them. So the walk
    starts by reading the partial scope as a canary, and when the scope lists
    a communique no category returned, or the comparison cannot be made
    because the scope or a category was refused, no address of the run gets a
    read row: each gets a refusal naming why. A read row is what tells
    `mavo/poland.py` a list is current, and this run cannot vouch that its
    lists are the whole feed. The lists and rows are still written, so what
    was there is kept; nothing is shown from it, because the composer takes
    each address's list at that address's own newest read. `--url` and `--category`
    read one address on request and make no claim about the feed, so they
    skip the canary, and so does a walk of a later page, which the unpaged
    canary cannot be set beside.

    Exit codes match `collect`: unreachable is 3 and a failed store is 7, so a
    wrapper reading only stdout cannot mistake either for an empty country.
    A walk the canary could not vouch for exits 3 as well: it is a partial
    reading, whatever each read said.
    """
    transport: Transport = StubTransport(Path(args.stub).read_text(encoding="utf-8")) \
        if args.stub else UrllibTransport()
    store = None
    if args.store:
        try:
            store = EventStore(Path(args.store))
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
        # 0.55.0.0. On the host this is the first command to open the store
        # after the upgrade whenever its timer fires before the others, and
        # three tables created without a line would be the silent repair
        # `_announce_migrations` exists to refuse.
        _announce_migrations(store)

    if args.url:
        targets = [args.url]
    elif args.category:
        targets = [rso_page_url(args.category, args.page)]
    else:
        targets = [rso_page_url(name, args.page) for name in RSO_CATEGORIES]
    # A later page is compared with nothing: the canary is the unpaged scope,
    # and a page of the walk set beside it reads as a short walk (review D3).
    canary = not args.url and not args.category and args.page == 0

    seen = appended = unreadable = 0
    refused = 0
    #: D-065. Reads of a walk wait for the canary's verdict before any is
    #: written; a run that cannot vouch for its lists records none of them.
    held_reads: list[tuple[str, datetime, int, int, float]] = []
    walked: set[str] = set()
    walked_in_scope: set[str] = set()
    scope: RsoPage | None = None
    if canary:
        started = datetime.now(UTC)
        try:
            scope, elapsed = rso_poll_once(transport, RSO_ALL_SCOPE_URL)
        except SourceUnavailable as unreachable_now:
            waited = (datetime.now(UTC) - started).total_seconds()
            if store is not None:
                store.record_refusal(RSO_FEED, RSO_ALL_SCOPE_URL, started,
                                     str(unreachable_now), waited)
            print(f"[UNREACHABLE] {unreachable_now} (attempt {waited:.2f}s)")
            refused += 1
        else:
            if store is not None:
                try:
                    # Kept as evidence of what the publisher listed; never a
                    # list, so nothing the canary read can paint (D-065).
                    appended += store.append_communiques(RSO_FEED, scope.communiques)
                except Exception as failure:  # noqa: BLE001
                    print(f"[STORE-FAILED] {failure}")
                    return 7
            held_reads.append((RSO_ALL_SCOPE_URL, started, len(scope.communiques),
                               scope.unreadable, elapsed))
            print(f"read={len(scope.communiques)} unreadable={scope.unreadable} "
                  f"items_on_page={scope.items_on_page} items_per_page={scope.items_per_page} "
                  f"canary latency={elapsed:.3f}s {RSO_ALL_SCOPE_URL}")
    for url in targets:
        started = datetime.now(UTC)
        try:
            page, elapsed = rso_poll_once(transport, url)
        except SourceUnavailable as unreachable_now:
            # F183. Timed before the row is written and written with it, as
            # `_cmd_airspace` has done since it was added. Until 0.55.3.0 the
            # wait was measured after the refusal was logged and neither it nor
            # a read's latency reached the row: 775 of 775 RSO rows on the
            # host read NULL in the column the 457 airspace rows filled.
            waited = (datetime.now(UTC) - started).total_seconds()
            if store is not None:
                store.record_refusal(RSO_FEED, url, started, str(unreachable_now), waited)
            print(f"[UNREACHABLE] {unreachable_now} (attempt {waited:.2f}s)")
            refused += 1
            # No break. One category refusing is not the feed refusing, and
            # abandoning the rest would turn one failure into four silences.
            continue
        changed = "unrecorded"
        if store is not None:
            try:
                appended += store.append_communiques(RSO_FEED, page.communiques)
                # D-054. After the rows, never before: a list naming digests
                # the store has not written yet is a list a composer reading
                # between the two writes would refuse as inconsistent.
                changed = "changed" if store.record_snapshot(
                    RSO_FEED, url, started, [item.digest() for item in page.communiques]
                ) else "unchanged"
                # Last. `mavo/poland.py` takes the list's age from this row, so
                # written first it vouched for the previous list whenever a
                # write above failed, and every failing run refreshed it
                # (F176). A run whose writes failed leaves no
                # read row, and the pipe's liveness says so. A walk's rows
                # wait for the canary below (D-065).
                if canary:
                    held_reads.append((url, started, len(page.communiques),
                                       page.unreadable, elapsed))
                else:
                    store.record_read(RSO_FEED, url, started, len(page.communiques),
                                      page.unreadable, elapsed_s=elapsed)
            except Exception as failure:  # noqa: BLE001
                print(f"[STORE-FAILED] {failure}")
                return 7
        walked.update(item.id for item in page.communiques)
        if not any(url == rso_page_url(category, 0) for category in RSO_SCOPE_OMITS):
            walked_in_scope.update(item.id for item in page.communiques)
        seen += len(page.communiques)
        unreadable += page.unreadable
        print(f"read={len(page.communiques)} unreadable={page.unreadable} "
              f"items_on_page={page.items_on_page} items_per_page={page.items_per_page} "
              f"snapshot={changed} latency={elapsed:.3f}s {url}")

    vouched = True
    if canary:
        reason = _rso_unvouched(scope, walked, refused, walked_in_scope)
        vouched = reason is None
        if store is not None:
            try:
                for url, started, count, unread_rows, elapsed in held_reads:
                    if reason is None:
                        store.record_read(RSO_FEED, url, started, count, unread_rows,
                                          elapsed_s=elapsed)
                    else:
                        # The fetch's own duration: it was measured, and a
                        # refusal row's zero would read as a measured instant.
                        store.record_refusal(RSO_FEED, url, started, reason, elapsed)
            except Exception as failure:  # noqa: BLE001
                print(f"[STORE-FAILED] {failure}")
                return 7
        if reason is not None:
            print(reason)
    total = len(targets) + (1 if canary else 0)
    print(f"seen={seen} unreadable={unreadable} refused={refused}/{total} "
          f"stored={appended} (seen minus stored is idempotence, not loss)")
    if unreadable:
        print("NOTE: rows without an identifier are counted, never dropped. A page that "
              "lost half its rows must not read as a short page.")
    if refused or not vouched:
        # Any refusal makes the reading partial, and a partial reading that
        # exits 0 is the shape this project refuses everywhere else.
        return 3
    return 0


def _cmd_rcb_audit(args: argparse.Namespace) -> int:
    """Reconciliation against gov.pl (D-068), every three days. Two pages cover the week."""
    from zoneinfo import ZoneInfo

    from mavo import rcb_audit
    from mavo.poland import ZONE
    today = (date.fromisoformat(args.today) if args.today
             else datetime.now(ZoneInfo(ZONE)).date())
    if args.stub:
        pages = [Path(path).read_text(encoding="utf-8") for path in args.stub]
    else:
        transport = UrllibTransport(timeout_s=20.0)
        pages = []
        for page in (1, 2):
            try:
                pages.append(transport.fetch(rcb_audit.LIST_URL.format(page=page)))
            except SourceUnavailable as failure:
                print(f"[UNREACHABLE] {failure}")
                return 3
    store = EventStore(Path(args.store))
    _announce_migrations(store)
    verdict = rcb_audit.audit(pages, store, today)
    text = json.dumps(verdict, ensure_ascii=False, indent=1)
    if args.out:
        tmp = Path(args.out + ".partial")
        tmp.write_text(text + "\n", encoding="utf-8")
        tmp.replace(args.out)
    print(f"rcb-audit verdict={verdict['verdict']} missing={verdict['missing']} "
          f"extra={verdict['extra']}")
    return 0 if verdict["verdict"] == "ok" else 3


def _rso_unvouched(scope: RsoPage | None, walked: set[str], refused: int,
                   walked_in_scope: set[str] | None = None) -> str | None:
    """Why a walk cannot vouch that its lists are the whole feed, or None when it can.

    Three ways (D-065): the canary was not read; an address was refused, so a
    communique missing from the walk may sit in the refused category rather
    than an unknown one and the two cannot be told apart; or the canary lists
    communiques no category returned. The first two say the comparison was
    not made, and only the third names a category nobody here knows of, so
    the three are worded apart.
    """
    if scope is None:
        return "[UNVOUCHED] the all-categories scope was not read, so the walk cannot be compared"
    if refused:
        return (f"[UNVOUCHED] {refused} address(es) refused, so a communique the walk lacks "
                "cannot be placed")
    blind = rso_unseen_by_scope(scope, walked_in_scope or ())
    if blind:
        # F204 (N-F7). Checked first: a canary that cannot see what the walk
        # holds has nothing to vouch with, whatever it lists.
        return (f"[UNVOUCHED] the all-categories scope does not list {len(blind)} "
                "communique(s) the walk read in categories it covers, so it cannot "
                "vouch for the walk")
    missing = rso_unwalked(scope, walked)
    if not missing:
        return None
    named = ", ".join(item or "(no id)" for item in missing[:10])
    more = f" and {len(missing) - 10} more" if len(missing) > 10 else ""
    return (f"[UNKNOWN-CATEGORY] {len(missing)} communique(s) listed by the publisher "
            f"in no category this walk reads: {named}{more}")


def _cmd_airspace(args: argparse.Namespace) -> int:
    """Read PAŻP's updated airspace use plan once and record what it said.

    The twin of `_cmd_rso` for a feed with one address (D-053). The attempt is
    logged before the exit code is chosen, for the reason given there: a
    refusal that leaves no row is an interval this collector cannot tell apart
    from an interval nothing changed in the sky, and the scrubber this record
    exists for would draw it as one.

    **Rows, then the list, then the read.** The structures and their shapes
    are written before the snapshot naming them, so a composer reading between
    the two writes sees the previous list whole rather than a new one pointing
    at rows that are not there yet; and the read row, which is `read_at`, is
    written last, so it never vouches for a list that failed to land.

    Exit codes match `collect` and `rso`: 3 for a refusal, 7 for a store that
    failed, 0 for a plan that was read, including an empty one.
    """
    transport: Transport = StubTransport(Path(args.stub).read_text(encoding="utf-8")) \
        if args.stub else UrllibTransport(timeout_s=PANSA_TIMEOUT_S)
    store = None
    if args.store:
        try:
            store = EventStore(Path(args.store))
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
        _announce_migrations(store)
    url = args.url or PANSA_URL
    started = datetime.now(UTC)
    try:
        page, elapsed = pansa_poll_once(transport, url)
    except SourceUnavailable as unreachable_now:
        waited = (datetime.now(UTC) - started).total_seconds()
        if store is not None:
            store.record_refusal(PANSA_FEED, url, started, str(unreachable_now), waited)
        print(f"[UNREACHABLE] {unreachable_now} (attempt {waited:.2f}s)")
        return 3
    note = (f"reservations_refused={page.reservations_refused}"
            if page.reservations_refused else None)
    stored = 0
    changed = "unrecorded"
    if store is not None:
        try:
            stored = store.append_airspace_zones(PANSA_FEED, page.zones)
            changed = "changed" if store.record_snapshot(
                PANSA_FEED, url, started, [zone.digest() for zone in page.zones]
            ) else "unchanged"
            # Last, for the reason `_cmd_rso` gives.
            store.record_read(PANSA_FEED, url, started, len(page.zones), page.unreadable,
                              elapsed_s=elapsed, detail=note)
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
    statuses = " ".join(f"{name}={count}" for name, count in page.statuses.items()) or "none"
    print(f"zones={len(page.zones)} unreadable={page.unreadable} "
          f"reservations_refused={page.reservations_refused} statuses: {statuses} "
          f"stored={stored} snapshot={changed} latency={elapsed:.3f}s {url}")
    if page.unreadable or page.reservations_refused:
        print("NOTE: features and reservations this reader refused are counted on the "
              "attempt row, never dropped silently.")
    return 0


#: The catch-up bound (D-056). A page carries twenty posts and the channel
#: receives about 147 a day, so five pages reach back roughly sixteen hours,
#: which covers any outage a 300 s timer can have without a human noticing.
#: Bounded rather than open because an unbounded walk backwards through a
#: channel is a bulk read, and bulk reads do not run from the production
#: address (the Cloudflare block of August).
KPSZSU_MAX_PAGES = 5


def _cmd_kpszsu(args: argparse.Namespace) -> int:
    """Read the Air Force's summaries once, or a file of them, and record what they say.

    The twin of `_cmd_airspace`, with one addition: the channel can outrun the
    timer. Twenty posts stand on a page, and a busy night pushes the morning
    summary off it between two reads, so when the newest post this store has
    ever seen is older than the oldest post on the page just read, the command
    walks back with `?before=` until the two meet or `KPSZSU_MAX_PAGES` is
    spent. What it did not bridge is written on the attempt row as
    `skipped_before=<id>`: unknown is recorded as unknown, never as nothing.

    `--from-file` is the backfill, and it reaches no network at all: a JSONL of
    `id`, `posted_at` and `text` (the corpus the operator harvested) is read
    into the same rows by the same rules, so the ninety-one nights already in
    hand do not wait for the channel to serve them again.

    Exit codes match `rso` and `airspace`: 3 for a refusal, 7 for a store that
    failed, 2 for a file this command cannot read, 0 for a page that was read.
    """
    store = None
    if args.store:
        try:
            store = EventStore(Path(args.store))
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
        _announce_migrations(store)
    if args.reread:
        if store is None:
            print("--reread needs --store: it reads the raw text the store keeps",
                  file=sys.stderr)
            return 2
        return _kpszsu_reread(store)
    if args.from_file:
        return _kpszsu_from_file(Path(args.from_file), store)

    transport: Transport = StubTransport(Path(args.stub).read_text(encoding="utf-8")) \
        if args.stub else UrllibTransport()
    url = args.url or kpszsu.SOURCE_URL
    started = datetime.now(UTC)
    try:
        page, elapsed = kpszsu.poll_once(transport, url)
    except SourceUnavailable as unreachable_now:
        waited = (datetime.now(UTC) - started).total_seconds()
        if store is not None:
            store.record_refusal(kpszsu.FEED, url, started, str(unreachable_now), waited)
        print(f"[UNREACHABLE] {unreachable_now} (attempt {waited:.2f}s)")
        return 3

    pages = [page]
    skipped_before: int | None = None
    if store is not None and args.stub is None and not args.url:
        seen = store.newest_page_id(kpszsu.FEED)
        oldest = page.first_id
        while (seen is not None and oldest is not None and oldest > seen + 1
               and len(pages) < KPSZSU_MAX_PAGES):
            try:
                older, spent = kpszsu.poll_once(transport, kpszsu.page_url(oldest))
            except SourceUnavailable as unreachable_now:
                print(f"[CATCH-UP-REFUSED] {unreachable_now}")
                break
            elapsed += spent
            if older.first_id is None or (
                older.first_id >= oldest and older.last_id is not None
                and older.last_id >= oldest
            ):
                # A page that did not move backwards. Walking on would fetch
                # the same posts until the bound is spent.
                break
            pages.append(older)
            oldest = older.first_id
        if seen is not None and oldest is not None and oldest > seen + 1:
            skipped_before = oldest

    rows = tuple(row for one in pages for row in strike.rows_of(one))
    messages = sum(one.messages for one in pages)
    unreadable = sum(one.unreadable for one in pages)
    ids = [value for one in pages for value in (one.first_id, one.last_id)
           if value is not None]
    stored = 0
    if store is not None:
        note = f"skipped_before={skipped_before}" if skipped_before is not None else None
        try:
            stored = store.append_strike_tallies(rows)
            # Last, for the reason `_cmd_rso` gives: the read row is `read_at`
            # and must never vouch for rows that failed to land.
            store.record_read(kpszsu.FEED, url, started, messages, unreadable,
                              elapsed_s=elapsed, first_id=min(ids) if ids else None,
                              last_id=max(ids) if ids else None, detail=note)
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
    print(f"pages={len(pages)} messages={messages} unreadable={unreadable} "
          f"{_kpszsu_counts(rows)} stored={stored} "
          f"skipped_before={skipped_before if skipped_before is not None else 'none'} "
          f"latency={elapsed:.3f}s {url}")
    return 0


def _kpszsu_counts(rows: tuple[strike.TallyRow, ...]) -> str:
    """The readings by status, for the operator's line."""
    counts: dict[str, int] = {}
    for row in rows:
        counts[row.status] = counts.get(row.status, 0) + 1
    return "summaries: " + (
        " ".join(f"{name}={count}" for name, count in sorted(counts.items())) or "none"
    )


def _kpszsu_from_file(path: Path, store: EventStore | None) -> int:
    """Read a JSONL of recorded posts into the same rows, with no network.

    A line this reader cannot use is counted and named rather than skipped in
    silence: a backfill that quietly drops half its input is a backfill that
    reports a shorter war.
    """
    rows: list[strike.TallyRow] = []
    refused = 0
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as failure:
        print(f"--from-file: {failure}", file=sys.stderr)
        return 2
    for line in lines:
        if not line.strip():
            continue
        try:
            record = json.loads(line)
            posted_at = datetime.fromisoformat(str(record["posted_at"]))
            message = kpszsu.Message(int(record["id"]), posted_at.astimezone(UTC),
                                     str(record["text"]))
        except (ValueError, KeyError, TypeError):
            refused += 1
            continue
        reading = kpszsu.read_message(message)
        if reading is not None:
            rows.append(strike.row_of(reading))
    stored = 0
    if store is not None:
        try:
            stored = store.append_strike_tallies(rows)
        except Exception as failure:  # noqa: BLE001
            print(f"[STORE-FAILED] {failure}")
            return 7
    print(f"file={path} lines={len(lines)} unreadable={refused} "
          f"{_kpszsu_counts(tuple(rows))} stored={stored}")
    return 0


def _kpszsu_reread(store: EventStore) -> int:
    """Read again, by this reader, every stored post an older reader read (D-070).

    The raw text each row keeps is the evidence, so a rule change reaches the
    nights and days already stored without a request to the channel. Each new
    reading lands beside the old one under its own digest (F207), and the
    queries take the newer, so the old reading stays where it can be compared.
    Run once after an install that moved `READER_VERSION`; a second run finds
    nothing to do.
    """
    rows: list[strike.TallyRow] = []
    try:
        posts = store.strike_posts_read_by_other(str(kpszsu.READER_VERSION))
        for post in posts:
            message = kpszsu.Message(
                int(post["post_id"]),
                datetime.fromisoformat(str(post["posted_at"])).astimezone(UTC),
                str(post["raw_text"]))
            reading = kpszsu.read_message(message)
            if reading is not None:
                rows.append(strike.row_of(reading))
        stored = store.append_strike_tallies(rows)
    except Exception as failure:  # noqa: BLE001
        print(f"[STORE-FAILED] {failure}")
        return 7
    print(f"reread posts={len(posts)} reader={kpszsu.READER_VERSION} "
          f"{_kpszsu_counts(tuple(rows))} stored={stored}")
    return 0


def _cmd_report(args: argparse.Namespace) -> int:
    """Render the current picture from a store, and optionally the contract file.

    Exit codes carry the feed state, because a wrapper that only reads stdout
    must not be able to treat blindness as a quiet sky: 0 for a fresh picture,
    5 for degraded, 6 for blind. The report itself is printed in every case -
    a blind report is an output, not an error, and suppressing it would be the
    silence this command exists to prevent.
    """
    store = EventStore(Path(args.store))
    _announce_migrations(store)
    try:
        windows = parse_windows(args.windows)
    except ValueError as failure:
        print(f"--windows: {failure}", file=sys.stderr)
        return 2
    if args.timeline_every < 1:
        print("--timeline-every must be at least 1", file=sys.stderr)
        return 2
    if args.watch:
        if not args.json:
            print("--watch needs --json: the loop exists to publish the contract",
                  file=sys.stderr)
            return 2
        def announce(report: Report) -> None:
            print(f"{report.as_of.isoformat(timespec='seconds')} "
                  f"feed={report.feed_state.value} "
                  f"western_active={len(report.western_active)}", flush=True)

        # T23, F103. `publish` has accepted a `log` since the sink shipped at
        # 0.23.0.0 and no caller ever passed one, so `MAVO_LOG_FILE` was read
        # by nothing in the package while a production unit set it. The whole
        # of the repair is this argument: the loop already emits every line
        # the design calls for, to a sink that was never constructed.
        #
        # Constructed here rather than inside `publish` on purpose. A function
        # that reaches into the environment for its own instrumentation cannot
        # be tested without one, and `from_environment` returns `None` rather
        # than a no-op writer precisely so that the decision to run without a
        # log is made by a caller and is visible.
        log = sink_from_environment()
        if log is not None:
            print(f"run-log={log.path}", flush=True)
        # D-049. The second callable beside `load`. The store object is in
        # hand here and `compose` never learns about one, which keeps the fold
        # testable against a list of events. `PRODUCTION_FEEDS` carries the
        # cadences read from the unit files; nothing infers them from the
        # table they are used to judge.
        def sources(
            stamps: EventStamps, moment: datetime
        ) -> tuple[FeedLiveness, ...] | None:
            # F204 (the review's P-4). Guarded like its siblings below: a
            # `database is locked` in the liveness read ended the loop with a
            # traceback and no PublishReport. `None` goes out as
            # `sources: null`, which the contract already reads as not looked.
            try:
                return measure_liveness(
                    store, PRODUCTION_FEEDS, as_of=moment, events=stamps
                )
            except Exception as failure:  # noqa: BLE001
                print(f"[SOURCES-FAILED] {failure}", file=sys.stderr, flush=True)
                return None

        # D-053. The Polish keys, composed from the same store on the same
        # cycle. Guarded here rather than inside `publish`, because a failure
        # to compose them must not take the Ukrainian picture down with it:
        # every Polish key goes out `null`, which a reader sees as could-not-read, and
        # the heartbeat keeps beating. Absent would hand the page back to
        # whatever the consumer still reads itself, and say nothing about why.
        def poland(moment: datetime) -> PolandBlocks:
            try:
                blocks = measure_poland(store, moment)
                # The writer indents, which walks the payload in Python, and
                # writes UTF-8, so a value it cannot write raised in
                # `write_contract` - outside this guard and outside the
                # `OSError` that `publish` catches - and no `state.json` was
                # written at all (F174). Written here first,
                # and strictly, so the promise above holds whatever a parser
                # lets through.
                for block in (blocks.warnings, blocks.all_clear, blocks.airspace):
                    json.dumps(
                        block.value, ensure_ascii=False, indent=1, allow_nan=False
                    ).encode("utf-8")
                return blocks
            except Exception as failure:  # noqa: BLE001
                print(f"[POLAND-FAILED] {failure}", file=sys.stderr, flush=True)
                return POLAND_FAILED

        # D-056. The strike tally, on the terms of the Polish keys above and for
        # their reason: a failure to compose it goes out `null` and the rest of
        # the contract is written. Its own guard rather than a place inside
        # theirs, so a fault in one feed's composition cannot null another's.
        def strike_block(moment: datetime) -> StrikeBlock:
            try:
                block = measure_strike(store, moment)
                json.dumps(
                    block.value, ensure_ascii=False, indent=1, allow_nan=False
                ).encode("utf-8")
                return block
            except Exception as failure:  # noqa: BLE001
                print(f"[STRIKE-FAILED] {failure}", file=sys.stderr, flush=True)
                return STRIKE_FAILED

        # D-057. The windows, guarded apart from the night above. A fold over
        # ninety nights has more ways to fail than a read of one, and the night
        # is the figure a reader came for: it goes out whatever the windows do.
        def strike_history_block(moment: datetime) -> StrikeBlock:
            try:
                block = measure_strike_history(store, moment)
                json.dumps(
                    block.value, ensure_ascii=False, indent=1, allow_nan=False
                ).encode("utf-8")
                return block
            except Exception as failure:  # noqa: BLE001
                print(f"[STRIKE-HISTORY-FAILED] {failure}",
                      file=sys.stderr, flush=True)
                return STRIKE_FAILED

        # D-070. The day summaries, each block on its own guard for the
        # reason the windows have theirs: a day that cannot be composed must
        # not take the night down, nor the night the day.
        def strike_day_block(moment: datetime) -> StrikeBlock:
            try:
                block = measure_strike_day(store, moment)
                json.dumps(
                    block.value, ensure_ascii=False, indent=1, allow_nan=False
                ).encode("utf-8")
                return block
            except Exception as failure:  # noqa: BLE001
                print(f"[STRIKE-DAY-FAILED] {failure}", file=sys.stderr, flush=True)
                return STRIKE_FAILED

        def strike_day_history_block(moment: datetime) -> StrikeBlock:
            try:
                block = measure_strike_day_history(store, moment)
                json.dumps(
                    block.value, ensure_ascii=False, indent=1, allow_nan=False
                ).encode("utf-8")
                return block
            except Exception as failure:  # noqa: BLE001
                print(f"[STRIKE-DAY-HISTORY-FAILED] {failure}",
                      file=sys.stderr, flush=True)
                return STRIKE_FAILED

        # D-062. Two days of RCB alerts, guarded apart from the live list for
        # D-057's reason: the list is what paints now, and a walk over two days
        # of lists has more ways to fail than one read of one.
        def rcb_recent_block(moment: datetime) -> StrikeBlock:
            try:
                block = measure_rcb_recent(store, moment)
                json.dumps(
                    block.value, ensure_ascii=False, indent=1, allow_nan=False
                ).encode("utf-8")
                return block
            except Exception as failure:  # noqa: BLE001
                print(f"[RCB-RECENT-FAILED] {failure}", file=sys.stderr, flush=True)
                return STRIKE_FAILED

        # D-058. The timeline, guarded like the blocks above and for their
        # reason: a failure to build it leaves the file unwritten and aging,
        # says why on stderr, and costs the contract nothing.
        table = AreaTable.from_csv()

        def timeline_payload(
            events: Sequence[ThreatEvent], moment: datetime, horizon: Horizon | None
        ) -> dict[str, object] | None:
            try:
                payload = build_timeline(store, events, moment, table=table,
                                         feeds=PRODUCTION_FEEDS, horizon=horizon)
                json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")
                return payload
            except Exception as failure:  # noqa: BLE001
                print(f"[TIMELINE-FAILED] {failure}", file=sys.stderr, flush=True)
                return None

        outcome = publish(
            store.replay,
            Path(args.json),
            sources=sources,
            poland=poland,
            strike=strike_block,
            strike_history=strike_history_block,
            rcb_recent=rcb_recent_block,
            strike_day=strike_day_block,
            strike_day_history=strike_day_history_block,
            interval_s=args.interval,
            max_cycles=args.max_cycles,
            valid_for_s=args.valid_for,
            on_cycle=announce,
            feed_path=Path(args.feed) if args.feed else None,
            history_path=Path(args.history) if args.history else None,
            history_days=windows,
            log=log,
            timeline_path=Path(args.timeline) if args.timeline else None,
            timeline=timeline_payload if args.timeline else None,
            timeline_every=args.timeline_every,
            # D-063. Read per cycle, its horizon before the replay and its
            # declarations after; a failure drops the `alert_levels` key for
            # that cycle and nothing else.
            levels=StoreLevels(store),
        )
        print(outcome.line())
        # A loop that ends is not an error: it was told to stop, or the
        # operator stopped it. A write that failed is, and it is the only
        # reason that returns non-zero, because it is the only one that
        # leaves the consumer reading a file nobody is refreshing.
        return 7 if outcome.reason.startswith("write failed") else 0
    # D-063: the horizon before the replay, the declarations after it, and
    # one replay for the picture and the week (`mavo.levels`).
    horizon = _level_horizon(store)
    replayed = list(store.replay())
    index: LevelIndex | None = None
    if horizon is not None:
        try:
            index = live_index(store, horizon)
        except Exception as failure:  # noqa: BLE001
            print(f"[LEVELS-FAILED] {failure}", file=sys.stderr, flush=True)
    report = compose(
        replayed, valid_for_s=args.valid_for, history_days=windows, levels=index,
    )
    print(render_text(report))
    if args.json:
        written = write_contract(report, Path(args.json))
        print(f"contract={written} v={SCHEMA_VERSION}")
    if args.feed:
        # Announced with its own line and its own count, because a feed file
        # that exists and is empty is a different state from one that was
        # never asked for, and an operator reading stdout should not have to
        # infer which happened.
        events = len(report.feed.events) if report.feed is not None else 0
        written_feed = write_feed(report, Path(args.feed))
        print(f"feed={written_feed} v={SCHEMA_VERSION} events={events} "
              f"window={FEED_WINDOW_S}s")
    if args.history:
        # One line per window, each saying whether the log reaches its
        # start: a quarter the store has observed for three weeks is
        # published, and an operator reading stdout sees the three weeks.
        written_history = write_history(report, Path(args.history))
        coverage = " ".join(
            f"{window.days}d="
            f"{'full' if window.log_reaches_start else 'partial'}"
            for window in report.history
        )
        print(f"history={written_history} v={SCHEMA_VERSION} {coverage}")
    if args.timeline:
        written_timeline = write_timeline(
            build_timeline(store, replayed, report.as_of, table=AreaTable.from_csv(),
                           feeds=PRODUCTION_FEEDS,
                           horizon=horizon if index is not None else None),
            Path(args.timeline),
        )
        print(f"timeline={written_timeline} days={TIMELINE_DAYS}")
    return {FeedState.OK: 0, FeedState.DEGRADED: 5, FeedState.BLIND: 6}[report.feed_state]


def _cmd_record_week(args: argparse.Namespace) -> int:
    """Delegates to `mavo.recorder`, which the host can also run from stdin (D-038)."""
    return record_week_main([args.store, args.out, args.end, args.days])


def _cmd_level_reading(args: argparse.Namespace) -> int:
    """Delegates to `mavo.level_reading`, which the host can also run from stdin (D-038)."""
    return level_reading_main([args.store])


def _level_horizon(store: EventStore) -> Horizon | None:
    """The newest API read on record, taken before a replay (D-063).

    None after saying why on stderr: the level stream is then unread for
    this run, which every file says as "not read", never as a guess.
    """
    try:
        return read_horizon(store)
    except Exception as failure:  # noqa: BLE001
        print(f"[LEVELS-FAILED] {failure}", file=sys.stderr, flush=True)
        return None


def _moment(text: str, flag: str) -> datetime | None:
    """An ISO timestamp with an offset, or None after saying why on stderr."""
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError as failure:
        print(f"{flag}: {failure}", file=sys.stderr)
        return None
    if parsed.tzinfo is None:
        print(f"{flag}: {text!r} has no offset, and a moment without one names "
              "no instant", file=sys.stderr)
        return None
    return parsed.astimezone(UTC)


def _cmd_timeline(args: argparse.Namespace) -> int:
    """Write the timeline once, or print one moment of it, two ways (D-058, T90).

    **Two ways to print a moment, and the diff between them is the check.**
    `--store --at` asks the live rules about the moment directly: `compose`
    over the events stamped at or before it, the Polish composers at it, each
    pipe's liveness at it. `--file --at` only chooses, from a written file, the
    intervals holding the moment. Both print one JSON shape with sorted keys,
    so on the host `diff` between them is the acceptance check P0 names, run on
    the real store rather than on a fixture.
    """
    if args.at is not None:
        moment = _moment(args.at, "--at")
        if moment is None:
            return 2
        if args.file:
            payload = json.loads(Path(args.file).read_text(encoding="utf-8"))
            try:
                picture = picture_from_file(payload, moment)
            except ValueError as failure:
                print(f"--at: {failure}", file=sys.stderr)
                return 2
        elif args.store:
            store = EventStore(Path(args.store))
            _announce_migrations(store)
            horizon = _level_horizon(store)
            picture = picture_from_store(store, list(store.replay()), moment,
                                         table=AreaTable.from_csv(), feeds=PRODUCTION_FEEDS,
                                         horizon=horizon)
        else:
            print("--at needs --store or --file", file=sys.stderr)
            return 2
        print(json.dumps(picture, ensure_ascii=False, sort_keys=True, indent=1))
        return 0
    if not args.store or args.file:
        print("--out needs --store and takes no --file", file=sys.stderr)
        return 2
    if args.days < 1:
        print("--days must be at least 1", file=sys.stderr)
        return 2
    end = datetime.now(UTC)
    if args.as_of is not None:
        parsed = _moment(args.as_of, "--as-of")
        if parsed is None:
            return 2
        end = parsed
    store = EventStore(Path(args.store))
    _announce_migrations(store)
    horizon = _level_horizon(store)
    started = time.perf_counter()
    events = list(store.replay())
    replayed = time.perf_counter()
    payload = build_timeline(store, events, end, table=AreaTable.from_csv(),
                             feeds=PRODUCTION_FEEDS, days=args.days, horizon=horizon)
    built = time.perf_counter()
    written = write_timeline(payload, Path(args.out))
    done = time.perf_counter()
    body = written.read_bytes()
    counts = interval_counts(payload)
    print(
        f"timeline={written} bytes={len(body)} gzip_bytes={len(gzip.compress(body))} "
        f"events={len(events)} replay_s={replayed - started:.2f} "
        f"build_s={built - replayed:.2f} write_s={done - built:.2f} "
        + " ".join(f"{name}={count}" for name, count in counts.items())
    )
    return 0


def _cmd_analysis(args: argparse.Namespace) -> int:
    """Write `analysis.json` once and say what it cost (D-064).

    One run, one file: the unit that calls this is a timer, as the collectors
    are, so a run that fails leaves the last good file in place and says why on
    stderr, and the next run starts from the store rather than from anything
    this run left behind.
    """
    end = datetime.now(UTC)
    if args.as_of is not None:
        parsed = _moment(args.as_of, "--as-of")
        if parsed is None:
            return 2
        end = parsed
    store = EventStore(Path(args.store))
    _announce_migrations(store)
    started = time.perf_counter()
    events = list(store.replay())
    replayed = time.perf_counter()
    payload = build_analysis(store, events, end, table=AreaTable.from_csv(),
                             feeds=PRODUCTION_FEEDS)
    built = time.perf_counter()
    written = write_analysis(payload, Path(args.out))
    done = time.perf_counter()
    body = written.read_bytes()
    choices = payload["choices"]
    usable = choices["usable_weeks"] if isinstance(choices, dict) else []
    comparisons = payload["comparisons"]
    print(
        f"analysis={written} bytes={len(body)} gzip_bytes={len(gzip.compress(body))} "
        f"events={len(events)} replay_s={replayed - started:.2f} "
        f"build_s={built - replayed:.2f} write_s={done - built:.2f} "
        f"usable_weeks={len(usable)} "
        f"comparisons={len(comparisons) if isinstance(comparisons, list) else 0}"
    )
    return 0


def parse_windows(spec: str) -> tuple[int, ...]:
    """`--windows` as days, ascending, positive, distinct, holding the week.

    Rejected loudly rather than repaired: a spec that drops the week would
    publish a history whose windows include none the map shades by, and a
    duplicate or a zero is a typo that should not become a file.
    """
    try:
        days = tuple(int(part) for part in spec.split(","))
    except ValueError as failure:
        raise ValueError(f"not a comma-separated list of days: {spec!r}") from failure
    if any(day < 1 for day in days):
        raise ValueError(f"every window must be at least one day: {spec!r}")
    if len(set(days)) != len(days):
        raise ValueError(f"a window is listed twice: {spec!r}")
    if DEFAULT_TRAILING_DAYS not in days:
        raise ValueError(
            f"must include {DEFAULT_TRAILING_DAYS}, the window state.json "
            f"shades by: {spec!r}"
        )
    return tuple(sorted(days))


def build_parser() -> argparse.ArgumentParser:
    """Construct the argument parser."""
    parser = argparse.ArgumentParser(prog="mavo", description=__doc__)
    parser.add_argument("--version", action="version", version=f"mavo {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    fixture = subparsers.add_parser("fixture", help="generate a synthetic history into a store")
    fixture.add_argument("--out", default="data/raw/fixture.sqlite")
    fixture.add_argument("--weeks", type=int, default=52)
    fixture.add_argument("--seed", type=int, default=1968)
    fixture.set_defaults(func=_cmd_fixture)

    gate_cmd = subparsers.add_parser("gate", help="score candidate rules against the base rate")
    gate_cmd.add_argument("--weeks", type=int, default=208)
    gate_cmd.add_argument("--seed", type=int, default=1968)
    gate_cmd.set_defaults(func=_cmd_gate)

    policy = subparsers.add_parser(
        "policy", help="score the regime-split decision policy"
    )
    policy.add_argument("--weeks", type=int, default=208)
    policy.add_argument("--seed", type=int, default=1968)
    policy.set_defaults(func=_cmd_policy)

    fill = subparsers.add_parser(
        "backfill",
        help="walk channel history backwards, writing raw pages",
    )
    fill.add_argument("--out", required=True, help="directory for raw page snapshots")
    fill.add_argument("--pages", type=int, default=10, help="how many pages to fetch")
    fill.add_argument("--before", type=int, help="start below this post id (default: newest)")
    fill.add_argument("--stop-at-id", type=int, help="stop once a page reaches this id or lower")
    fill.add_argument("--delay", type=float, default=1.0,
                      help="seconds between requests; the tolerated rate is unknown")
    fill.add_argument("--quiet", action="store_true",
                      help="suppress the progress lines on stderr")
    fill.add_argument("--resume", action="store_true",
                      help="continue below the lowest id already in --out")
    fill.add_argument("--stub", help="read a saved page instead of the network")
    fill.set_defaults(func=_cmd_backfill)

    collect = subparsers.add_parser(
        "collect", help="poll the public channel once and report what was understood"
    )
    collect.add_argument("--stub", help="read a saved page instead of the network")
    collect.add_argument(
        "--store",
        help="append the parsed events and declarations to this store. Without "
             "it the poll reports and records nothing, which is what it did "
             "until 0.24.0.0 (F96)",
    )
    collect.add_argument(
        "--save-raw",
        help="write the fetched page verbatim into this directory before parsing "
             "(builds the sprint-5 corpus; the page is a ~20-message window, F27)",
    )
    collect.set_defaults(func=_cmd_collect)

    collect_api = subparsers.add_parser(
        "collect-api",
        help="poll api.ukrainealarm.com once and record the attempt",
    )
    collect_api.add_argument("--store", help="event store to append to")
    collect_api.add_argument(
        "--key-file",
        help="file holding the API key, 0600 and owned by the polling user. "
             "Omit to read MAVO_UKRAINEALARM_KEY, which is visible in "
             "/proc/<pid>/environ to anything running as the same user",
    )
    collect_api.add_argument(
        "--snapshot",
        help="file carrying the previous snapshot across runs. A oneshot "
             "deployment without it never observes an area leaving the "
             "snapshot, so no alert it raised ever clears",
    )
    collect_api.set_defaults(func=_cmd_collect_api)

    rso = subparsers.add_parser(
        "rso", help="poll the Polish civil-warning feed once and record the attempt"
    )
    rso.add_argument(
        "--category",
        choices=RSO_CATEGORIES,
        help="one published category. Omit to walk them all behind the "
             "all-categories canary, which is the only way to read the whole "
             "feed: the endpoint's own `wszystkie` returns 156 of 461 "
             "communiques and says nothing about the 305 it drops (T67), and "
             "a category nobody here knows of is found only by comparing the "
             "two (D-065)",
    )
    rso.add_argument(
        "--page", type=int, default=0,
        help="page number, or 0 for the unpaged reading. Pages are 1-based "
             "and the stop condition is an empty page, never a count derived "
             "from the feed's own `totalItems`, which reports the page rather "
             "than the total",
    )
    rso.add_argument(
        "--url",
        help="read this exact address instead, bypassing category selection. "
             "For reaching one voivodeship or a page nobody has modelled yet",
    )
    rso.add_argument("--stub", help="read a saved page instead of the network")
    rso.add_argument(
        "--store",
        help="append the communiques, and log the attempt whether or not it "
             "succeeded. Without it a refusal leaves no trace and a dead "
             "collector is indistinguishable from a quiet country",
    )
    rso.set_defaults(func=_cmd_rso)

    audit_cmd = subparsers.add_parser(
        "rcb-audit",
        help="compare the last seven days' RCB air-threat days in the store with gov.pl's "
             "list (D-068); exit 3 on a day gov.pl lists and the store lacks, or "
             "on a list that cannot be read",
    )
    audit_cmd.add_argument("--store", required=True)
    audit_cmd.add_argument("--out", help="write the verdict as JSON here")
    audit_cmd.add_argument("--stub", action="append",
                           help="read a saved list page instead of the network; repeatable")
    audit_cmd.add_argument("--today", help="YYYY-MM-DD, for tests; default is today in Warsaw")
    audit_cmd.set_defaults(func=_cmd_rcb_audit)

    airspace = subparsers.add_parser(
        "airspace",
        help="read PANSA's updated airspace use plan once and record what it said",
    )
    airspace.add_argument(
        "--url",
        help="read this exact address instead of the updated plan. Never the day "
             "plan as a fallback: it carries no ACTIVATED status (D-053)",
    )
    airspace.add_argument("--stub", help="read a saved body instead of the network")
    airspace.add_argument(
        "--store",
        help="append the structures and the plan's list, and log the attempt "
             "whether or not it succeeded",
    )
    airspace.set_defaults(func=_cmd_airspace)

    kpszsu_cmd = subparsers.add_parser(
        "kpszsu",
        help="read the Ukrainian Air Force's summaries once and record what they said",
    )
    kpszsu_cmd.add_argument(
        "--url",
        help="read this exact address instead of the channel's public preview. "
             "Catch-up is off for a hand-picked address: paging back from one "
             "page of somebody's choosing is not a window this store can bound",
    )
    kpszsu_cmd.add_argument("--stub", help="read a saved page instead of the network")
    kpszsu_cmd.add_argument(
        "--from-file",
        help="read a JSONL of recorded posts (`id`, `posted_at`, `text`) "
             "instead of the network, which is how the nights already "
             "harvested enter the store. Bulk reads run on the operator's "
             "machine; this reads a file and reaches nothing",
    )
    kpszsu_cmd.add_argument(
        "--store",
        help="append the readings, and log the attempt whether or not it "
             "succeeded. Without it a refusal leaves no trace",
    )
    kpszsu_cmd.add_argument(
        "--reread", action="store_true",
        help="read again, by this reader, every stored post an older reader "
             "read, from the text the store keeps. Reaches no network; the "
             "new readings land beside the old ones (D-070)",
    )
    kpszsu_cmd.set_defaults(func=_cmd_kpszsu)

    attempts = subparsers.add_parser(
        "attempts",
        help="attempt completeness for one feed: polls made, polls refused, "
             "stretches with neither, and messages that passed unseen (T66, D-038)",
    )
    attempts.add_argument("--store", required=True, help="path to the event store")
    attempts.add_argument(
        "--feed", default="channel",
        help="feed name in feed_attempts: `channel` or `rso`",
    )
    attempts.add_argument(
        "--cadence-s", type=float, required=True,
        help="the timer interval, in seconds. Required, never inferred: this "
             "command cannot read the timer, and deriving the interval from "
             "the data would calibrate the gap detector on the gaps it is "
             "looking for",
    )
    attempts.add_argument("--since", help="ISO timestamp with an offset, inclusive")
    attempts.add_argument("--until", help="ISO timestamp with an offset, exclusive")
    attempts.set_defaults(func=_cmd_attempts)

    latency = subparsers.add_parser(
        "latency",
        help="post timestamp against receipt, as a distribution over the "
             "store's window; an upper bound on the upstream, never a "
             "measurement of it (T40, D-038)",
    )
    latency.add_argument("--store", required=True, help="path to the event store")
    latency.add_argument(
        "--interval-s", type=float, default=30.0,
        help="the poll interval the collector ran at, in seconds. The measured "
             "lag contains it, which is why the figure is a bound on the "
             "upstream rather than a reading of it",
    )
    latency.add_argument(
        "--source", default=None,
        help="report one source_id rather than every one. F157: this flag "
             "existed in the instrument and not on this parser for one "
             "release, while two documents told an operator to use it",
    )
    latency.add_argument(
        "--allow-short", action="store_true",
        help="print a summary for a window under a week, marked as not a T40 "
             "measurement",
    )
    latency.add_argument("--json", action="store_true", help="machine-readable")
    latency.set_defaults(func=_cmd_latency)

    report_cmd = subparsers.add_parser(
        "report", help="render the current picture from a store"
    )
    report_cmd.add_argument("--store", required=True, help="path to the event store")
    report_cmd.add_argument(
        "--json", help="also write the state.json contract file to this path"
    )
    report_cmd.add_argument(
        "--feed",
        help="also write the feed.json event history to this path "
             "(24 hours, all areas, both roles; fetched on demand by a "
             "consumer rather than on every cycle)",
    )
    report_cmd.add_argument(
        "--history",
        help="also write the history.json trailing windows to this path "
             "(every window in --windows at oblast and raion granularity, "
             "from the same fold as the other two files; fetched on demand, "
             "D-048)",
    )
    report_cmd.add_argument(
        "--timeline",
        help="also write the timeline.json seven-day intervals to this path "
             "(areas, RCB communiques, PANSA zones and per-pipe coverage, from "
             "the same replay at the same moment; fetched on demand, D-058)",
    )
    report_cmd.add_argument(
        "--timeline-every", type=int, default=1,
        help="under --watch, write --timeline every N cycles, the first "
             "included (default %(default)s); T90 decides N on the measured "
             "cost",
    )
    report_cmd.add_argument(
        "--windows", default=",".join(str(d) for d in HISTORY_WINDOWS_DAYS),
        help="trailing windows in days for --history, comma-separated "
             f"(default %(default)s). Must include {DEFAULT_TRAILING_DAYS}, "
             "the window state.json shades by, so the week on the map and "
             "the week in the history are one fold",
    )
    report_cmd.add_argument(
        "--valid-for", type=int, default=DEFAULT_VALID_FOR_S,
        help="seconds a report may be trusted after its newest observation "
             "(default %(default)s, an assumption rather than a measurement)",
    )
    report_cmd.add_argument(
        "--watch", action="store_true",
        help="publish the contract on a fixed interval until stopped (needs --json)",
    )
    report_cmd.add_argument(
        "--interval", type=float, default=30.0,
        help="seconds between cycles under --watch (default %(default)s)",
    )
    report_cmd.add_argument(
        "--max-cycles", type=int, default=None,
        help="stop after this many cycles; omit to run until interrupted",
    )
    report_cmd.set_defaults(func=_cmd_report)

    record_week = subparsers.add_parser(
        "record-week",
        help="copy one week of a store into a new file holding exactly the rows "
             "the timeline's check reads, as a fixture recorded rather than "
             "written (D-058); read-only on the store",
    )
    record_week.add_argument("store", help="path to the event store")
    record_week.add_argument("out", help="the file to write; refused if it exists")
    record_week.add_argument("end", help="ISO timestamp with an offset ending the week")
    record_week.add_argument("days", nargs="?", default="7",
                             help="the window in days (default %(default)s)")
    record_week.set_defaults(func=_cmd_record_week)

    level_reading = subparsers.add_parser(
        "level-reading",
        help="D-050's reading of the level stream: changes inside alarms, the "
             "vocabulary, the age of standing declarations, and the verdict "
             "(D-063); read-only on the store",
    )
    level_reading.add_argument("store", help="path to the event store")
    level_reading.set_defaults(func=_cmd_level_reading)

    timeline_cmd = subparsers.add_parser(
        "timeline",
        help="the seven-day timeline.json: write it once and say what it cost "
             "(T90), or print one moment, asked of the store directly or "
             "chosen from a written file, so the two can be compared (D-058)",
    )
    timeline_cmd.add_argument("--store", help="path to the event store")
    timeline_cmd.add_argument(
        "--file",
        help="with --at: choose the moment from this timeline.json instead of "
             "asking the store; the output has the same shape, so a diff of "
             "the two is the check",
    )
    timeline_mode = timeline_cmd.add_mutually_exclusive_group(required=True)
    timeline_mode.add_argument(
        "--at", help="ISO timestamp with an offset: print the picture at this moment"
    )
    timeline_mode.add_argument(
        "--out",
        help="write timeline.json to this path once and print its size, raw and "
             "gzipped, and the time each step took",
    )
    timeline_cmd.add_argument(
        "--as-of", help="with --out: ISO timestamp with an offset ending the window (default now)"
    )
    timeline_cmd.add_argument(
        "--days", type=int, default=TIMELINE_DAYS,
        help="with --out: the window in days (default %(default)s)",
    )
    timeline_cmd.set_defaults(func=_cmd_timeline)

    analysis_cmd = subparsers.add_parser(
        "analysis",
        help="the weekly analysis.json: thirteen Warsaw weeks of the band's alarms "
             "and of RCB's alerts, every reader's choice of weeks compared, written "
             "once (D-064)",
    )
    analysis_cmd.add_argument("--store", required=True, help="path to the event store")
    analysis_cmd.add_argument(
        "--out", required=True,
        help="write analysis.json to this path once and print its size, raw and "
             "gzipped, and the time each step took",
    )
    analysis_cmd.add_argument(
        "--as-of", help="ISO timestamp with an offset ending the window (default now)"
    )
    analysis_cmd.set_defaults(func=_cmd_analysis)

    reconcile_cmd = subparsers.add_parser(
        "reconcile",
        help="close channel-era episodes a fresh API snapshot licenses closing",
    )
    reconcile_cmd.add_argument("--store", required=True, help="path to the event store")
    reconcile_cmd.add_argument(
        "--snapshot", required=True,
        help="the collector's persisted snapshot; must be fresh, a gap licenses nothing",
    )
    reconcile_cmd.add_argument(
        "--apply", action="store_true",
        help="write the rows; without it every planned row is printed and none lands",
    )
    reconcile_cmd.add_argument(
        "--dry-run", action="store_true",
        help="explicit form of the default. Accepted because docs/DEPLOYMENT.md "
             "has documented it since the D-041 switchover while the parser "
             "exited 2 on it (F134), and a runbook command that fails is worse "
             "than a flag that does nothing",
    )
    reconcile_cmd.add_argument(
        "--unmask", action="store_true",
        help="also raise an ACTIVE for every (area, kind) the fresh snapshot is "
             "reporting whose newest stored row is a clear or missing (D-044). "
             "Required alongside --apply when a ghost sits on an area the "
             "snapshot is reporting, because closing it alone would take a live "
             "area dark",
    )
    reconcile_cmd.set_defaults(func=_cmd_reconcile)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point. Returns a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    result: int = args.func(args)
    return result


if __name__ == "__main__":
    sys.exit(main())

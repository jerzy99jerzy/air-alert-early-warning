# Changelog

All notable changes to this project. Entries state the defect, not the change.

**Releases 0.1.0 to 0.3.1.0 have no tags, and that is a debt rather than an
oversight.** They predate this repository being under version control, so the
first tagged release is 0.3.2.0. The alternative was reconstructing commits to
hang the earlier tags on, which would make the history lie about when the code
existed; a stated debt is cheaper and true. Their artefacts exist only as
hand-assembled archives with a `MANIFEST.sha256`.

**0.5.0.0 and 0.5.1.0 also carry no tags.** They were cut and verified but never
pushed: the corpus retrieval work moved fast enough that three releases happened
between one push and the next, and reconstructing commits for tree states that
were never published would be inventing history to satisfy a rule the rule does
not ask for. Their entries stay below because the defects they record are real.
The first tag after 0.4.0.0 is v0.5.2.0.

## 0.63.4.1 - 2026-12-04

**F209 was older than the night it was found, and 0.63.4.0 dated its own
rewrite from the wrong version** (F209, F210). Documents only: nothing under
`mavo/` moves but the version string.

- **RCB's second all-clear sentence was in the store from 2026-10-16.** A
  read-only pass over every stored communique found "Odwołano zagrożenie
  atakiem z powietrza" in the body of three lubelskie records before the one
  of 2026-12-04 (16 October, 20 and 23 November), each read as a threat by
  the release then installed. F209, D-071 and THREAT-MODEL's MT19 now say so.
- **The rewrite of 2026-12-04 was at 21:43:14**, and 21:45:19 a second edit:
  corrected in D-071, F209, DEPLOYMENT, a test's docstring and the 0.63.4.0
  entry below. The comment above `ALL_CLEAR_BODY_TERMS` keeps 21:45:19 until
  a release touches `mavo/`.
- **The check 0.63.4.0 asked for before its tag could not fail, and it ran
  after the install** (F210). Its six versions are all all-clears, read by
  hand.
- `Installed` in DEPLOYMENT is 0.63.4.0, measured after the install; T86
  records the counts per term over the whole store.

## 0.63.4.0 - 2026-12-04

**RCB's all-clear in a sentence no term read was published as a threat, and
the ended alert painted until the install** (F209, D-071). Found by the
operator on 2026-12-04 at 22:07, on the map.

- **RCB rewrote a lubelskie alert into its all-clear in place** at 21:43:14
  and edited it again at 21:45:19 (corrected in 0.63.4.1, F210): title
  "ALERT RCB" and `valid_to` 23:59 unchanged, the body "UWAGA! Odwołano
  zagrożenie atakiem z powietrza. Brak zagrożenia na terenie Polski." No
  all-clear term read it; `z powietrza` did. `odwołano zagrożenie` is now a
  body term beside `zakończył się atak`; the bare verb stays out.
- RSO's body of that evening is recorded byte for byte in
  `tests/fixtures/rso_atak-z-powietrza_2026-12-04.xml`. Attacks A30 (an alert
  that calls off a school day stays an alert) and A31 (the rewrite paints
  nothing), each with a mutation; A25's mutation re-aimed at the rewritten
  line.
- No unit, flag, table or migration moves. The live block, the slider and
  `pl_rcb_recent` read the stored versions afresh after the restart.

## 0.63.3.0 - 2026-11-22

**Reader 7: two shapes of a day summary the corpus did not hold** (F208).
Found the night 0.63.2.0 was installed, on the production store.

- **The sky's second wording**, `… ще в повітрі` from 31 October, is cut like
  the first; the downed sums of 31.10, 1.11 and 2.11 (124, 280, 147) are
  published where they were unknown.
- **A day's `Крім того` paragraph** ends its downed list and its weapons are
  read as launched (`ворог завдав удару`); 30.09 is no longer flagged and
  publishes 254.
- Five days recorded from the store in `tests/fixtures/kpszsu/days-later.jsonl`.
  The install owes one `mavo kpszsu --reread`.

## 0.63.2.0 - 2026-11-22

**The day summaries are published, and the strike series run to half a year
and to the start of the record** (D-070, F206, F207). Asked for by the
operator on 2026-11-22.

- **`strike_day_tally` and `strike_day_history`**, the latest day summary and
  the days in the shape of the night's two keys, with the hours each day names
  (`period`). Never added to a night: a day ends at 18:00 or 19:00 and the
  night of the next date begins at 18:00. A flagged day publishes no figure.
- **Windows 7, 30, 90 and 180 days and the whole record** for nights and days
  (`since_start`, `record_start`, `in_record`). A window longer than the
  record says how much of it is held and its sum stays a floor.
- **Reader 6. A day summary's sentence about the sky at the hour of writing
  was read as a launched or a downed item** (F206): on 28.08, 29.08 and 01.09,
  found by reading the six day summaries by hand. A day now carries checks of
  its own. Nights read as before, all 91.
- **A second reading of a stored post was dropped** (F207): the digest did
  not carry the reader, so D-056's "two readings side by side" had never
  happened. `mavo kpszsu --reread` reads every post an older reader read from
  the text the store keeps.

## 0.63.1.0 - 2026-11-01

**The airspace layer was empty on every day off, and nothing compared the RCB
record with what RCB published** (F205, D-068, D-069). Found by the operator
on 2026-11-01.

- **A reservation announced by an AIP supplement or a NOTAM is drawn** when
  the plan holds it as PLANNED (D-069). On 2026-11-01 UUP held 113 PLANNED and
  0 ACTIVATED while TSA EPTS551 stood over lubelskie under SUP32/26; such a
  zone carries `basis: "published"` in its properties.
- **`mavo rcb-audit`**, a reconciliation run every three days, of of the store's RCB air-threat
  days against gov.pl's list over the last seven; exit 3 on a day gov.pl lists and the store
  lacks, or on a page with no "Alert RCB" title. Its verdict is written with
  `--out`. A unit pair for the host is in `docs/DEPLOYMENT.md`.
- **`feed.json` stream items carry `area_name`** (additive), so the site can
  say which area of an oblast a transition was in instead of six identical
  rows of one oblast-wide all-clear.
- **Tests**: `tests/test_rcb_audit.py` (new); one in `tests/test_poland.py`
  pins D-069.
- **Documents.** DECISIONS 2.42 (D-068, D-069), METHODOLOGY 2.79 (F205), MANUAL 3.23, DEPLOYMENT 1.63, BRIEF 2.37 and BRIEF-PL 2.38 (coverage figure).

## 0.63.0.0 - 2026-10-25

**A full review of 0.62.0.0 found seven controls broken, and four of them had
shipped twice since the review of 2026-10-08 named them** (F204). Every finding
was reproduced in the review's session and re-run before it was repaired;
`docs/reviews/0.63.0.0.md` carries them.

- **An alarm that ended inside an API gap is closed by the read after it**
  (D-066). A stale, corrupt or missing snapshot withheld the diff, the next
  diff was taken against the shorter list, and the alarm stood in the store
  and on the map until the same area's next alarm ended. `collect-api` now
  closes, against its own read, every API alarm the store holds open that the
  read does not list, dated by the read and marked `absent after observation
  gap`; `reconcile` closes the API ghosts already on record. Threat row MT20,
  attack A21.
- **A body that is not the alerts list is refused, not read as `[]`.** An
  error envelope, `{}`, `null`, or a list in which no region record reads used
  to clear every open alarm. A readable record beside an unreadable one is
  still counted as F138 settled. Attack A22.
- **The API key no longer follows a redirect off its origin.** urllib's
  handler copied `Authorization` onto any `Location`; a request with
  credentials now follows a redirect to its own scheme, host and port only.
- **The publish loop outlives the liveness read, `compose` and the run log.**
  Each raised out of `report --watch` with a traceback and no PublishReport;
  each now degrades its cycle (`sources: null`, a blind picture, no run log)
  and says so once on stderr.
- **"Zakończono ewakuację" inside an alert no longer ends it** (D-067). The
  bare verb `zakończono` was an all-clear body term; only the measured
  sentence stays. Attack A25.
- **The canary is two-sided.** A feed that renamed `<news>` parsed as empty
  in every address and in the canary, and the walk exited 0 having stored
  nothing: F203's observable with the new control green. A record under a tag
  the parser does not know is counted unreadable, and a scope that does not
  list what the walk read in the categories it covers vouches for nothing.
  Attacks A23 and A24.
- **A blind cycle writes `counts_24h` as three nulls**, the shape `mavo-site`
  has accepted under `blind` since 4.91.0.0 (D-S95); `contract_check` pins
  both shapes. Attack A26.
- **The analysis and the slider have mutants.** `mavo/analysis.py` and
  `mavo/timeline.py` had none in the harness; A27 (an unobserved week is not
  a quiet one), A28 (an unread RSO list is not a week without alerts) and A29
  (a rejected walk is never painted on the slider) are their first. Harness:
  27 of 27 killed.
- **Documents.** `docs/DECISIONS.md` 2.41 (D-066, D-067, and D-065's cost
  corrected: two requests more a run, not one), `docs/METHODOLOGY.md` 2.78
  (F204), `docs/THREAT-MODEL.md` 2.10 (MT20; MT19 two-sided),
  `docs/MANUAL.md` 3.22, `docs/DEPLOYMENT.md` 1.62 (the install and the one
  `reconcile` it owes). **TODO**: T97, a gate for figures in prose; T98, the
  RSO cadence the repository still declares as 900 s; T99, the running week
  on the analysis page.

## 0.62.0.0 - 2026-10-23

**RCB's air alerts moved to a category the walk did not read, and for two days
the page said RCB had raised none.** RSO's portal build of 2026-10-21 opened
`atak-z-powietrza` and the air-attack communiques left `ogolne` for it. The
walk read its five known addresses every minute without a failure, the store
took no air communique after 2026-10-21 02:46:21 UTC, and the map, the slider
and the forty-eight-hour register published a quiet country through RCB's
alerts of the evening of 2026-10-21 and the night of 2026-10-23 (F203). The
operator saw it by eye; no control was keyed on anything but failure, and
nothing failed.

- **The sixth category is walked** (`rso.CATEGORIES`), and the RCB scope is
  `ogolne` and `atak-z-powietrza` joined from `poland.AIR_URL_SINCE`,
  2026-10-21 02:46:22 UTC, the earliest instant the record cannot rule out
  (D-065). One rule, `joined_read` and `joined_members`, serves the live
  cycle, the slider, the register and the recorder: a list is as current as
  its stalest address, and a moment that needs an address nobody read is
  `null` live and unread in the record, never quiet.
- **The two days are published as unread, not recovered.** The register's
  `unread` opens at `AIR_URL_SINCE` and closes at the first walk the canary
  vouches for, computed from the reads the store holds; nothing is entered by
  hand, and nothing the publisher no longer lists comes back.
- **Every walk is checked against the publisher.** `mavo rso` reads the
  partial `wszystkie` scope first, as a canary it never takes a list from;
  `rso.unwalked` names what it lists that no category returned. On a find, or
  when the canary or a category was refused, no address of the run gets a
  read row, each gets a refusal carrying `[UNKNOWN-CATEGORY]` or
  `[UNVOUCHED]`, and the run exits 3. Seven requests a run where there were
  five; a clean walk prints `refused=0/7`, no `[UNKNOWN-CATEGORY]` or
  `[UNVOUCHED]` line, and exits 0. A walk of a later page skips the canary.
- **A list is shown only under the read that vouched for it.** Each address's
  list is the newest at or before that address's own read, in the live cycle,
  the slider and the register alike, so the lists a rejected walk still
  writes, as evidence, are never painted under the walk before it. Found by
  the release's review (`docs/reviews/0.62.0.0.md`), with three more repairs
  made before the tag.
- **Threat row MT19**, with harness attacks A19 (the command against a feed
  with an alert in an unknown category) and A20 (the composer with the air
  address unread), each killed by its mutant: 18 of 18. A seeded test sets the slider
  against the live cycle over random two-address histories.
- **Documents.** `docs/DECISIONS.md` 2.40 (D-065), `docs/METHODOLOGY.md` 2.77
  (F203), `docs/THREAT-MODEL.md` 2.9, `docs/MANUAL.md` 3.21 (the walk's new
  lines), `docs/MECHANISMS.md` 2.9, `docs/DEPLOYMENT.md` 1.61 (two releases
  behind; what the install must read). **TODO**: T95, the host reading; T96,
  FEED-SPEC's five categories, left for its own release on purpose because
  the document is written for the ministry under its own editorial rules.

## 0.61.0.1 - 2026-10-19

**The documents described a system several releases old, and the README most
of all.** Read against the tree at `v0.61.0.0` and against the host the
morning after its install, the prose said the channel's latency had never been
measured, that the site reads two files, that the deployed report runs every
120 s, that the page makes no third-party request, that the API has no
adapter, that nothing is resident and that `mavo watch` is coming. Each was
true once and was made false by work that was done, which nothing prompts
anybody to write down (F202, F118's class a fifth time). Documents only;
nothing under `mavo/` moves but the version string.

- **README.** The latency paragraph quotes T40's row and says the API has
  none; the contract is four files, the diagram draws the three context
  readers and the analysis, and the quick start runs what the host runs;
  `@kpszsu` joins the source table; the map's Google tiles are named as the
  page's one third-party request, as the site's privacy page already does;
  the layout carries the eight modules and five subcommands it lacked; the
  gate's cost is re-measured; T55 and T69 are written as closed; the
  *Measured claims* list points at the pinned figures instead of repeating
  stale ones, and the precision ceiling falls 21 to 18 with it.
- **`docs/DEPLOYMENT.md` 1.60.** The 0.61.0.0 install read on 2026-10-19:
  installed 2026-10-18 20:19:55 UTC, byte for byte the tag by its content
  digest, nine services and seven timers, the push's fourth file, and the
  analysis file identical on both hosts. The deploy history reaches 0.61.0.0;
  the RSO egress row says 60 s and names the repository debt it still
  carries. **T94 closes** with the host's figures.
- **`docs/ARCHITECTURE.md` 2.9.** The component map and the block index carry
  the report, the week, the analysis, the RCB register, the strike tally and
  the declared level; two process shapes rather than one; module line counts
  re-read and no longer called regenerated.
- **`docs/WEBAPP.md` 3.21, `docs/OBSERVABILITY.md` 1.2, `docs/MANUAL.md` 3.20,
  `docs/MOBILE.md` 1.7, `docs/MVP.md` 3.12, `docs/CHANNEL.md` 1.13,
  `docs/MECHANISMS.md` 2.8.** The four pushed files and `known` at 5; the
  run log running on the host and an example that called a flag the reader
  does not have; `mavo watch` superseded by D-031; T25 decided and the
  classifier no longer 0 of 20; section 8a no longer called empty; T6 named
  as overdue.
- **The briefs** (2.34, 2.35) name the five things the page gained after the
  three layers they listed, and stop naming 0.55.2.0 as the pins' release.
- **METHODOLOGY** (2.76): F202. **TODO**: T94 done.

## 0.61.0.0 - 2026-10-18

**The record could say what one moment and one week looked like, and nothing
about how a week compared with the weeks before it.** The operator asked on
2026-10-18 for a page that sets the last weeks of the alarm record against
earlier ones, the reader choosing how many of each, and shows what was
happening in Ukraine whenever RCB raised an air alert in Poland. D-064 is the
file it reads; the consumer's 4.92.0.0 draws it (D-S97).

- **`mavo analysis --store --out [--as-of]` writes `analysis.json`**, its own
  version 1: thirteen Warsaw calendar weeks of the band, the 26 raions within
  150 km of the border, and of RCB's alerts, with every choice of one to four
  recent usable weeks against at least two before them computed as its own
  comparison, so the page selects and computes nothing. Written atomically by
  `report.write_analysis`, compact, and it prints what it cost.
- **Per observed minute, one instrument at a time.** A minute the record did
  not see counts in neither numerator nor denominator: before the first
  change, a pipe's gap, three hours or more with no change anywhere, a band
  raion in a state that is not a reading. A week less than half observed is
  not usable and carries no figure. An onset never straddles the switch from
  the channel to the API.
- **Six measures and a verdict against the range of the background weeks**,
  not a test: `all_above`, `some_above`, `in_range`, `some_below`,
  `all_below`, and `thin`, `not_computable` and `not_assessed` for a
  comparison not made. The episode verdict is recomputed with short breaks
  merged.
- **RCB from the register's own walk** (D-062): the read cadence measured from
  the reads, weekly counts read at two cadences not compared, the band around
  every alert, the oblasts under alarm at each voivodeship's alerts with every
  tie named, how soon an alert was seen from its own time and never from
  none, and simple rules held to the record.
- **Silence is not calm, in seven places the release's review found** (F200):
  a rule's firing and its idleness only where the RSO list was read through
  it, idleness against every alert, an episode "without an alert" only if
  read throughout, a choice's coverage over its own weeks, the run of long
  days from the recent weeks' last day, thirteen weeks in a Monday's first
  minute, and an alert cut at the window's last whole minute. None changed the
  file the production export of 2026-10-18 gives, byte for byte.
- **Tests that held two of sixty mutants** (F201): `tests/test_analysis.py`
  now works out every expected figure from windows written by hand, one rule
  to a case, and kills 63 of 66 hand mutants; the review lists the three that
  survive and why.
- **`tools/contract_check.py`** gains `check_analysis`: the file names its
  version and every block the site reads, every comparison names two groups
  it carries and a verdict from the vocabulary, and a week a gap blinded has
  no figure.
- **Deployment** (`docs/DEPLOYMENT.md`): `mavo-analysis.service` and
  `mavo-analysis.timer`, hourly, quoted; the push unit's fourth file; the
  site first. No table, flag or existing unit moves. T94 is the host's
  reading.
- **DECISIONS** (2.39): D-064. **METHODOLOGY** (2.75): F200, F201.
  **MANUAL** (3.19): `mavo analysis`. **WEBAPP** (3.20), **DATA-FLOW** (1.9),
  **DEPLOYMENT** (1.59). **TODO**: T94. **Review**: `docs/reviews/0.61.0.0.md`.

## 0.60.0.0 - 2026-10-04

**The level the source declared for every alarm reached the store from
2026-09-09 and reached no reader.** D-050 held it back until the rows had been
read; the reading was due on 2026-09-12 and was never recorded (F195). It is
now the first step of this release's install, and D-063 publishes the level.

- **`areas[].level`, `areas[].kinds[].level` and `alert_levels`, additive
  against schema 3.** A level is `{"word", "declared_at"}` (on the area also
  `kind`), the word verbatim, or `null`; `alert_levels` is present when the
  cycle read the stream, so `null` and "not read" cannot be confused, and its
  `recorded_since` says from when the record runs.
- **A level stands while the source lists it.** `alert_levels` gains
  `first_read` and `last_read`, stamped by the read that listed a declaration;
  `collect-api` writes them before its rows and records the read last. An
  ACTIVE kind wears the newest declaration on its key, stamped by the moment,
  whose newest listing is no older than the read in effect: a declaration
  stands from its own stamp until a read asked after its newest listing has
  its page in hand. Nothing else wears one. The area's level is the loudest of
  its kinds, a word no release knows above `Red` above `Yellow`, not the
  headline kind's. The first design bounded a level by the alert rows, and the
  rows cannot say what the source still lists (F196).
- **A read speaks from its page, and a picture from one horizon.** The read in
  effect is the newest asked among those whose page was in hand, so no alarm
  loses its level before its own all-clear; every command that replays takes
  the newest read before its replay and uses none after it (F198).
- **The week carries it.** Every area interval gains `level`, a level change
  inside an alarm is a new interval at the declaration's stamp, and
  `areas.levels` carries `recorded_since`. The agreement test holds the file
  to `compose` at every edge over generated alarms, declarations and reads,
  slow pages included.
- **MT18 and harness A16, A17 and A18**: a new alarm never wears its
  predecessor's colour, a level the source stopped listing leaves an alarm
  that goes on, and an alarm keeps its level until it ends; each attack has a
  mutation in the register.
- **Failures cost the level only.** A failed read drops `alert_levels`, and the
  levels of a week written in the same cycle, for that cycle
  (`[LEVELS-FAILED]`), and nothing else; `timeline --at` prints the same line
  and draws its moment without levels.
- **The store moves**: two nullable columns, announced by two
  `[STORE-MIGRATED]` lines on the first opening, and two indexes, so the
  install takes a point of return (`docs/DEPLOYMENT.md`).
- **The install starts with D-050's reading**: `mavo level-reading STORE`,
  read-only, whose module imports nothing from this package, so the host's
  own python3 runs it from stdin before the release is installed (D-038). Its
  verdict is the stop condition of the first step, and its count is pinned by
  `tests/test_level_reading.py`.
- **DECISIONS** (2.38): D-063, and D-050's status closed by it.
  **METHODOLOGY** (2.74): F195 to F199. **THREAT-MODEL** (2.8): MT18.
  **WEBAPP** (3.19), **DATA-FLOW** (1.8), **MANUAL** (3.18), **MECHANISMS**
  (2.7), **FEED-SPEC** in both editions (3.6), **DEPLOYMENT** (1.58). **TODO**:
  T93. **Review**: `docs/reviews/0.60.0.0.md`. Two historical figures a
  pattern replacement had rewritten are restored (F197).

## 0.59.0.0 - 2026-09-28

**An RCB alert that ended in the morning was in no key by the evening.**
`pl_warnings` holds what paints now and `pl_all_clear` what is cleared and
still listed, so the question the operator asked for the areas page - which
voivodeships had RCB alerts in the last forty-eight hours - had no answer in
the contract, only in the slider, for a reader who scrubbed to the right
quarter-hour. D-062 publishes it.

- **`pl_rcb_recent`, additive against schema 3.** The trailing forty-eight
  hours, one row per voivodeship with an alert that painted or an all-clear
  announced in them: each alert with RCB's `valid_from`, the stretches it
  painted and why the last one stopped, each all-clear with RCB's own stamp for
  it and the read that first listed it, and `unread`, the stretches the reads
  could not cover. Its own guard in the report loop, so it goes `null` alone,
  `[RCB-RECENT-FAILED]` on stderr.
- **What painted is the week's own walk; why it stopped is read off the
  lists.** `mavo/rcb_recent.py` takes the painted stretches from
  `timeline.rcb_layer` and decides nothing about them, and
  `tests/test_rcb_recent.py` asks `warnings_blocks` at the first instant, the
  last tick and the end of every stretch, and at sampled window ends compares
  the alerts still open with the list the composer paints. The end of a
  stretch is read off the list the store recorded, version by version, with
  the composer's own readings of a row, because the verdict drops an expired
  communique and would call a rewrite that had already expired a withdrawal.
- **Five endings, each naming its clock**: `rewritten` at the `updated_at` RCB
  wrote on the rewrite, `all_clear` at that all-clear's `announced`, never its
  `valid_from`, and `expired` at `valid_to`, all three RCB's; `withdrawn` at
  the read, and `unread` at the last read that saw the alert, both the read's.
- **`unread` at the pipe's own threshold.** Two reads further apart than
  `silence_is_an_outage_s`, 1,800 s for RSO, leave the stretch between them
  unread, as do the verdict's `null` stretches and the stretch before the
  first poll. An empty `unread` says what the reads found, not what RCB did:
  an alert raised and taken off the list between two reads is never seen.
- **Measured on the week the host recorded.** Its eight alerts end three
  rewritten in place, three past `valid_to`, one swapped for an all-clear at a
  single read and one first read gone 4.5 minutes before its `valid_to`;
  D-055's pairing inside one list ends none of them, and the map was right
  each time because each stopped painting on its own terms. RCB also moves
  `valid_to` (23362967, 23:59 to 02:00), which is one of D-055's reopen
  conditions and is left to T86. Over the last two days of that week the key
  is 2,705 B compact and takes about 0.12 s a cycle in the session's
  container.
- **F193 and F194: the first design passed its own tests with rules taken out,
  and its documents said what the code and the recording did not.** Eleven hand
  mutations left three rules no test could fail, a review by a second agent
  found five more, and a second reading of the reworked tree six more (F193).
  The same review found an empty `unread` vouching for an hour without a read,
  an alert whose `valid_from` RCB moved back reported as withdrawn while its
  all-clear named it, and a rewrite put on the read's clock while the feed
  carries RCB's `updated_at`; the second reading, an end dated by an
  all-clear's `valid_from` and five sentences that overstated (F194). All were
  repaired before release, and forty hand mutations of the module, each a
  single edit of a rule, turn its tests red.
- **T92 opened**: the key on the host, read rather than declared.

## 0.58.0.1 - 2026-09-28

**The host ran 0.58.0.0 and wrote the week, and the tree said it ran 0.57.0.0
and wrote none.** The switch-on D-058 ordered was carried out on 2026-09-28
and T90 was measured on the way to it, so the host table, the backlog and two
documents described a state the host had left. Documents only; nothing under
`mavo/` moves but the version string.

- **T90 closed with the host's figures.** On the installed 0.58.0.0, as
  `mavo`: 1,097,908 B written, 109,491 B gzipped, the replay of 42,758 events in
  1.0 s, the build in 5.2 s, and three moments printed from the store and from
  the file the same byte for byte. The report unit carries
  `--timeline-every 10`, and the reason stands beside the reading.
- **`docs/DEPLOYMENT.md` 1.56.** A reading of 2026-09-28 with the switch-on in
  D-058's order: the site's target and routes first, then the push unit's
  third file, sent only after a rewrite, then the flag. 31 writes and 31
  deliveries in the first 303 cycles. The `main` and `Behind by` rows move to
  the newest table; the host runs 0.58.0.0.
- **F189. A heading counted seven services and five timers** for three releases
  after `mavo-kpszsu` made them eight and six. The two briefs count 167
  defects.
- **`docs/DECISIONS.md` 2.36 and `docs/WEBAPP.md` 3.17.** D-058's cost is
  measured on the host now, and the contract section no longer says that no
  unit writes the week.

## 0.58.0.0 - 2026-09-27

**The past had no file, and three functions asked about it answered about the
present.** The site's seven-day slider needs the week as a record, and nothing
in the contract carried one: D-054 recorded the lists and left open how history
reaches a reader. Building the answer found that the Polish composers and the
liveness measure took a moment and read the newest row the table held,
whatever the moment was, so a past moment was drawn with a later list and
every past pipe read as delivering (F188). D-058 answers D-054: one file of
intervals, each layer on the clock its data has.

- **`timeline.json`, written by `mavo report --timeline PATH`**, from the same
  replay and at the same moment as the other files, compact, over the trailing
  seven days: the areas as intervals of the contract's own area item, the
  place written once; `pl_warnings` and `pl_all_clear` as intervals of their
  exact values; the drawn PAŻP zones per zone, the outline written once; and
  per pipe the gaps in which the live `sources` rule would not have said
  `delivering`. Half-open intervals, `to: null` still open, stamps at
  microseconds. No unit passes the flag: the consumer's target and route, the
  push unit's third file and T90 come first, in that order
  (`docs/DEPLOYMENT.md`).
- **Two clocks, and the file says which.** An area changes at source time: its
  picture at a moment is `compose` over the events stamped at or before it,
  which is what the store knows today about that moment, rows that arrived
  after an outage included. The Polish lists change at read time, the only
  clock they have, so a change reaches the file up to one poll late.
- **One rule, two implementations, and a test between them.** The timeline
  decides nothing. It finds the instants at which `report.area_picture`,
  `poland.warnings_verdict`, `poland.airspace_reading` with `poland.drawn`, and
  the threshold of `measure_feed` can change, and asks them there.
  `tests/test_timeline.py` holds the file's picture of a moment, built by
  selection alone, equal to those rules asked directly, at random instants and
  at every boundary a microsecond either side: on generated logs, on the RSO
  page of 2026-09-16 and the UUP plan of 2026-09-14, and on a week recorded
  from the production store.
- **The file refuses what would read as calm.** A cycle whose replay failed
  writes no file, because a week folded from an empty log is a week without
  alerts. A moment outside the window is refused, not answered empty. Before a
  pipe's first poll the file says where its record starts.
- **F188: a moment asked, the newest row answered.** `warnings_blocks`,
  `airspace_block` and `measure_feed` read the table's tail whatever `as_of`
  said; harmless for the live cycle, whose moment is now, and wrong for every
  other. `newest_attempt_at`, `newest_read`, `newest_read_at` and
  `newest_refusal_detail` take `at`; the three pass their moment; and the
  rules they apply are taken out of their reads so the timeline applies the
  same ones.
- **A full tie is named by the kind, not by the order of the rows.** Two kinds
  of one area with the same state and both stamps equal, one API poll
  reporting both, took the headline from whichever kind the fold met first,
  and the live cycle and the timeline meet rows in different orders.
  `report.area_picture` sorts by the kind's name first.
- **`mavo timeline`.** `--out` writes the file once and prints its size raw and
  gzipped and the time each step took, which is T90's instrument; `--store
  --at` and `--file --at` print one moment asked of the rules and chosen from a
  file, in one shape, so a `diff` is the acceptance check on the host.
- **`mavo record-week`.** One week of a store, holding the rows the timeline's
  check reads and nothing else, read-only. A subcommand because its input is
  the store (D-038), and stdlib only, so the host's own interpreter ran the
  same file before this release existed.
- **Measured on a week the host recorded** (the one ending 2026-09-26, now
  `tests/fixtures/store_week_2026-09-26.sqlite3.xz`, 1,350,168 B): the file is
  1,143,022 B as written and 113,149 B gzipped; 3,753 area intervals are nine
  tenths of it, beside 26 communique intervals, 174 zone intervals and 8
  gaps. Built in 1.79 s in the session's container, which replays 7,491
  events where the host replays its whole log.
- **T90 opened**: the file's size and the cost of a cycle, measured on the host
  before the flag goes in.

## 0.57.0.0 - 2026-09-24

**The nights the reader could not see, and a figure they printed that this
producer called unknown.** `Bilans nalotu` published one night, on the reading
that a series of nights is a trend (D-056 clause 8). A single night has no
scale: 186 shot down means nothing to a reader who cannot tell it from the
worst night of the quarter. D-057 amends that clause - the nights are published
as their own figures side by side, and every rate, average, trend line and
comparison between windows stays refused.

- **`strike_history`, a second key beside `strike_tally`.** One point per night
  across ninety nights, three windows over them (7, 30, 90 - the same triple as
  `history.json`, imported from it rather than written again), and per window a
  sum, the count of nights that went into the sum, a completeness flag and the
  peak night. Additive against schema 3, like the key it sits beside.
- **A window sum ships with its coverage or it is not readable.** Adding figures
  across nights is the one new piece of arithmetic in this release, and a sum
  over 89 of 90 nights presented as ninety nights would be the claim this
  project exists to refuse. The count travels with the sum and the page writes
  `co najmniej` when the two disagree. A night with no figure is `null`, drawn
  as a gap, never as a column of zero.
- **The series is dense.** One entry per calendar night, read or not, because
  a series holding only the nights it has draws four columns across seven days
  and looks complete. `read` false is a night nobody read and `read` true with
  no figure is a night read that gave none; both are blanks on the page and
  they are different claims about us.
- **The window is anchored on the clock, not on the newest row.** A window
  ending at the last night in the store slides backwards with a dead pipe and
  keeps reporting a full week. The one exception is data rather than a
  threshold: the night in progress has no summary until morning, so a window
  ends on today's Kyiv date when a reading for it is held and on yesterday's
  when it is not.
- **F187: a figure printed in their first line, published as an unknown.**
  `headline_total` read a total, or a missile figure and a drone figure to add;
  a drone-only night (`ЗБИТО/ПОДАВЛЕНО 63 ВОРОЖІ БПЛА`) carries neither, so the
  contract said `null` and the page printed that no figure was given above a
  breakdown listing those same 63 drones. 35 of 91 recorded nights, six weeks
  live. A third branch takes the single headline figure when the other class is
  absent and the headline names no unnumbered class; the guard is the repair,
  because on 2026-07-01 a missile with no number stands beside 130 drones and
  there the single figure is not the night's total. Coverage 55 to 90 of 91.
- **`EventStore.strike_nights_since`** returns one reading per night, the
  latest, under the filter `newest_strike_night` uses, so the tally above the
  windows and the last column of the chart cannot disagree.

## 0.56.0.0 - 2026-09-22

**`Bilans nalotu`, the strike tally, reaches the contract.** The Ukrainian Air
Force publishes a summary of every night on `@kpszsu`; 0.55.4.0 put the reader
of those summaries in the tree, and this release gives it a command, a table, a
timer and a key in `state.json` (D-056). The key is additive against schema 3,
so `SCHEMA_VERSION` stays 3 and a deployed page reads the payload as before
until the consumer draws the block.

- **`mavo kpszsu`** reads the channel's public preview once and stores every
  summary it can read and every correction it refuses, keyed on the post and
  its text. When the channel outran the timer it walks back, at most five
  pages, and writes what it could not bridge as `skipped_before=<id>`.
  `--from-file` reads the harvested summaries into the same rows with no
  network, which is the backfill. Two units, `mavo-kpszsu.service` and its
  300 s timer, in `docs/DEPLOYMENT.md`.
- **`strike_tally`** carries the latest night: their downed total, their items
  with a count only where they gave one, and a launched total only when they
  published one or every launched item is numbered. **A night whose checks
  failed is published as their headline alone**, so no figure of ours goes
  out under their name. Absent before the first poll, `null` with no night,
  never an empty object. `mavo/strike.py`.
- **`strike_tallies`**, a recorded table added under D-036, so a 0.55 store
  opens and gains it; every row keeps the post verbatim and the version of the
  reader that read it.
- **`sources` gains `kpszsu`**, role `context`: a dead channel shows there and
  cannot make the page blind about Ukraine.
- **The gate.** `contract_check` drives the key through a store and two
  recordings; harness attack A15 (MT17) proves an empty launched list never
  totals zero and is killed by removing that condition; 27 tests in
  `tests/test_strike.py`.
- **F185**: the reader's seven misreadings of 2026-09-22 and the class behind
  them, a check that exists only where the source publishes a sum. **F186**:
  one threat number, MT15, named two threats; the all-clear control becomes
  MT16, and `tools/harness_mutation.py` now refuses a label that is not its
  attack's threat row.
- **T89** opened: the units, the backfill and the key read on the host.
- `docs/DEPLOYMENT.md` 1.53, `docs/WEBAPP.md` 3.14, `docs/MANUAL.md` 3.15,
  `docs/THREAT-MODEL.md` 2.7, `docs/METHODOLOGY.md` 2.69, `docs/DECISIONS.md`
  2.33, `docs/DATA-FLOW.md` 1.7; review in `docs/reviews/0.56.0.0.md` (D-021).

## 0.55.4.0 - 2026-09-22

**The reader for the strike tally, with the recordings that forced every rule
in it.** Part one of the feature: `mavo/sources/kpszsu.py` turns the Ukrainian
Air Force's morning summaries into figures, and nothing calls it yet. The
command, the store table and the `strike_tally` contract key are 0.56.0.0 under
D-056, so this release changes what the package *contains* and not what it
does: no unit, no timer, no schema move, nothing a reader of mavo.org.pl can
see.

- **`mavo/sources/kpszsu.py`, 74 tests on eighteen recordings.** Three summary
  shapes (prose, a list after `противник атакував:`, and a combined report
  recognised by its inventory rather than by its opening phrase); counts
  written as words; designations that carry digits and are not counts;
  parentheses that hold shares; the night's date and the source's own hour,
  stored as UTC. A count the summary does not give is unknown and never 0.
- **Reading the recordings by hand found four defects no corpus run could
  show**, because 86 of the 91 nights publish no launched total to check a
  reading against: three air-launched missiles read as three Banderols; an
  unnumbered ballistic missile dropped from the launched side; impacts without
  a numeral filtered out; a day tally's second sentence never read. Fixing them
  surfaced three more on the corpus: a `не досягла цілі` clause read as a
  downed item, `зенітними керованими ракетами С-400` read as air-launched, and
  a missing form of `one`. All seven are fixed and pinned.
- **Every check is observed firing**: ten one-figure changes to recordings,
  each required to raise its reason. A check never seen failing is not
  evidence.
- **`launched_sum` returns None for an empty list as well as for a list with an
  unknown count**, so no caller can derive a total from nothing.
- **The fixtures are recordings.** `tests/fixtures/kpszsu/` holds eighteen
  posts as raw HTML and as text, byte for byte as the preview served them, plus
  the 98 summary messages as one file. They carry trailing whitespace on
  purpose: applying a patch that touches them with `--whitespace=fix` edits the
  evidence.
- **`docs/DEPLOYMENT.md` 1.52**: the `Installed` row moves to 0.55.3.0, read on
  the host at the install of 2026-09-21, and the distance row with it.

## 0.55.3.0 - 2026-09-21

**The host was read in full, and the section describing it was dated to one
install and described two others.** `docs/DEPLOYMENT.md` said `Host state
measured: 2026-09-10`; its table's first row named the install of 0.55.2.0 and
thirteen rows under it described 0.53.4.0. The reading of 2026-09-21 replaces the table, meets the
install half of T85, and found one defect in the code that writes the
evidence.

- **F183. The RSO reader timed every attempt and wrote none of the times
  down.** `mavo rso` now passes the read's latency and the refusal's wait to
  `feed_attempts`, as `mavo airspace` always has. On the host 775 of 775 RSO
  rows read NULL beside 457 airspace rows that did not.
  `tests/test_cli.py::test_rso_times_every_attempt_it_logs`, red on the
  previous code.
- **F184. The host section was dated to one install and described two others.**
  Re-read whole; the 0.53.4.0 rows kept unchanged under a dated heading of
  their own; the deploy history gains 0.55.2.0, 0.54.8.0 and 0.54.2.0 and stops
  calling 0.53.4.0 current.
- **`docs/DEPLOYMENT.md` 1.51, with Appendix A: the whole host read once.** The
  package verified against the tag by content; twelve units with their spacing
  measured over forty hours; paths, permissions and eleven points of return
  (274 MB, 4.2 times the store they protect); the store table by table, growing
  9.3 MB a day since the install against 1.4 before, mostly RSO revisions; the
  contract; the run log at its ceiling; the journal's projected cap; and what
  the reading does not establish. The 0.55.0.0 install section quotes the two
  units the host runs in place of the plan.
- **The plan PAŻP publishes does carry `ACTIVATED`**, read hour by hour from
  this host's journal: 85 from Saturday evening until 06:00 UTC on Sunday, none
  on Sunday, 91 from mid-morning on Monday, and the site's own reader held the
  same plan in every hour the two overlapped. Recorded in Appendix A because it
  settles a question the consumer had open.
- **T85's install half met; T87 and T88 opened.** T87: the API collector and
  the delivery unit run with none of the confinement the other four carry.
  T88: whether the reading becomes a `mavo` subcommand, which D-038 requires of
  anything that opens the store.
- **`mavo/liveness.py`**: the RSO and PAŻP cadences are measured, not declared.
- **`docs/METHODOLOGY.md` 2.68**: F183 and F184.

## 0.55.2.5 - 2026-09-20

**The web-tier document described a map the reader stopped getting.**
`docs/WEBAPP.md` argued against a tile server as a design rule while the
default basemap has been tiled since 4.20.0.0, and said in the same file that
the deployed page makes no third-party request. Documents only; nothing under
`mavo/` moves but the version string.

- **F182. A privacy property this document kept after the page lost it.**
  Measured on the served page: one third-party address in the document,
  `maps.googleapis.com/maps/api/js`, with the Maps script fetching
  `fonts.googleapis.com` and `fonts.gstatic.com` itself. The consumer's
  `/privacy` had already corrected the same claim on the surface a reader sees.
- **`docs/WEBAPP.md` 3.13.** The map sections now say which of the two maps a
  reader gets and which one the geometry checks are evidence about; the
  deployment diagram carries the two Polish context sources the contract table
  three sections above it already counted; the airspace row records that the
  deployed pair is in the state that row warns against; and three claims in the
  present tense about another repository carry the date they were read.
- **Two open questions answered by measurement rather than by argument.**
  English shipped, so only the Ukrainian half of the language question is open.
  A reload of `/pl` finished in 908 ms over 89 requests and 90.4 kB with a warm
  cache, which retires the desktop half of the weight question and leaves the
  phone on one bar where it was.
- **One gap named without a check proposed for it.** The contract's own reader
  in the gate stops before the four newest keys, which are asserted in
  `tests/test_poland.py` instead. Closing the link would duplicate those tests
  and buy a citation rather than a behaviour, so the document says so and
  nothing is built.
- **`docs/DEPLOYMENT.md` 1.50.** The `main` row and the release distance follow
  the version. The host still runs 0.55.2.0 and nothing here was read from it.

## 0.55.2.4 - 2026-09-20

**The Polish brief was a translation and read like one.** `docs/BRIEF-PL.md`
declares itself the original edition, with the English one written after it,
while its own prose carried English idiom in Polish words: a defect register
called a `log defektów`, a coverage floor called a `podłoga`, two feeds drawing
from `tej samej góry strumienia`, and a page read `przeciwko kanałowi`. Its
header block was in English, under a note, written in English, stating that the
readers are Polish. This is the repair FEED-SPEC took at 0.55.2.1, applied to
the document an outside reader opens first. Documents only; nothing under
`mavo/` moves but the version string.

- **`docs/BRIEF-PL.md` 2.25, written from the English content rather than
  edited.** The previous text was read once to see what not to repeat and then
  set aside; none of its sentences survives. Terminology follows the canon the
  FEED-SPEC rewrite settled: `kanał` rather than `feed`, `rejestr błędów`
  rather than `log defektów`, `dane RSO` rather than `strumień RSO`, `czujka`
  for the channel's standing role, and no `przypiąć` anywhere, which that canon
  lists as a calque. The Ukrainian administrative unit is `rejon` throughout;
  the file used to open by calling it a `powiat` and name it a `rejon` four
  lines later.
- **The header block is Polish.** `Document:` stays in English because
  `tools/docs_audit.py` reads that literal key; everything after it is Polish,
  including the note about who the readers are.
- **Quotation marks and dashes follow Polish typography.** The file closed
  thirteen quotations with an ASCII double quote and carried no en-dash. It now
  closes them properly and uses an en-dash where a dash is a dash, which is what
  the rewritten `docs/FEED-SPEC-PL.md` already does.
- **`docs/BRIEF.md` is untouched, deliberately.** Its register suits its
  audience, and flattening it would remove the thing that makes a reader believe
  it. The two editions therefore carry different version numbers for the first
  time, which is what a per-file version is for.
- **What the gate held, and what it did not.** `tools/brief_check.py` compares
  the two editions figure by figure and date by date, and reported no difference
  on the first run against the new text. That is the whole of what it can say:
  it reads no prose, and nothing in the gate knows whether either edition reads
  like the language it is written in.
- **`docs/DEPLOYMENT.md` 1.49.** The `main` row and the release distance follow
  the version. The host still runs 0.55.2.0 and nothing here was read from it.

## 0.55.2.3 - 2026-09-20

**Both briefs said two things the rest of the repository had stopped saying.**
A review of `docs/WEBAPP.md`, `docs/BRIEF.md` and `docs/BRIEF-PL.md` against
the tree found a provenance line five releases behind its own figures, and a
stop condition contradicted by the package shipped beside it. Documents only;
nothing under `mavo/` moves but the version string.

- **F180. A provenance line outlived the figures it vouched for.** The briefs
  read `Measured: 2026-08-31, against STATUS.json at 0.50.0.0` while every
  pinned figure in them matched the pins at 0.55.2.0. The check written after
  F140 recomputes those figures on every run and reads nothing that says where
  they came from, so the header now names that comparison instead of a date.
- **F181. The brief answered a question the project had re-answered.** "What
  would make the author stop" reported that no Polish machine-readable stream
  had been found, while `docs/FEED-SPEC.md` section 2 carries the RSO data as
  publicly readable, `TODO.md` T8a carries the same row as measured, and this
  package has composed `pl_warnings` from it since 0.55.0.0. The paragraph now
  separates the catalogue result, which is unchanged, from the RSO data, and
  states the stop condition as a feed carrying the properties in section 3
  rather than a feed of any kind.
- **`docs/BRIEF.md` and `docs/BRIEF-PL.md` 2.24.** "Where it actually is" also
  names the three reader-visible layers added since August. One reader-facing
  string carried two names in both editions and is now `typ nieznany` in both
  places. The sentence claiming the list of unmeasured work is longer than the
  list of measured work now says it used to be: `tools/todo_index.py` counts
  43 of 84 closed.
- **`docs/DEPLOYMENT.md` 1.48.** The `main` row and the `Behind by` row follow
  the version, which is what `check_the_host_version_row_matches_the_pin` and
  `check_the_host_release_distance_is_counted` are for. The host still runs
  0.55.2.0 and nothing here was read from it; the distance moves from two to
  three because a release was added, not because a machine changed.
- **`docs/METHODOLOGY.md` 2.66.** The two entries above, each with its class
  and reopen condition. Neither proposes a check, because the honest one is a
  person re-reading the file, which is what `tools/brief_check.py` has said
  about this class since it was written.

## 0.55.2.2 - 2026-09-20

**The host row re-read from the machine, one release after the install it
missed.** 0.55.2.1 shipped with `docs/DEPLOYMENT.md` naming 0.54.8.0 as
installed while the host had run 0.55.2.0 since 2026-09-19, and said so in its
own entry. This is the reading. No code path changes; nothing under `mavo/`
moves but the version string.

- **`docs/DEPLOYMENT.md` 1.47.** `/opt/mavo/venv/bin/mavo --version` printed
  `mavo 0.55.2.0` and the installed package's RECORD file was last written
  2026-09-19 18:36:05 UTC, both read from the operator's terminal on
  2026-09-20. The release distance drops from five to two.
- **Not a numbered defect, and the distinction is the point.** F170 records a
  row that named the wrong version for seven releases with nothing in the tree
  saying so. This row was wrong for one release and that release stated it,
  which is a debt rather than a drift.
- **`Host state measured` stays 2026-09-10**, because one row was re-read and
  the section is the whole host. The unit inventory, the timers and the paths
  below it have not been read since, and the install they describe happened
  after. The freshness check allows fourteen days, so a full reading is due
  before any release dated later than 2026-09-24.

## 0.55.2.1 - 2026-09-20

**Both editions of FEED-SPEC rewritten, and the Polish one written as
Polish.** F152 records a parity gate that proved the two editions were one
document and could not see that one of them was not written in its own
language. It was repaired twice by passes over the existing text and the
edition still read as a translation, because a translation repaired sentence
by sentence stays one. This release replaces it. No code path changes; nothing
under `mavo/` moves but the version string.

- **`docs/FEED-SPEC-PL.md` carries no sentence from the 3.0 translation.**
  Written section by section from the English content rather than edited, in
  four parts on one branch. The words the earlier editions used for a
  consumer, a publisher and a feed are gone, and three terms were taken from
  the properties that coined them rather than from a glossary.
- **Tone aligned in `docs/FEED-SPEC.md`** over the same ranges, twenty-six
  recorded substitutions in parts two to four, each replacing a sentence that
  scores a point with one that states a fact. No figure, code span, identifier
  or paragraph boundary moved, which is what let the parity check pass
  unchanged from the first part to the last.
- **Three headings renamed and their contents anchors with them.** Nothing in
  the gate compares a heading with the anchor that points at it, and an
  unrepaired anchor is a link that goes nowhere without saying so.
- **One 87-column line and one mid-paragraph hard break repaired in the
  English edition**, both older than this work. No check in the gate measures
  the width of a line.
- FEED-SPEC 3.5 in both editions. `docs/DEPLOYMENT.md` 1.46 counts the host
  one release further behind; the host claim itself is unmeasured since
  2026-09-10 and its `Installed` row is the next thing to re-read.

## 0.55.2.0 - 2026-09-19

**The review of 0.55.0.1, repaired, and the Polish channels installable.** Two
defects held every release from 0.55.0.0: a document from the feed that is
not its list read as a calm list (F173), and a context feed's body could stop
`state.json`, the Ukrainian picture with it (F174). Both close here, with five
more from the same review.

- **F173, closed.** Any root but the feed's `newses` is a refusal, exit 3, and
  `pl_warnings` reads `null` an hour later instead of `[]`.
- **F174, closed.** Coordinates are checked for GeoJSON depth and finite
  positions where they are read, and every Polish block is serialised strictly
  inside the guard, so an unwritable value publishes the Polish keys `null`
  and the Ukrainian picture beside them. The guard as reviewed covered two
  blocks; `pl_all_clear`, added by D-055, is the third and is inside it.
- **F175.** A UUP body nested beyond the reader's depth ended `mavo airspace`
  in a traceback with no attempt row; it is a counted refusal.
- **F176.** The read row was written before the rows and the list it vouches
  for, so a failed write left a fresh `read_at` over the previous plan; it is
  written last, and a failed run leaves none.
- **F177.** An end stamped in an hour the clock change doubles or skips never
  ended; it ends at the later of its two readings (D-053 amended).
- **F178.** "To nie są ćwiczenia" kept a threat off the map, because the drill
  word excluded wherever it stood; a negated drill word is set aside, and no
  other exclusion changes.
- **F179.** `mavo/sources/pansa.py` still cited a module that has never
  existed, in the two places F171's repair missed.

## 0.55.1.0 - 2026-09-19

**An all-clear ends the alert it names (D-055), and F169 closes on the recorded
bytes of the pair.** On 2026-09-16 "Alert RCB" at 07:05 and its "ALERT RCB-
ODWOŁANIE ZAGROŻENIA" at 07:36 both ran to 23:59 and both matched `powietrzn`,
so the consumer painted the voivodeship as under alert until midnight, about
sixteen hours after the publisher had cleared it, and 0.55.0.0, which ported
the rule, would have done the same. 0.55.x stays held (F173, F174).

- **F169, closed.** `classify` tells a threat from an all-clear, and an
  all-clear ends every earlier threat on each voivodeship it names, on those
  only. `pl_warnings` carries what still stands, so a consumer that paints
  every row paints the right colour with no release of its own; `pl_all_clear`,
  new, carries each clearance with the ids it ended. Tested on the unpaged
  `ogolne` body the operator recorded that day, now
  `tests/fixtures/rso_ogolne_2026-09-16.xml` with its digest pinned: from 07:36
  to 23:59 nothing is painted and `lubelskie` is cleared. The pair names one
  voivodeship, so the rule for clearing part of an area rests on no recorded
  row; T86 owes the week's reading.
- **F172.** The feed writes the lead into the content: 4 of the 40 recorded
  records open the content with it and a fifth carries it after a header, and
  0.55.0.0 printed each of those leads twice. A lead the content already
  carries is dropped.
- **Every row names its voivodeship twice.** `slug`, new, is the publisher's
  slug and the key the pairing uses; `voivodeship` stays the name a reader is
  shown, because in the recorded body four of the eleven names differ from
  their slugs (`śląskie`, `slaskie`).
- **F173 and F174, open**, from the review of 0.55.0.1: a well-formed document
  that is not the feed's list is published as a calm list, and an airspace
  body the writer cannot encode stops `state.json` for the Ukrainian picture as
  well. They hold the install in place of F169 (`docs/DEPLOYMENT.md`).

## 0.55.0.1 - 2026-09-18

**Documents brought level with the tree, and three defects recorded, one of
them in code that ships.** No code path changes; the edits under `mavo/` are
docstrings and one schema comment.

- **F169, open.** An RCB all-clear is a communique of its own that names no
  alert, and on the pair read 2026-09-16 both it and the alert carried
  `valid_to` 23:59. `mavo/poland.py` ends a communique only at `valid_to` and
  reads the all-clear as a communique about the air, so 0.55.0.0 keeps the
  voivodeships an all-clear names under threat until then. Not repaired here;
  `docs/DEPLOYMENT.md` holds the 0.55.0.0 install until a release does.
- **F170.** `docs/DEPLOYMENT.md` named 0.54.2.0 as installed for seven
  releases; the host has run 0.54.8.0 since 2026-09-10 09:53 UTC, read
  2026-09-18.
- **F171.** D-033 and D-034 were cited for the RSO rendering surface and for
  keeping every category, and the log issued both numbers to other decisions;
  `mavo/sources/pansa.py` also named a module that has never existed.
  Repointed to where the rule is written, which is not the decision log.
- **FEED-SPEC 3.3**, both editions. Property twenty, from the pair above; half
  of one of section 2's open questions answered, for the XML pages; property
  fifteen gains the cost of classifying by words; section 10.3 said five of
  its rows say nothing, and eight do.
- **MECHANISMS 2.4** gains four mechanisms that 0.53.0.0 to 0.55.0.0 shipped
  without an entry: a pipe's state from its attempts, a list per address when
  it changes, four states per Polish key, and classification by words.
- **README.** The layout lists the modules, commands, gate tools and documents
  the tree has, and the source table names RSO and the airspace plan where it
  said no Polish feed had been found. `report.to_contract` said schema v1. Both briefs carry the new defect count.

## 0.55.0.0 - 2026-09-16

**The Polish channels move here from the consumer, and so does the decision
about which communique is about the air.** D-053, on the operator's decisions
of 2026-09-16: the seven-day scrubber repaints the airspace as well as the
alerts, and the air-threat classification belongs to the producer. RSO and the
PAŻP updated airspace use plan are read on timers, recorded, and composed into
`pl_warnings` and `pl_airspace` in `state.json`. The consumer's server stands
its own reading down on the presence of each key, so the handover needs no
consumer release; pointing its `/airspace.json` at the new outlines and
removing its two readers is the consumer's next one.

- **`mavo airspace`**, new, and `mavo/sources/pansa.py`, its adapter. The
  parser is `mavosite/airspace.py` at 4.76.0.0 with the drawing rules taken
  out: this module records everything the plan says, and `mavo/poland.py`
  decides what is drawn (D-034 applied to a second Polish feed). A structure is
  stored once per distinct content and its outline once per distinct shape. A
  reservation whose stamps carry no offset is refused and counted on the
  attempt row as `reservations_refused=N`, where the consumer dropped it
  silently.
- **`mavo rso` records what each address served** (D-054). `communiques` holds
  when a row was first seen and nothing about when the feed stopped serving it,
  so a communique with no end, composed from the store, would have stayed on
  the map for ever. `feed_snapshots` holds the ordered list a read served,
  written only when it differs from the newest list for the same address, so a
  plan that goes A, B and back to A is three rows. Three recorded tables in
  all, created on first open and announced once by whichever command opens the
  store first.
- **`mavo/poland.py`** composes both keys per cycle under `--watch`. Absent
  until a feed has been polled once, so one timer hands over one layer; `null`
  when polled and unreadable; a list or object otherwise. A failure composing
  them publishes both `null` and prints `[POLAND-FAILED]`, and the Ukrainian
  picture is published regardless. `pl_airspace` carries `features`, so the
  text and the outlines come from one reading.
- **Three differences from the consumer, chosen and named in the module.** The
  communique scope is `ogolne` read unpaged, not its first page. A stamp inside
  the doubled autumn hour is passed through as the feed's text and is not an
  end, where the consumer gave it the summer offset and could end a warning an
  hour early. A communique list older than an hour is `null`, where the
  consumer kept its last list for ever in a payload with no field for age.
- **F168, found by reading the install plan against the code it described.**
  Five of the seven commands that open a store created tables without a line,
  `mavo report` among them, so the `[STORE-MIGRATED]` discriminator the plan
  rested on appeared only if a collector's timer fired before the report
  service was restarted. Reproduced, then repaired: the sentences live in
  `mavo.store.migration_lines`, every opener prints them, and
  `check_every_store_opener_announces_migrations` fails the build on one that
  does not - red against the uploaded 0.54.8.0 tree with five names.
- **A second pass over this release's own prose, before it was tagged.** Three
  figures had been written as measured and were not: a daily volume in the
  wrong unit, copied from the consumer; a span no intermediate revision had
  been read for; a population claim resting on three rows. Each is corrected
  where it stands, with the arithmetic, the unread span or the count beside
  it, and the review carries them as R11 to R13. The cost of carrying outlines
  in `state.json`, asserted from consistency in the first draft, was measured
  in the second: no browser fetches the file, so it costs the internal push
  (D-053).
- **F167.** `docs/DEPLOYMENT.md` section 2 ended *Nothing else* beside a table
  that did not list the primary source, nor the RSO host. Closed by
  `check_every_source_host_is_in_the_egress_inventory`, which named both
  against the unrepaired table, and a third, `airspace.pansa.pl`, which is this
  release.
- **`sources` counts four pipes.** `rso` and `pansa` join with role `context`,
  which enters neither primary count. Their cadences are declared for the units
  the install writes and are not yet read from the host; T85 owes the reading,
  together with the snapshot table's growth per day and the size of
  `state.json` once outlines ride in it.
- **What proves the port.** The consumer's tests for both modules, ported with
  its expected values; and the outlines compared against the GeoJSON file the
  consumer committed as its own module's output for the same fixture and
  moment, an assertion nobody in this repository wrote. Twelve mutations of the
  new controls were run by hand in the session: one survived, a freshness test
  that did not narrow the read to the map's address, and the test was tightened
  until all twelve were killed. They are not registered in
  `tools/harness_mutation.py`, whose `MT` numbering still collides with the
  threat model's.
- **What this does not do.** No history reaches a reader: how the scrubber gets
  it is its own open question (D-054). No retention is set for the new tables.
  The CAP channel is not read; its credentials are bound to this host, which is
  one of the three reasons for the move and none of its work.

## 0.54.8.0 - 2026-09-10

**The absence query, run across every tracked document rather than three.**
F166. Sixty lines matched; the changelog and the defect register were set
aside as records of past states by design; thirty-four resolved against the
tree, and three were wrong.

- **`README.md` indexed `docs/OBSERVABILITY.md` as "Plan, not built".** The
  document says *partly built*, `mavo/obs.py` is the sink, the publishing loop
  constructs it and announces `run-log=<path>`, and the host has been writing
  `run.jsonl` since 0.32.7.0. T23 closed twenty-two releases ago; the index row
  was two steps behind the document it indexes.
- **`docs/ARCHITECTURE.md` carried two false links in one bullet.** *No
  scheduler. Continuous collection is a cron entry the operator writes* - it is
  five systemd units and timers (D-031). And *a prerequisite for the
  skipped-message counter to be a measurement rather than `unknown`* - F123
  made it a measurement across processes with nothing resident. The second is
  the worse one: an absent daemon was made the **reason** a counter cannot
  work, so a reader inherits a wrong dependency and not just a wrong fact. It
  is F164's sentence in a second document, which is how an absence claim
  spreads - copied as background rather than checked as a claim.
- **`TODO.md` said `mavo/sources/rso.py` has "no caller".** `mavo/cli.py`
  imports `poll_once as rso_poll_once` and `mavo rso` is documented BUILT. The
  rest of that list is true and the entry now says which part.
- **Thirty-one resolved correctly, and that is the more useful result.**
  `deploy/` genuinely does not exist; `mavo/errors.py` defines no warning type;
  `tests/test_sprint10.py` exists and its notifier does not; the API latency
  row is absent for the reason `docs/CHANNEL.md` gives.
- **`ENGINEERING.md` 1.4** carries the query as a standing rule. Every check
  here resolves a claim of *presence*, so a sentence saying a thing is missing
  passes everything - the asymmetry is structural, and the answer is a cheap
  recurring query rather than another checker.

## 0.54.7.0 - 2026-09-10

**Fourth read-back, aimed at the three documents nobody had touched this
session: FOUNDATIONS, MECHANISMS, ARCHITECTURE.** The productive query turned
out to be the opposite of the previous rounds': not *what does this claim
exists*, but *what does this claim is absent*.

- **F164: `docs/MECHANISMS.md` said two of its own mechanisms were unbuilt.**
  The area-resolution section ended *Guarded by: nothing yet. The tag parse is
  not implemented* - while `mavo/areas.py` opens with *Area resolution by the
  channel's own hashtags*, `docs/ARCHITECTURE.md` records it running since S7,
  and MT14 cites a control over it by test name. The skipped-message section
  said the count *becomes a measurement under `mavo watch`, which does not
  exist* - while F123 made it a measurement across processes and
  `docs/DEPLOYMENT.md` records the production reading that closed F123.
  A section that understates what exists fails nothing: every gate check here
  passes on a sentence saying a thing is absent.
- **F165: F157's own entry named a check that exists.** It said
  `tools/manual_audit.py` "does not read option tables".
  `check_every_option_documented` does exactly that. The check is
  *directional* - parser to manual - and the manual agreed with the parser
  because both were missing `--source`. The claim was written without opening
  the module, in the release whose subject was reading rather than recalling,
  and it lived in the *why nothing caught it* paragraph, which is where each of
  the four read-backs has now found this same habit.
- **The unwalked edge is now walked.**
  `lint_domain.check_a_delegating_subcommand_mirrors_its_module` reads the
  delegating pairs out of `mavo/cli.py`'s own imports - no hand-maintained
  list, because a list is what rots while the check reports green - reads each
  module's `add_argument` literals, and fails on a flag the subcommand cannot
  accept. One direction only: a subcommand may add an option its module lacks.
  Verified red by stripping `--source` from the subparser, which is the state
  0.54.0.0 shipped.
- Checked and clean: every `mavo/`, `tools/`, `tests/` and `data/` path cited
  across the three documents resolves; MT5 is a retired row rather than a gap;
  the 16.56% "upper bound" in MECHANISMS is one, since excluding colliding
  stems can only lower it.

## 0.54.6.0 - 2026-09-10

**A third read-back, aimed at the pattern the second one named. Two of the
three findings are inside the two releases that fixed the first two.**

- **F162: the lock made "the kernel's problem" at 0.54.4.0 could still be held
  twice.** `release()` kept unlinking the lock file, which the pid design had
  needed and `flock` cannot survive: `flock` binds to an inode, not a path. A
  second process that opens the path before the unlink ends up holding a lock
  on an inode with no name, and a third that opens afterwards creates a new
  inode and locks that. Demonstrated deterministically `[measured]`, not raced
  for. `release()` now unlocks, closes, and leaves the file, which blocks
  nobody because the file is not the lock.
- **The regression that had to change is the tell.**
  `test_backfill_releases_the_lock_when_it_finishes` required the file to be
  gone, on reasoning that was correct while the file *was* the lock - so a
  test written against the mechanism was holding the defect in place. Second
  time in three releases in this one module, and the first was 0.54.4.0
  rewriting its neighbour for the same reason.
- **F163: a bound on a median was written as a bound on every message.**
  *Everything upstream takes at most 18.7 s* became *the median upstream delay
  is at most 18.7 s*, which is what the arithmetic gives. The p99 in the same
  row is 195.7 s and no statement about the tail follows; the argument also
  needs the negative-lag count to be zero, which it is and which is now part
  of the claim rather than beside it. Written in the release that corrected
  the previous version of that same figure.
- **MT12 now says it is modelled rather than observed.** Every production
  reading of the skipped counter is `0` or `unknown`; no overflow has ever
  been measured. The burst counts that look larger than a page are events
  rather than messages, because one message names several areas (T37). The row
  stands on arithmetic, which is a good reason to keep it and a fact it should
  have carried.

## 0.54.5.0 - 2026-09-10

**A second read-back, on the two releases before it: where did a thesis become
a premise. Four places, all in prose, none catchable by the gate.** F161.

- **`median - interval/2` was called an upper bound and is an estimate.** It
  equals the upstream delay exactly when that delay is constant and our wait is
  uniform across the interval, and it reads *below* the truth if posts arrive
  shortly before a poll - the one direction a bound may not go, and neither
  condition is measured. The instrument now prints two figures with two labels:
  **at most 18.7 s `[measured]`**, because our own wait is never negative, and
  **estimated 2.2 s `[wniosek]`**. Section 8a, the backlog and the 0.54.3.0
  entry all led with the 2.2, so the release's headline was one word stronger
  than its evidence.
- **"Every latency argument in this repository now rests on a measured term"
  is withdrawn.** The measured term is under arguments about the *channel*,
  which is the watchman. The primary source since D-040 is the API and its
  latency has never been taken - as `docs/CHANNEL.md` says two sections below
  the sentence that claimed otherwise.
- **MT15 now carries its precondition.** The row asserted that two runs against
  one directory double the request rate, as a present state. MAVO runs zero
  containers (`docs/DEPLOYMENT.md` section 8), and within one namespace the old
  check worked - a live holder was found alive and the second run refused. The
  hole was real and reachable only across namespaces, so the exposure on the
  deployment that exists was nil. The row also now says the reproduction was
  two pid namespaces, not two containers on a mounted volume, which has still
  never been run.
- **Section 8a said the collector "had already read the page carrying" the
  sixteen backfilled messages.** Nothing establishes that: the attempt log
  begins ten hours after those messages were published, which the same release
  had just logged as F159. The answer was in the deploy table and went unread -
  `2026-08-31 06:22:53` is the first post-install poll under 0.48.0.0, the
  per-kind repair, so a reclassification is now the reading rather than an open
  question.
- **F159's stated cause is labelled rather than asserted.** That
  `feed_attempts` starts late "because the table arrived with a later release"
  is `[wniosek]`, from the changelog dating it to 0.40.0.0 and the deploy table
  recording installs from 2026-08-29.

## 0.54.4.0 - 2026-09-10

**T26: the pid-namespace hole in `DirectoryLock` was reproduced, and then the
lock stopped being a number in a file.**

- **Reproduced 2026-09-10, after eleven releases as `[inference,
  unreproduced]`.** Holder at pid 483 in the host namespace; a second process
  under `unshare --pid --fork` against the same directory found no pid 483,
  classified the lock as stale and took it `[measured]`. Two runs against one
  output directory double the request rate against a service whose tolerance
  this project measured over a single burst of twenty.
- **The exclusion is now `flock` on a descriptor against the inode.** Two
  containers on one mounted volume contend in the kernel and no pid is
  consulted. The stale-lock rule is retired rather than repaired - a killed
  process drops its descriptor, so a lock is never stale and never needs a
  takeover heuristic, and that heuristic was the hole. The pid is still written
  as a label, because `DirectoryBusy` naming a number an operator can look up
  is worth a line.
- **The narrow repair was declined.** Framed as *pids are per namespace*, the
  fix is a namespace id beside the pid, and ownership stays a comparison of
  values the contending party could have written. F160 states the wider defect.
- **Five regressions, and the load-bearing one needs no containers**: hold a
  live lock, overwrite the file with a dead pid, require the refusal to stand.
  Red against every implementation before this one, and portable to a laptop
  where `unshare` does not exist. The literal namespace reproduction sits
  beside it and skips where it cannot run. One test fails if `os.kill` returns
  to the module.
- **MT15** in `docs/THREAT-MODEL.md`, earned by observation rather than by
  reasoning, which is what the previous revision of `docs/DEPLOYMENT.md`
  section 9 said it would take. That section now records the measurement and
  the limits of `flock` - NFS, and bind mounts of different inodes.
- Noticed and not fixed: `MT` numbers both a threat-model row and a harness
  mutation, in two independent sequences that now both reach 15. F31's shape,
  and it gets its own entry rather than a footnote here.

## 0.54.3.0 - 2026-09-10

**T40 is closed with a measurement. Section 8a of `docs/CHANNEL.md` has a row
in it for the first time since the question was asked.**

- **The channel's post-to-receipt lag, read on `vm-mavo`**: 19,475
  observations over 26.53 days, **median 18.7 s, p90 34.7 s, p99 195.7 s**
  `[measured 2026-09-10]`. A 33.0 s cadence contributes a uniform 0 to 33 s of
  that, so the upper bound on everything upstream of this collector is
  **2.2 s** `[wniosek]`. Every latency argument in this repository rested on an
  unmeasured term until this release; the term is now measured, and it is
  small.
- **Three caveats ship with the row rather than after it.** The maximum of
  179,591.7 s is sixteen rows sharing one `ts_ingest` two days after the
  collector had already read the page carrying them, with `last_id` unmoved
  across that read and the six around it - not a latency, and what changed that
  morning is `[nieustalone]`. Without them: n=17,539, median 18.7 s unchanged,
  p90 34.7 s unchanged, max 3,179.6 s. The window opens before D-027, so the
  first day and a half is a ~141 s cadence mixed in. And **there is no row for
  the API**: `ts_source` there is an alert's declared start, a standing alarm
  from April reads as a 137-day "lag", and nothing in the store separates
  inheritance from detection - `ts_source_origin` is absent on all 8,275 API
  rows. The instrument's `constructed_stamps` already holds out the 4,095
  all-clear rows whose source time is the observation itself.
- **T77 closed on a third answer (D-052).** Its two branches were both wrong:
  excluding version-shaped tokens by shape swallows genuine two-decimal
  measurements, and counting them deliberately is what raised two ceilings at
  0.39.1.0 for reasons the module is not about. Interpreters are excluded by an
  explicit list, document versions and section numbers by context, four-part
  versions by shape. The cost of a list is paid by
  `test_the_exclusion_covers_every_interpreter_the_matrix_names`, which reads
  the CI matrix and fails when an interpreter runs there and is not named.
- **F159: `feed_attempts` begins 2026-08-29 14:39:05, eighteen days after
  collection began**, and no document said so. Three claims were read out of
  the empty region in one session, all by the assistant: that the S9 window's
  7,850 attempts were impossible (they are journald's, as the line above the
  table states); that the collector never stopped, because a gap scan found
  nothing (it found nothing because the table does not reach the period); and
  that the cadence fell to ~85 s on 2026-08-29 (the day is partial in the
  table; the measured cadence is median 33.0 s). All three are withdrawn.
  **S9's evidence is unaffected.** The boundary is now a row in
  `docs/DEPLOYMENT.md`.
- Two ceilings rose in `tools/precision_lint.py` with reasons: `docs/CHANNEL.md`
  19 to 22, for the instrument's own window spans, and `docs/DECISIONS.md` 32
  to 36, because a decision about the figure counter cannot state its rule
  without quoting the tokens the rule turns on.

## 0.54.2.0 - 2026-09-10

**A read-back of the two previous releases, requested by the operator: where
was an assumption written as a fact.** Five figures, one command that did not
run, one crash on a row it could not parse, and three documents describing a
project that had moved.

- **F157: `mavo latency --source` was documented and not wired.** The option
  reached the instrument's parser at 0.54.0.0 and never reached the
  subcommand's, and `_cmd_latency` did not forward it. `TODO.md` T40 and
  `docs/CHANNEL.md` 8a both printed the exact command for the one outstanding
  measurement of the sprint just closed, and that command exited 2 with
  `unrecognized arguments` `[measured]`. The instrument carried twenty-four
  regressions and every one called `main` directly, so the defect lived in the
  seam between two parsers describing one command. The new regression
  drives `mavo.cli.main`; the manual's option table gains the row it lacked.
- **F158: five figures written from memory, in the pair of releases whose
  subject was checking what cannot be verified.** "Twenty-three releases late"
  was 26; "twenty-four releases" was 60; "twenty-nine releases" is a bound of
  at least 74 with no upper bound recorded anywhere; "eight names across
  thirty-one documents" was six names in the residue, nine in the first draft's
  output, across 20 documents. Each was one command away. All five are
  corrected with the count's source named beside it, and `ENGINEERING.md` 1.3
  gains the standing rule: a span, a count or an ordinal is a measurement and
  gets counted, not recalled.
- **T37's landing release is not recorded anywhere and the entry now says so.**
  `classify_message`, `AreaRole` and `CONTINUATION` appear in no changelog entry
  before 0.54.0.0's own. The 0.25.0.0 entry describes the loss in the past
  tense, which is the measurable bound; `mavo/schema.py` says 0.12.0.0 and the
  `AreaRole` docstring says sprint 8, and both are comments rather than release
  records. 0.54.0.0 asserted sprint 8 as fact.
- **An unreadable timestamp no longer takes the whole reading down.**
  `datetime.fromisoformat` was called without a guard - inherited from the
  version in `tools/` and not noticed when `_read_lags` was rewritten - so one
  corrupt row raised `ValueError` and the instrument reported nothing about the
  rows it could read. Counted as `unparsed` now, which is what the docstring
  already claimed happened.
- **`docs/CHANNEL.md` 8a retracted an overstatement of its own.** It said the
  instrument's placement was "the whole reason" the table is empty. The README
  gives a different reason - a distribution taken and withheld over an
  unattributed term in the tail - and no median, p90, p99 or maximum exists
  anywhere in this tree. Which account is right is `[nieustalone]` and is now
  written as such. The claim that collection ran *continuously* from 2026-08-11
  is withdrawn too: `docs/DEPLOYMENT.md` records three stretches of an hour or
  more with nothing in the store, only one provably an outage.
- **`TODO.md` said the host was current.** It was, on 2026-08-21, at 0.36.0.1.
  `docs/DEPLOYMENT.md` records 0.53.4.0 installed 2026-09-09 with four releases
  outstanding. Corrected in place rather than deleted, because a narrative that
  quietly re-dates itself is F140.
- **`docs/WEBAPP.md`** now says T47 is the consumer's entry and what the
  producer already holds in its gate. **`tests/lint_domain.py`** matched
  `mavo.store` by prefix, so a hypothetical `mavo.storefront` would have been
  called a store reader.

## 0.54.1.0 - 2026-09-10

**T22 closed: a document can no longer cite a symbol the tree does not have.**

- `check_cited_identifiers_exist` in `tools/docs_audit.py` reads three shapes
  out of `docs/*.md` and the README - a call written `name()`, a
  module-qualified `mavo.x.y`, and a constant in capitals carrying an
  underscore - and resolves each against every name bound under `mavo/`,
  `tools/` and `tests/`, read from the syntax tree rather than by grep. Closes
  **F55**, where `docs/COMPUTATION.md` cited a constant that did not exist, in
  the document whose subject is that figures come from measurement rather than
  from memory. Verified red on scratch copies citing a fabricated call, a
  fabricated constant and a fabricated module path.
- **The pattern is narrow and the width was measured, not guessed.** Across
  twenty documents - 19 under `docs/` plus the README - these three shapes
  flagged nine names in the check's first working draft. Three were defects in
  the checker and were repaired rather than listed: two Python builtins, and
  one name bound by `import ... as`, which binds a name without defining one.
  The remaining six sit in `CITED_BUT_NOT_OURS` with
  a written reason each - Android's constants, the consumer's `SLUG_ALIASES`,
  the provider's networking vocabulary, the project's own hostname, and F55's
  own removed constant, because a register of defects that cannot name what is
  gone is a register of the present only. A test fails on an entry whose reason
  is missing or perfunctory: an allow-list is where a check goes to die.
- Eleven regressions, and four of them are the quiet directions - a builtin, an
  environment variable, an alias-bound name and an allow-listed name - because
  a check that fires on those would be switched off within a release.

## 0.54.0.0 - 2026-09-10

**Sprint S9 is closed, on an amended criterion, with the amendment recorded.
The instrument its last clause depended on turned out not to be one.**

- **D-051: S9 closes with two of D-032's three clauses met and the third
  withdrawn.** The window closed clean on 2026-08-20 - zero restarts against
  the two permitted, 7,850 attempts at 33.0 s, continuity measured. The
  latency row in `docs/CHANNEL.md` 8a is **not** written and 8a stays empty:
  the clause was drafted while the Telegram channel was the source, and since
  2026-08-30 it is the watchman. Filling the row to close the sprint is the
  act the plan exists to prevent, so it is withdrawn the way S8 withdrew its
  hand-checked sample. What that costs - every claim about how late the
  picture is remains unmeasured - is stated in the decision, in `docs/MVP.md`
  and in the README rather than absorbed.
- **T84: D-038 applied to its class, twenty-six releases after it was
  adopted at 0.43.0.0** (counted from the changelog at 0.54.2.0; this entry
  first said twenty-three, from memory - F158). `latency.py` reads the store
  and stayed in `tools/`, which the wheel does not install, so T40's
  instrument had never been runnable where its input lives. It ships as `mavo latency`, `tools/latency.py` is a
  forwarding shim, and `lint_domain.check_no_tool_reads_the_store` now
  enumerates the modules under `tools/` that open the store and fails on any
  that remain - read from the syntax tree, so a comment naming `EventStore`
  is not an instrument and the two shims are not either, which is why the
  check carries no exemption list. Verified red against `tools/latency.py` as
  it stood at 0.53.5.1.
- **F154, found by the first run of the moved instrument against a store the
  package writes.** It read `events` and `kinds`; `mavo/store.py` creates
  `events` and `kind_events` and has never created a `kinds`. The miss sat
  under `except sqlite3.OperationalError: continue` labelled as backwards
  compatibility, so a whole stream was skipped in silence: **nine
  observations measured where there were eighteen.** Eleven regressions could
  not see it because the fixture created the table the module named rather
  than the one the schema holds. `test_the_schema_here_is_the_stores_schema`
  now builds a real `EventStore` and asserts the instrument's table tuple
  against it; an absent table is returned and printed rather than swallowed.
- **F155: the same instrument pooled two feeds that measure different
  quantities.** The store holds the channel era and the API era. A post
  timestamp against receipt and an alert's declared start against the snapshot
  that first listed it are not one distribution, and API all-clear rows carry
  `ts_source = ts_ingest` by construction, which put a spike of zeroes under
  every percentile. Distributions are now reported per `source_id` and never
  pooled, `--source` selects one, and constructed stamps are counted and held
  out rather than entered as measured zeroes. Same shape as the source
  blindness `compose()` carried until 0.53.0.0, one layer out.
- **T37 closed, and it was met in sprint 8.** `classify_message`,
  `AreaRole.CONTINUATION`, the end-to-end regression and MT15 have all been
  in the tree since then; two rows of `docs/DATA-FLOW.md` went on calling both
  losses *currently invisible* for at least seventy-four releases and the
  backlog kept
  the task `ready` beside them. **F156**, the fourth instance of F118: nothing
  prompts anybody to look for good news.
- **T47 is `moved` to `mavo-site`.** Items 1 and 3 ship here and are held by
  the gate; item 2 is a label and a glyph on a page this repository does not
  own. Carrying it kept a consumer task in a producer's tier 1 where nothing
  could act on it.
- **T39 and T40 leave the sprint board** and keep tier 1. T39 needs a probe at
  production cadence over hours on the host; T40 needs one command, now that
  the instrument runs where the store is.
- **`docs/MANUAL.md` had two sections numbered 4.9** - `report` and `attempts`
  - since 0.43.0.0. Renumbered to 4.10 and 4.11, `mavo latency` documented as
  4.12, contents rebuilt. `precision_lint` then read the new identifiers as
  five claims of false precision, so section numbers are excluded by context
  the way document versions are: a number that opens a heading, or a
  cross-reference to a heading the same document carries. A reference to a
  heading that does not exist still counts, so the exclusion cannot be used to
  hide a figure by putting it in brackets.
- **DECISIONS** (2.25): D-051, and D-038 gains the paragraph recording its
  application to the class. **MVP** (3.11): the S9 row, both diagrams, and what
  the withdrawal costs. **CHANNEL** (1.8): 8a names `mavo latency`, says why it
  is empty, and states the one command and the caveat that fills it.
  **DATA-FLOW** (1.5): the two rows. **METHODOLOGY** (2.53): F154, F155, F156.
  **MANUAL** (3.8): section 4.12 and the renumbering. **MOBILE** (1.6): the
  audience gate names T36 and T40 rather than S8 and S9, which are now closed
  sprints whose amendments withdrew exactly those two measurements - a gate
  written against a sprint would read as satisfied by the sprint closing.
  **DEPLOYMENT** (1.32), **BRIEF, BRIEF-PL** (2.12): 134 defects, 50 decisions.
  `docs/reviews/0.54.0.0.md`, as D-021 requires on a second-component bump.
- **Coverage 95.60 to 95.50 and 729 tests to 751.** `mavo/latency.py` joins the
  measured package and brings 124 statements with it; the twenty-two new tests
  are the nine on the D-038 class check and the section-number exclusion, and
  thirteen on the instrument, including every branch that reports a row it held
  out. The floor stays 95 and is not lowered.

## 0.53.5.1 - 2026-09-09

**The Polish edition of FEED-SPEC was a translation; it is now a document.**
Found by the operator on reading what 0.53.5.0 shipped, hours after it
shipped, and logged as F152 because the interesting part is not the prose:
the parity gate built in the same release passed on it, and passed correctly,
because everything wrong with it was structure-preserving.

- **docs/FEED-SPEC-PL.md** (3.1): rewritten. Terms: *heartbeat* was the
  anatomical phrase in fifteen places including two table rows and a property
  name, and is now *sygnal zycia*; *ceiling* was the word for a room's
  ceiling and is now *pulap*; *publicness* was the word for an audience,
  which is an error of fact and not of register, and is now *jawnosc*;
  *prose* and *timestamp* unified. Calques removed throughout - a failure in
  a different hat, an identifier dropped on the floor, a rule that
  generalises, effort spent, a hash that is a gift, bookkeeping for
  recordkeeping. Seven headings rewritten in Polish syntax rather than
  English, with their anchors, including section 6, which read as a literal
  rendering of *what this is not asking for*.
- **docs/FEED-SPEC.md** (3.1): the version line and one edition note. The
  editions carry one version by construction, so the English file moves with
  the Polish one; nothing else in it changed.
- **tools/feed_spec_check.py**: the docstring now states the limit in the
  words a reader of a release note would need - the check is structural, and
  a faithful translation and a calqued one have the same shape.
- **Both editions at 3.2, and four other tracked files: the content of a
  reply from a public body is removed.** F153. Editions 2.4 to 3.1 cited it
  by reference and signatory and reproduced what it said about that body's
  own systems, including a date that body had not published. Every provenance
  rule in this repository was followed and none of them asks whether a source
  may be republished. What survives is what this project measured or what the
  publisher publishes; section 8 records that the material was there and does
  not restate it. Four sentences in section 2 and one bullet in section 6 had
  to be re-founded on the publisher's integration page and on published law,
  and one of them now carries `[unverified]` because it could not be.
- **Part II, five claims corrected.** A measured figure was reported wrongly
  (twenty-eight declarations on the first cycle, not thirty); the index was
  described as `state.json` with the names changed, which it is not; section
  15 claimed a version-overlap policy that property eight says is unwritten;
  an outage was given a duration the attempt log does not support; and two
  estimates of other people's effort and of a file's size were dropped.
- **docs/FEED-SPEC.md** and **docs/FEED-SPEC-PL.md**, two errors of fact
  about CAP, shipped at 3.0 and unrelated to language: the profile asserted
  `Safety` as the category for an air-strike threat, which this project had
  no basis to recommend - `Security` fits as well and the choice is the
  publisher's - and it put `language` on the text elements rather than on the
  enclosing `info` block. Part II was written after Part I had been through
  five editions of correction and inherited none of it.
- **METHODOLOGY** (2.51): F152, with its class, the second sweep that found a
  second layer of the same class after the first pass had "finished", the two
  CAP errors, and the note that it has no reopen condition available in the
  build.
- **DEPLOYMENT** (1.31): the host is behind by two. **BRIEF, BRIEF-PL**
  (2.10): 130 defects.

Under `mavo/` only the version string changes. Coverage stays at 95.60.

## 0.53.5.0 - 2026-09-09

**The specification became an instruction, in two languages held together
by the build.** FEED-SPEC 3.0 keeps sections 1 to 9 unchanged on substance
and adds Part II, sections 10 to 16: the feed in one page as a CAP profile
and an index document, the life of one alert on the wire as a state diagram
with what the consumer does at every arrow, three clocks and one format,
what makes one alert one alert, the area as a register code, serving and
changing the feed, and a twenty-eight-line conformance checklist each line
of which names the property it rests on. Written for the engineer the
publisher of a CAP feed implies; nothing
in it requires leaving CAP and two things require adding to it.

- **docs/FEED-SPEC-PL.md** (3.0): the Polish edition, section for section.
  The reader named in section 8 reads Polish.
- **tools/feed_spec_check.py**, in `verify` after `brief-check`: the two
  editions are one document, or the build says which line disagrees. Same
  version and date; headings level for level and number for number; per
  section the same number of bold-lead paragraphs, table rows, list items
  and fenced blocks, counted at paragraph starts because the languages wrap
  differently; JSON examples identical to the byte, mermaid diagrams the
  same shape; every inline code span as a multiset with the four provenance
  labels mapped; every figure through `brief_check.figures`; every cited
  identifier and URL as sets. Thirteen tests, the last of them the tree's
  own pair. On its first run it found four differences that were the
  check's own (bold phrases and years opening a line in one language and
  sitting mid-line in the other, which is why it counts paragraph starts),
  two that were the editions' own (each naming the other file), and one
  code span split by a wrap in the English original since 2.4.
- **DECISIONS** (2.24): D-050's open half closes on content, not on a
  calendar - at least 50 level changes inside open alerts across at least
  15 distinct keys, earliest reading 2026-09-12 - and the between-weeks
  question is split off with its own condition, two full weeks, because
  three days cannot buy a comparison of two weeks.
- **DEPLOYMENT** (1.30): the 0.53.4.0 install as it happened, from the
  operator's terminal: return point `events.pre-0.53.4.0` with its digest
  taken before `pip`, snapshot 106 s, discriminator 0 then 12, the migration
  line printed once, `levels=28 (observed=28)` then `levels=2 (observed=30)`,
  and the read-only probe's three findings on the first thirty rows - 25
  `Red` to 5 `Yellow` against the capture half's ten of ten `Yellow`, a
  declaration two days older than its observation, one area with two kinds.
- **METHODOLOGY** (2.50): F150, the coverage-format gap found at 0.53.4.0,
  with its class and its reopen condition; and F151, found while pinning
  this release: the briefs said the defect log held 125 entries while the
  pin said 127, and `brief-check` passed because 127 is also the number of
  area labels the briefs quote. The sentences carry the pinned count now;
  the check that let it through is repaired in a release of its own, and
  the entry says why.
- **precision-lint**: a ceiling for the Polish edition. **README**: the
  Polish edition in the documents table. **BRIEF, BRIEF-PL** (2.9): 729
  tests.

Under `mavo/` only the version string changes. Coverage stays at 95.60.

## 0.53.4.0 - 2026-09-09

**The level of an alert changes inside the alert, and the only place the
tree kept it was frozen at the start.** D-050, the second half. 0.53.2.0 put
the source's word on the ACTIVE row, and the row is written once: ten of ten
rows on the host carried `api_level_at` equal to `began` to the microsecond,
so an alert that went red after opening read `Yellow` in the store for as
long as it stood (P2, review of 2026-09-08). A reader shown that field would
have been shown the colour the alarm started with. The level is now its own
stream, and the stream is a change log by construction rather than by
bookkeeping.

- **schema**: `LevelEvent` - area, kind, the word verbatim, the record's own
  `createdAt`, the observation, the source. Its identity is the word and the
  moment and excludes the observation, so the same declaration seen on the
  next poll hashes to the row the store already holds.
- **store**: `alert_levels`, the fourth table, recorded rather than derived
  (nothing archives the API's snapshots, so no corpus rebuilds it); extended
  additively like the other recorded tables; a covering index on
  `(area_id, kind, level_at)`. `append_levels` returns the number of
  declarations the store had not seen, `replay_levels` walks them by the
  source's stamp, `newest_level_by_area_kind` picks the current one by that
  stamp and never by arrival, and `count_levels` counts. A store written
  before this release gains the table on open and `migrations_applied`
  names it - `alert_levels (table)` - so the collector prints it once,
  because a schema move that leaves no trace is the silent repair this
  project refuses everywhere else (F124).
- **ukrainealarm_source**: `levels`, every open key's current declaration on
  the last poll, not only the new keys. Handing over the standing
  declaration costs nothing and handing over a changed one is what records
  the escalation; the adapter remembers nothing.
- **cli**: `collect-api` appends the declarations after the alert rows and
  prints `levels=N new declaration(s) (observed=M; ...)` on every stored
  run; `_announce_migrations` says `created alert_levels, empty until the
  first cycle writes it` for a table and keeps the NULL sentence for a
  column, because "NULL for every earlier row" said about a table would be
  a claim about rows that do not exist.
- **Nothing reads the table into the contract.** `state.json`, `feed.json`
  and `history.json` are unchanged, and so is the consumer. The week of rows
  D-050 asks for fills first; the release that shows a level moves the
  contract and is D-021's.
- **tests**: eleven. The identity excludes the observation and differs by
  word, moment and area; a standing declaration is one row and a change a
  second; the newest is chosen by stamp with the red record arriving first;
  an empty append writes nothing; a store with the previous schema gains
  the table and says so, once; the adapter repeats the standing declaration
  on a steady poll and hands over the change on an escalation with no
  episode event (the 0.53.3.0 regression control, completed); no readable
  level, no declaration; adapter and store together read `[1, 0, 1, 0]`
  over four polls; the two announcement shapes; and the command's recap on
  a first and a second run.
- **DECISIONS** (2.23): D-050 carries its second half and what is still not
  taken. **DATA-FLOW** (1.4): the primary-path diagram gains the stream, and
  a sentence that had said the level's fate was "not yet in DECISIONS" -
  stale since 0.53.2.0 - says what is done with it. **MANUAL** (3.7): the
  two counts and the one-time migration line. **DEPLOYMENT** (1.29): the
  install ceremony for a schema move, written before it runs - return point
  with digests equal or nothing else happens, baseline 0 and after 12 for
  `alert_levels` in the installed `store.py`, the two journal lines that
  prove the move. **BRIEF, BRIEF-PL** (2.8): 716 tests, 95.60%.
- **figures**: a gap in the gate, found because this release's coverage
  landed on a one-decimal number. `tools/figures.py` wrote the README's
  coverage badge and row from the raw float, and
  `docs_audit.check_badges_match_the_pins` reads the badge as `:.2f`; the
  two agreed on every figure the tree ever had, and on 95.6 the badge went
  out as `95.6%`, the audit asked for `95.60`, and the precision lint asked
  for a lower README ceiling because three figures had lost a digit - a
  gate that could not run on a number. One format now, two decimals,
  written by the generator; one test writes 95.6 into a scratch tree and
  reads `95.60` back. The audit's row check had the same disagreement one
  function over - it compared the pin's spelling with the row's and refused
  `95.60` against a pin of 95.6, a row it had just asked the generator to
  write - and now compares numbers (`_same_number`), the spelling first and
  the value when the spelling differs. The defect is left for the register
  to number.

## 0.53.3.0 - 2026-09-09

**The most executed lines in the tree had no test.** P1, from the review of
2026-09-08. In `mavo/sources/ukrainealarm_source.py` the two `continue`
statements that make an alert listed on consecutive polls stay one open
alert - neither re-opened nor cleared - were executed by nothing: the suite
had 37 calls to `poll()` in that file and none polled twice with the same
key. It walked a key appearing and a key disappearing, never a key that
simply is. Production runs the opposite ratio - at 720 polls a day over some
forty open alerts those lines run tens of thousands of times daily - and a
defect in either has the shape of F145 and D-044 together: an ACTIVE
re-issued for an alert already open, or a CLEAR for an alert still listed.
The gap was older than 0.53.2.0 and the 95.27% summary did not show it; the
file's missing-lines list did. Tests only, and the release is a third-digit
release because the guarantee changed even though no package line did.

- **tests**: a key present on four consecutive polls while a neighbour
  arrives and leaves - one ACTIVE for the key, one ACTIVE and one CLEAR for
  the neighbour, nothing on the fourth, the key's start unchanged in
  `_previous`; a key that leaves and returns is two episodes with two starts
  and two hashes; a key whose level changes between polls opens no row and
  closes none, the regression control for the release that records level
  changes as their own stream (D-050's open half); and the branch that files
  a name the register declines (F131) under `declined` rather than
  `unresolved`, which production exercises on every cycle (`declined=1`) and
  no test did. After them the adapter has no missing line and no partial
  branch.
- **BRIEF, BRIEF-PL** (2.7): 704 tests, 95.45%.

No line under `mavo/` changes. Coverage rises from 95.27 to 95.45; the floor
stays at 95.

## 0.53.2.1 - 2026-09-09

**Documents only: the standard named the projects it was learned in, two
documents named the wrong instrument for a publisher's return, and the
specification was two properties behind the source.**

- **ENGINEERING** (1.2): every sibling repository's name is gone, and the
  defects the rules were paid for by are described by class instead. A rule
  that needs its origin named to be understood is not yet a rule; the file
  says it is portable, and a reader in another tree had to know five
  codenames to follow it. Section 2 gains the branch-protection step designed
  on 2026-09-08 - required pull request with zero approvals, required
  interpreter statuses, squash only, administrator bypass kept and written
  down, "up to date" decided by what CI costs - as the mechanism that makes
  "tag after green" a gate rather than a habit, and the intro stops claiming
  there is no pull-request ceremony. Four rules learned since 1.1 join their
  sections: the missing-lines list is read for the code the scheduler runs
  most (P1's shape); a field that changes meaning changes name, and a consumer
  counts the keys it cannot read (F148); a deployment is proven by a content
  count fixed before the host is read, and a schema move takes a restore
  point first; a fact changed where it is argued is changed where it is used
  in passing (F117's shape, the "silent since" sentence). The short version
  is twelve rules. The same generalisation reaches the six sentences outside
  the file that named a sibling: METHODOLOGY (2.49, three), MECHANISMS (2.2),
  ARCHITECTURE (2.5), DECISIONS (2.22, D-006's licence reasoning without the
  repository it matched), DEPLOYMENT (one clause).
- **DEPLOYMENT** (1.28): the installed-package table rewritten to the 0.53.2.0
  deploy from the session record, not from a fresh host read, and it says so:
  22:08 UTC, wheel `8f5cc1de…fb41d7` from the tag's worktree, snapshot 56 s at
  timer stop, one-cycle gap, discriminator `api_level` 0 before and 2 after
  with the 2 fixed from the tree before the host was read, ten of ten ACTIVE
  rows after the install carrying a level (all `Yellow`, each stamped at its
  own start - the frozen-level trap, P2, stated in the row so the next
  release reads it), the contract read by the consumer's doctor at 22:50. The
  deploy history gains 0.53.2.0; `Behind by` is one. The return-point row
  states the rule it had only implied: a release that moves the store's schema
  names the copy taken before `pip` or did not happen.
- **The instrument for the watchman's return was wrong in two documents,
  released the day before (P3).** `docs/CHANNEL.md` 1.6 and
  `docs/DEPLOYMENT.md` 1.27 said the first `telegram` row in `events` after
  the stop would settle whether the publisher is back. `events` holds only
  the messages that classified as alarms, so a publisher returning with
  content the classifier does not read would leave it empty and be back all
  the same. What settles it is `feed_attempts.last_id` for the `channel` feed
  moving past 338380. Both documents say so now (CHANNEL 1.7 as a third
  status note under the first two, so the 2026-09-08 note stays readable as
  what was known then; DEPLOYMENT 1.28 in the watchman row), with the reading
  of 2026-09-08 23:02 UTC: 43 posts in the 69 minutes before the stop, then
  the same identifier through 4,463 consecutive reads, 592 identifiers in the
  control day, no refusals in the window.
- **FEED-SPEC** (2.5): the source changed under the collector on 2026-09-06
  and the specification did not know. Property eighteen: a field that changes
  meaning changes name, and a consumer counts the keys it cannot read, from
  F147 and F148. Property nineteen: a severity is the publisher's word,
  timestamped, beside the state and never in the identity, from D-050's
  measurement of the level records. Section 4 gains a third measurement: the
  second silence, proven from the attempt log rather than the sky, and the
  per-source block the state file carries since 0.53.0.0.

No code line changes.

## 0.53.2.0 - 2026-09-08

**What the source says about an alert's level is now kept, and nothing reads
it yet.** D-050, the capture half. From 2026-09-06 every alert carries a list
of level records; the adapter had read the list for its stamps (F148) and
dropped its word. The word is now carried, verbatim, on the row that opens the
episode, so the decision about what a reader is shown can be made against a
week of rows instead of against a captured payload.

- **ukrainealarm**: `_level`, the newest readable level record by `createdAt`,
  never by position; and `_unknown_keys`, every key on an alert or level
  record the adapter has no reading for.
- **ukrainealarm_source**: the ACTIVE row's `raw_fields` gain `api_level` and
  `api_level_at` when the payload carries a readable level record, and neither
  key when it does not. The level is decided across every alert on a key
  before the F147 fold, so a row can begin at the earlier alert and wear the
  level of the later. `unknown_keys` counts what the poll could not read.
- **cli**: the recap prints `unknown_keys=` and names each key, and the
  attempt row's `detail` persists unknown keys beside unmapped types, both
  through one function, because `activeAlertLevels` landed on 2026-09-06 and
  was found on 2026-09-08.
- **The level joins no identity, no state and no file.** Each of those moves
  the three-file contract, which is a D-021 release. D-050 records both halves.
- **tests**: four, both level-record orders, no readable record, two alerts on
  one key with the level on the later, and the canary on a known payload and
  on one with a key on each record.
- **DECISIONS** (2.21): D-050.
- **BRIEF, BRIEF-PL** (2.6): the three figures the briefs pin, from this
  release's own run.

Coverage falls from 95.39 to 95.27: the canary's skip branches and the
no-level path are each exercised one way. The floor at 95 holds.

## 0.53.1.1 - 2026-09-08

**Documents only: the release that changes package code reached the host, and
this is the record of it.** 0.53.1.0 was installed on `vm-mavo` at 20:26 UTC,
inside one timer period, with the snapshot 121 s old at the stop. The proof of
version is the installed source and the recap, not the version string:
`_began` read 0 before and is present after, and the first cycle printed
`overlapping alerts on 2 key(s), folded to the earliest start` - Marhanets and
Nikopol, F147 live on its first cycle rather than historical.

- **DEPLOYMENT** (1.27): the installed-package table rewritten to this deploy,
  with the rows the session did not read left as `[unknown]` rather than
  carried forward from 0.52.0.0; the deploy history gains 0.52.0.0, 0.53.0.0
  and 0.53.1.0 and names the five releases whose fate on the host was never
  recorded; `Behind by` stays at one, and the one is this release. The ceremony states two things
  it had only ever done: the snapshot must be under 360 s at timer stop, and
  `pip` is `/opt/mavo/venv/bin/pip` under `sudo`, because root has no `pip` on
  its `PATH`. The D-048 paragraph now measures the far side instead of
  describing it: the consumer's forced command and server know two files, so
  `history.json` is built and not deployed, and the order that gets it there is
  written down.
- **A claim about the watchman was false through two events.** README,
  `docs/DATA-FLOW.md`, `docs/ARCHITECTURE.md` and `docs/CHANNEL.md` said the
  channel had been silent since 2026-08-29, while D-049 in the same tree
  measured nine hundred channel rows a day on 2026-09-03 and a second silence
  from 2026-09-07 06:09 UTC. The date of the first return was recorded nowhere
  and stays `[unknown]`; whether the second silence has ended is `[unknown]`
  too, the last read being 33 h 50 min after its start, and the first
  `telegram` row after the stop is what settles it. The four documents now say
  intermittent, with both silences dated from the readings the tree holds. The stale sentence is F117's shape - a claim beside the
  rows the gate reads - and is left for the defect register to number, since
  the next free number was reserved in session for a different defect.
- **DATA-FLOW** (1.3) and **ARCHITECTURE** (2.4): the primary-path diagram and
  the component map carry F147 and F148 - where the start of an episode comes
  from since 0.53.1.0, and why the level is not read into any event. Both had
  described the adapter as it was before the source changed under it.
- **CHANNEL** (1.6): a second status note under the first, rather than an
  edit of it, so the reading of 2026-08-31 stays readable as what was known
  then.

No code line changes.

## 0.53.1.0 - 2026-09-08

**The source changed the meaning of a field without changing its name, and an
episode's start followed the change.** F148. From 2026-09-06 the API attaches
a list of level records to each alert and bumps `lastUpdate` when the level
changes; the adapter had read `lastUpdate` as the alert's start since D-040,
correctly, because until that day nothing updated an alert in place. Measured
2026-09-08: Kharkiv city went yellow at 17:22:35 and red at 18:01:01, and its
`lastUpdate` said 18:01:00. Seven alerts in one payload were dated from their
escalation instead of their start.

**And two alerts of one kind on one area folded by list position.** F147.
Lypetska hromada carried two `AIR` alerts in the same payload, one dated March
and one from that afternoon, and which one the episode wore depended on the
order the API happened to send them in.

- **ukrainealarm**: `_began`, the earliest readable `createdAt` from
  `activeAlertLevels`, falling back to `lastUpdate` when none is readable so a
  payload from before the field existed parses as it always did.
- **ukrainealarm_source**: overlapping alerts on one key fold to the earliest
  start, are counted in `overlapping`, and carry the F136 substitution mark
  with the start that survives.
- **cli**: the recap names the folded keys, because a fold nobody can see is a
  silence.
- **tools/region_levels.py**: the `--save-raw` example wrote into the
  production data directory, and "verbatim" described a body the transport had
  already decoded. Both corrected.
- **tests**: five, covering both payload orders, an escalation with its level
  records reversed, a payload with no level records and one with unreadable
  ones.

**A window of known error stands in the store, 2026-09-06 to this release.**
The affected starts cannot be recomputed: no wire artefact exists from before
2026-09-08.

## 0.53.0.0 - 2026-09-08

**This pipeline could not say it had lost a source.** D-049, F146. `compose`
took its freshness from one `max()` over a pool keyed `(area_id, kind)` with no
source dimension, so while any feed produced rows the loss of another was
invisible. Measured on production 2026-09-08: the channel had produced nothing
for 33 h 50 min while its own pipe read perfectly twice a minute, and the
contract said `ok` throughout because the API was delivering. The 28 h 30 min
the API was down on 2026-09-07 was caught only because both feeds happened to
be silent at once.

- **liveness**: a new module that decides pipe state from `feed_attempts` and
  nothing else. Four states a reader of the contract can act on differently:
  `delivering`, `refusing` (polls current, far end saying no), `stalled` (no
  poll at all, which is what a stopped timer looks like and what no external
  observer can see), and `unknown` (never left a row, which is not `stalled`).
- **liveness**: one threshold, `cadence_s * GAP_CADENCES`, imported from
  `attempts` rather than restated. A second constant counting consecutive
  refusals was designed and then removed as redundant: the n-th refusal in a
  row *is* n cadences without a read. Checked against all four refusal
  episodes the production table holds, it fires on the second consecutive 503
  of 2026-09-06 and on the second 401 of 2026-09-07 ninety seconds before an
  operator stopped that timer by hand, and stays silent on both isolated
  refusals.
- **liveness**: cadences are declared, never inferred. `PRODUCTION_FEEDS`
  carries 120 s and 30 s as read from the unit files on 2026-09-08. Inferring
  them from the table would calibrate the gap detector on the gaps it looks
  for, which is the refusal `mavo attempts` already makes.
- **liveness**: the feed name and the `source_id` are separate spaces and the
  registry is the one place that joins them. The pipe called `channel` writes
  rows stamped `telegram`.
- **report**: `state.json` carries a `sources` block, additive against schema
  v3. The consumer's validator rejects no field it did not expect, so this
  reaches a deployed site with no coordinated release. `primary_delivering` is
  the number a reader-facing rule reads; a plain count of delivering pipes
  reads one throughout an outage of the only source that matters, because the
  watchman polls a page nobody writes to, perfectly, twice a minute.
- **report**: `sources: null` when the caller supplied no measurement, never an
  absent key. A missing key and a producer that does not measure read alike,
  and a consumer has to tell them apart to know whether it may stop leaning on
  observation age.
- **report**: `compose` folds `MAX(ts_ingest)` and `MAX(ts_source)` per
  `source_id` in the pass it already makes, and hands both over. They answer
  different questions: for the API `ts_source` is the alarm's own `began`, so a
  chronic alarm carries an April stamp and a batch recovered after an outage
  carries stamps from while we were blind. Neither decides a state.
- **store**: `newest_attempt_at`, `newest_read_at` and `newest_refusal_detail`,
  each one indexed seek. The window forms cannot answer these: a feed stalled
  for a day and a half has no row inside any window cheap enough to ask, and an
  empty window reads as a feed that never existed.

## 0.52.1.0 - 2026-09-04

**The store has held the month and the quarter since the collector started,
and nothing read them.** D-048. `compose` took `trailing_days` since
0.33.0.0 and no caller could set it; every window anyone saw was the week the
map shades by. A reader asking how the week compares with the quarter had
one side of the comparison.

- **report**: `HISTORY_WINDOWS_DAYS = (7, 30, 90)`. `compose` folds each
  window at both granularities over the one replay, and `recent` and
  `recent_areas` are the seven-day entry's own tuples rather than a
  computation beside it: one fold, three lengths, and the week on the map is
  the week in the history by identity. `TrailingWindow` carries the window's
  start, the oldest source stamp in the store and whether the store reaches
  the start, because a quarter the collector has watched for three weeks
  must not read as a quiet quarter. The oldest stamp is the raw one: F120's
  skew filter bounds freshness, not reach. `to_history`, `write_history`,
  and `publish(..., history_path=, history_days=)`. One serialisation,
  `_oblast_item`, for `recent_7d` in `state.json` and the `oblasts` block of
  every window.
- **cli**: `mavo report --history PATH` and `--windows 7,30,90`.
  `parse_windows` refuses a set without the seven, a duplicate, a zero and a
  word, before any file is written. The one-shot path prints one coverage
  word per window (`7d=full 30d=partial 90d=partial`) so an operator reading
  stdout sees what the store reaches.
- **contract_check**: the third file holds the gate's shape: the contract's
  moment, the default set ascending, every window labelled, and the week
  byte for byte the `recent_7d` block of `state.json` and the
  `recent_7d_areas` block of `feed.json`.
- **tests**: `tests/test_history_windows.py`, 24 cases. The fixture has an
  episode at day 20, one at day 60 and one open since day 100, so every
  window sees a different subset and every cutoff clips the open span to a
  different length; three deliberate mutations of `compose` were each caught
  by a named test before the file was kept [measured 2026-09-04].
- **Measured on a synthetic log**, 180,000 events over 120 days across the
  126 areas of the packaged table [this tree, CPython 3.12]: `compose` 1.4 s
  with the week alone, 2.9 s with all three; `history.json` 173 KiB raw and
  19 KiB gzipped. Production resolves more areas and is unmeasured.
- **DECISIONS** (2.20), **MANUAL** (3.6), **WEBAPP** (3.7), **DEPLOYMENT**
  (1.25): the third file, its flags, its fields and what the push channel
  and the consumer's forced command now need. Neither exists on the
  consumer's side in this release; until they do the file is written on
  `vm-mavo` and read by nobody, which is what `--history` being optional is
  for.

## 0.52.0.2 - 2026-09-04

**Documents only: the host's network profile said it had no external IPv4, and
it has one.** F145. The 2026-08-20 reading probed `mavo.org.pl`, which has no
AAAA, over IPv6, and recorded the silence as the host having no IPv4 route at
all. The host answers `curl -4` in 0.2 s, reaches its own public site in
0.1 s, and talks to RSO over IPv4 by necessity. The instance has not been
restarted since creation, so this was wrong on the day rather than stale.

- **DEPLOYMENT** (1.24): the network table re-measured, every row naming its
  target and date. Both egress addresses recorded with their reservation
  names: `mavo-cap-egress` `34.116.130.76` and `mavo-cap-egress-v6`
  `2600:1900:4140:3cb::`, reserved 2026-09-04 against the addresses already in
  use, with no interruption to collection.
- **Two rules withdrawn, not quietly.** *Never probe the public site from
  `vm-mavo`* forbade a check that works and costs 0.1 s. *The IPv4 fallback
  doubles a failed attempt's cost* explained refusals with a black hole that
  does not exist; the refusals lose their cause rather than gaining an
  invented one, and this path has recorded 706 cycles and zero
  `[UNREACHABLE]` in 24 hours.
- **The condition with no alarm**, recorded because it is dated: RSO publishes
  no AAAA today, and on the day it does this host will select IPv6 by itself.
  Both addresses go into the CAP token application for that reason.
- **METHODOLOGY** (2.47): F145.

No code line changes.

## 0.52.0.1 - 2026-09-04

**Documents only: the release that changes package code reached the host, and
this is the record of it.** 0.52.0.0 was installed on `vm-mavo` at 08:00 UTC,
four days and five releases after the host last moved. The proof of version is
the recap, not the version string: `informational=` and `unmapped_types=` are
printed by no earlier release.

- **DEPLOYMENT** (1.23): the installed-package table rewritten to this deploy -
  wheel `45622e3d…a46a56` built from a worktree of the tag, return point
  `641611e7…a8a55d` re-verified unchanged afterwards, the 19-minute collection
  gap and the two refusals it correctly produced, `masked=0` as the D-044
  control, two ghosts closed, and 18 attempts at 0.1 s median with no
  refusals and no gaps. `Behind by` falls from six releases to one.
- **T83 measured on the wire, one half of it.** `unmapped_types=0` on four
  consecutive polls: the API returned no type string outside `_KIND`.
  `informational=0` leaves the other half open, because a zero is not a
  demonstration that `INFO` is ever sent.
- **F143.** A glob and a `cd` expanded by the calling shell rather than by the
  account the command was addressed to, so a readable directory reported
  itself as absent and then as forbidden. Same defect as at 0.49.0.0, where it
  was recorded as an aside in a table cell instead of as an entry.
- **F144.** The venv is owned by `root` and the unit runs as `mavo`, so the
  account this project's conventions name for host work is exactly the one
  that cannot install. Nothing said so, and two return points owned by `root`
  had been the evidence for four days.
- **METHODOLOGY** (2.46): F143, F144.

No code line changes.

## 0.52.0.0 - 2026-09-04

**T83, and one value it did not name.** `UkrainealarmSource` folded every
well-formed type string outside its three-row vocabulary into UNKNOWN through
`_KIND.get`'s default, with no counter and no name, so the first sign of a new
API type would have been a reader asking why a named threat renders as "type
not stated". The entry was found while paying F135 at 0.49.0.0 and left open
for three releases. Reading the vocabulary source D-029 itself cites found the
value the entry did not anticipate: `INFO`, an informational message, which
that fold would have raised as an alert of unstated kind on the map. Whether
this key has ever returned it is `[unmeasured]`.

- **ukrainealarm_source**: `NOT_AN_ALERT = {"INFO"}`, left out of the snapshot
  and counted by region; its disappearance is therefore not an all-clear.
  Type strings outside `_KIND` still fold to UNKNOWN and are now named with
  the regions they arrived on.
- **cli**: the `collect-api` recap prints `informational=` and
  `unmapped_types=`, lists each unmapped string with its region count, and
  writes the strings to `feed_attempts.detail` beside the attempt.
- **store**: `record_read` accepts `detail`, the column a refusal already
  writes; NULL when there is nothing to note.
- **DECISIONS** (2.19): D-029 amended, not reopened - the cited source lists
  seven values, none of them a means of attack.
- Three adapter tests and one CLI test. `tools/api_kind_compare.py` is the
  measurement that closes the `[unmeasured]` above; it has not been run on
  the host since the key went live.

## 0.51.1.1 - 2026-09-04

**Documents only: the specification was corrected by the operator of the
system it describes, and its own section 7 had said that would be the most
useful reply of all.** D-047. A letter from the Department of Civil Protection
and Crisis Management, states what
`docs/FEED-SPEC.md` did not know: the statutory basis exists, RSO has published
CAP since June 2026 behind a token bound to one static IP, and an air-strike
category is in test with production targeted for the end of September 2026.

- **FEED-SPEC** (2.4): header and note rewritten to what was found and when;
  section 2 gains three rows, four reported facts, the access procedure and
  the three questions the letter leaves open; section 3 gains a status table
  against RSO and the IP binding under property one; section 6 gains two
  items; section 7 keeps its promise; sections 8 and 9 added. Sections 1, 4,
  4a and 5 unchanged on substance. A rewrite drafted against the 1.0 text on
  2026-09-02 is discarded, not merged: it was three minor versions behind the
  tree.
- **F142.** The header said there was nothing to build against, above a
  section that had found the RSO stream, for five editions. F141's shape, in
  the one document that leaves this repository for a ministry.
- **DECISIONS** (2.18): D-047, whose reopen conditions carry dates - the end of
  September for the category, the token for property one.
- **METHODOLOGY** (2.45): F142.
- **TODO**: T8a's table re-read against the tree. Its RSO row had said
  `[assumption, unmeasured]` for thirteen days after the stream was measured.
  Three rows now carry the letter as provenance; the task stays open because
  the reading it asks for is now possible and not yet made.
- **BRIEF**, **BRIEF-PL**, **README**: the defect count, 120 to 121; the
  decision count, 45 to 46; the release count, 126 to 127.

No code line changes.

## 0.51.1.0 - 2026-09-01

**F141. The README's source repair went to the sections that argue about the
source and not to the ones that use it.** 0.48.0.1 was the D-040 catch-up pass
over this file: it redrew the pipeline diagram to API-primary and
channel-as-watchman, rewrote both source FAQ sections, and gave the quickstart
the `collect-api` path. It did not reach the opening summary, the worked
example or the limitations list, which went on saying *This program reads that
channel*, *Once every thirty seconds it fetches the channel's public web view*
and *It reads a public channel on a cycle* for ten more releases, above
everything the pass corrected. Those three are the sections a reader meets
first.

**The pass repaired every section that makes a claim about the source and no
section that merely uses it.** A sentence about the source is easy to find when
it is about the source; the expensive ones mention it in passing on the way to
saying something else, and those are the ones a reader forms their picture
from. D-040 enumerated documents. The unit has to be the section.

- **README** rewritten in seven places: the opening summary, steps 1 to 3 of
  the worked example, two limitation bullets, the silence invariant, the
  observable-picture sentence, and the layout tree, which now names
  `ukrainealarm_source.py`. The API is named where it acts and the channel
  where it acts, which is as the watchman.
- Step 2 does not inherit the channel path's claim that responses are stored as
  served. That belongs to the corpus; the API path persists one previous
  snapshot, and carrying the sentence across would have written a new false one
  while removing an old one.
- The 96.5% / 3.5% split stands and gains its provenance in place: measured
  over the channel corpus, a claim about where alerts happen rather than about
  which pipe carries them.
- **METHODOLOGY** (2.44): F141.
- **BRIEF**, **BRIEF-PL**: the defect count, 119 to 120. Caught by
  `brief-check`, not by a reading.
- **DEPLOYMENT**: the host is four releases behind, and the row records that
  the third was already named as the point at which deferral stops.

**No gate is proposed.** Which sentences describe the current source is not
decidable from text, and a lint on the word *channel* would fire on the 21
correct historical mentions this file now holds.

No code line changes.

## 0.51.0.1 - 2026-08-31

**Documents only: the sprint document reported the window it forbade
reporting.** `docs/MVP.md` carried the S9 block one hour into a
seventy-two-hour window for eleven days after that window closed, under a
header dated current, while `TODO.md` held the measured close. Same mechanism
as F140, one release after F140 was paid, in the document whose audience is
anyone asking when this is finished.

- **MVP** (3.10): the S9 paragraph rewritten to the closed window and to the
  criterion half that remains - the `CHANNEL` §8a latency row, blocked by T84
  rather than by the discharged T66; the freeze recorded in place rather than
  overwritten; and the question of whether S9 exits on a historical row, now
  that the channel is the watchman rather than the source, left open as an
  amendment to be recorded the way S7's and S8's were.

## 0.51.0.0 - 2026-08-31

**The two documents that leave this repository were the two nothing checked, and
the check that read them named a pin it never compared.** F140. Four figures in
`docs/BRIEF.md` and `docs/BRIEF-PL.md` were wrong for seventeen releases: 87
defects against 118, 31 decisions against 45, 410 tests against 642, coverage
96.61% against 95.42%. All four sat in the section whose entire content is the
claim that figures here are guarded, under a header line asserting they had been
measured against `STATUS.json` on the day of the release. The prose around them
was rewritten at 0.50.0.0 for the source switch; nothing recomputed the figures
and the header said something had. F139's mechanism, one release after F139.

- **`tools/brief_check.py` rewritten.** It compared only whole numbers of four
  digits or more, on the argument that the two languages spell numbers
  differently and a locale table was not worth maintaining. It is four
  substitutions. `defects_logged` was listed in `PINNED` from the day the module
  was written and never once compared, because a `value < 1000` guard skipped
  every value that field will ever hold: written, listed, documented, inert,
  class 2. It now normalises each language's spelling, removes dates, clock
  times and version strings, compares every remaining figure between the two
  files by value **and by count**, and checks twenty-five pins with no floor
  under any of them. Shown red before green against six deliberate mutations,
  six caught.
- **A fourth site, which had predicted itself.** `README.md` under *Measured
  claims* carried 471 tests and 96.84% coverage beside a sentence saying
  `docs_audit` does not check that list, so the next correction could be missed
  the same way. It was, for sixteen releases, under a paragraph headed *a number
  appears in this documentation only when the code produced it*.
- **A fifth, found while repairing the fourth.** The defect index in
  `docs/METHODOLOGY.md` stopped at F99 with no stated boundary while the log
  held 139 entries. Thirty-eight entries were unreachable from the index that
  exists to reach them, and nothing counted the two against each other. The
  index was regenerated from the entry headings; all 119 anchors resolve.
- **Prose corrections that no check would have caught, and this is said rather
  than left implied.** Both briefs described the map as running at a temporary
  address three weeks after `mavo.org.pl` went public and was read against the
  channel during the raid of 2026-08-18. Both stated that not one conversation
  had happened with anybody who would receive a warning, which was untrue; the
  claim is now layered into what is actually absent, a notification channel and
  a written record, and what is not. `docs/FOUNDATIONS.md` carried the
  superseded 0-of-20 measurement as the only product measurement on real data,
  and described the Telegram channel as the fallback forty releases after the
  API became primary and eleven days after the channel went silent for
  thirty-four hours.
- **False precision removed at the reader, kept at the worksheet.** The briefs
  quoted 5.73 and 1.56 western alert episodes a week, two decimals on counts of
  81 and 22. They now read 5.7 and 1.6, with the counts and the window beside
  them and the full quotients left in `docs/CHANNEL.md`, where somebody is
  checking the arithmetic.
- Two precision ceilings raised with the reason beside them, both for coverage
  pins quoted as evidence inside F140. `README.md`'s has now moved five times in
  five releases without one new claim of false precision, which is T77's class
  and is filed rather than absorbed again.

## 0.50.0.0 - 2026-08-31

**The gate stops fighting itself, and the outward-facing documents catch up
with the source switch.** Sixteen checks were running and a headline figure was
wrong by 78: `Releases | 44` against a changelog holding 122, unpinned and so
unguarded, kept looking maintained by a release ritual that incremented it
without counting it (**F139**). Three figures beside it claimed the same
provenance and were right, which is what made the row readable as trustworthy.

- **D-046 and `tools/figures.py`.** Every figure the tree can recompute from
  itself is now generated into both `STATUS.json` and the README, and the gate
  checks the regeneration rather than anybody's memory. This retires three
  standing costs: the two-pass convergence dance forced by the README sitting
  inside the group whose line count it prints, the six badge figures synced by
  hand, and the false `releases` count. Figures a person measured stay pinned
  with their provenance; the discriminator is whether the tree can count it by
  being read rather than executed. The first cut of the generator broke that
  boundary by reading the test count from `.gate/`, which `make verify` writes
  in the same run, and was corrected before release: `tests/test_figures_generator.py`
  holds nine regressions and one of them fails if those figures come back.
- **`precision_lint` stops reading document versions as measurements.** It
  fired three times in one session on `1.16` and its kin. Version tokens are
  excluded by the word in front of them rather than by shape, so a genuine
  `1.16` in prose still counts, and three ceilings fall.
- **BRIEF and BRIEF-PL, both to 2.4.** The two documents an outside reader
  actually reaches were pinned at 0.32.9.0 and told them the project reads one
  public Telegram channel, which stopped being true on 2026-08-30. Both now
  carry the outage, the switch, the watchman role, why two feeds are not two
  sources, and the named cost of the switch. The corpus figures are unchanged
  and said to be unchanged.
- **THREAT-MODEL 2.3** loses the sentence claiming the API adapters do not
  exist, sharpens MT9 with what 2026-08-29 measured, and gains a date its
  header never had. **MVP 3.9** stops describing the chain as beginning at the
  channel.
- **TODO** header prose rewritten, thirteen versions after its predecessor was
  left standing, and **T84 filed**: D-038 was applied to `attempts.py` and not
  to its class, so `tools/latency.py` still reads the store from a directory
  the wheel does not ship. That, not the discharged T66 dependency the entry
  still named, is what has kept S9 open.

## 0.49.0.0 - 2026-08-31

**The episode counters learn the unit of alarm (F138), and two registered
debts pay.** The full review this release opens with found F133's mechanism
one layer further out than D-044 reached: both trailing counters kept their
running state per area, so the clear of one threat kind closed an area whose
other kind still ran - the map's shading and "last alert ended" understating
exactly where an alarm is chronic. Probe red first, on the shape of the two
measured areas of 2026-08-30; repaired per `(area_id, kind)` in both
counters; single-kind behaviour pinned byte-identical.

- **F135 paid.** The primary source's `unparsed` sentinel is counted and
  named in the recap with a drift note, and a marked record whose region
  resolves is stored under UNKNOWN rather than dropped. The adjacent
  blindspot this surfaced - a novel type *string* folding into UNKNOWN with
  no counter at all - is filed as T83, not patched in passing.
- **F136 paid, E-0 unblocked from this side.** A substituted stamp still
  stands in - an alert without a start is still an alert - and the stored row
  now says so (`ts_source_origin: observed`), so the latency measurement can
  exclude by reading rather than by guessing.
- **T77 done.** The precision counter excludes CPython interpreter tokens by
  dated name, never by shape, and six ceilings fall to their exact new
  counts. **T75 done** on the 2026-08-31 host read that settled F137.
- Review in `docs/reviews/0.49.0.0.md`, with the depth of the review stated
  per module and this session's own errors logged beside the findings.

## 0.48.0.1 - 2026-08-31

**Documents only: the tree catches up with the shop.** The D-040 source
switchover left every architecture diagram drawing the Telegram channel as the
only live path, the README asserting the API is "structurally prevented from
becoming a source" a day after it became the primary one, and the deployment
tables describing a host three deploys behind the machine. Falsified prose is
worse than absent prose, because a reader has no way to tell which sentences
survived the switch.

- **README**: the pipeline diagram redrawn - API primary with the snapshot
  diff, channel as the watchman, per-kind fold, reconcile, both contract
  files, the 30 s push, and `mavo-adsb` shown as the non-public, planned,
  only-independent observation (the shape agreed 2026-08-17 and never landed).
  The two source FAQ sections rewritten to D-040/D-042 truth; the quickstart
  gains the `collect-api` path production actually runs.
- **ARCHITECTURE, DATA-FLOW, MOBILE, WEBAPP**: `ukrainealarm_source.py` drawn
  as the wired primary and the dead `alerts.in.ua` node removed; DATA-FLOW
  gains the API path as its own diagram (snapshot diff, synthesised clears
  dated by observation, D-044 re-dating, reconcile) above the channel path,
  now titled the watchman path; MOBILE's source node caught up; WEBAPP's push
  cadence corrected from the pre-F116 120 s to the 30 s the host has run
  since 2026-08-24.
- **CHANNEL**: a status note - silent since 2026-08-29 04:55 UTC, watchman
  role, every figure below remains true of the corpus it was measured on.
- **DEPLOYMENT**: rewritten from the 2026-08-31 deploy reads - 0.48.0.0
  installed, wheel and return-point digests, first poll, the per-kind
  reconcile record (ghosts=8 glide_bomb closed, masked=0, second apply 0),
  the unit table repaired to five with `mavo-collect-api` (F134 second half),
  `mavo-report` at `--interval 30` with `feed.conf` deleted (F137 settled by
  the read), and the deploy-history rows 0.45 through 0.48 that were owed.
- **METHODOLOGY**: F134 and F137 entries record their completion.
- **README, Author**: the sentence agreed and gate-tested on 2026-08-30 and
  lost before `main` - a large share of the code and documentation is produced
  with agentic AI (Anthropic's Claude), every line reviewed by the author and
  answering to the same gate as anything hand-written - lands, verbatim.
- **FEED-SPEC 2.3**: section 4 gains the upstream reading it was owed. On
  2026-08-29 the section's failure mode became a date: the publisher itself
  went silent through an attack wave, the silence was legible only because
  continuous publication makes absence a signal, the replacement feed forced
  the consumer to build the missing heartbeat itself, and the switchover was
  fast only because access had been granted before it was needed. The
  strongest measured evidence for the document's central ask, in the document
  with ministerial exposure, marked at the version that added it.

No code line changes. The gate is the reason this is a release rather than an
edit: version pins, document pins, manifest and the freshness window all hold
only through the ceremony.

## 0.48.0.0 - 2026-08-31

**The unit of alarm is `(area_id, kind)`, and an area present in a fresh
snapshot never renders as calm.** Fifteen areas were rendering calm during
measured alarms at the 2026-08-30 19:28 reading: the clear of one threat kind
erased the area, because the source keyed per kind, row identity excluded
`kind`, and the fold collapsed on the area (F133). Thirteen of them had lost
their API activations entirely - the D-042 re-key emitted them under a new
kind and the old identity hash-discarded them as duplicates of the pre-re-key
rows - and two carried an artillery alarm running since 19 April under an air
alert that ended at 18:59:36. The population was a ratchet: a chronic alarm
never re-emits, so nothing on any human timescale would have corrected it.

- **D-044, part 1.** `compose` and the store fold per `(area_id, kind)`; an
  area is not clear while any kind is not clear, and which surviving kind
  names it is `state_precedence` (`ACTIVE > PARTIAL_CLEAR > UNKNOWN > CLEAR`,
  ties to the newer stamp) - a headline, never a verdict. `AreaPicture` and
  the v3 contract gain `kinds`, one standing per live kind; `alert`, `kind`
  and `since` are unchanged, the field is additive, and the consumer at
  4.60.0.0 validates required fields only, so no coordinated release.
  `contract_check` requires the block non-empty and the headline drawn from it.
- **D-044, part 2.** A re-assertion on the snapshot source is dated by the
  observation: `redate_reassertions`, pure, at the write boundary in
  `collect-api`, keeping the API's own stamp in `raw_fields`. Snapshot sources
  only - the first draft ran it on the channel collector too and
  `test_sprint11` measured the consequence, an ended alert resurrected on
  every re-read of the same page. The boundary is now itself pinned by a test.
- **D-044, part 3.** `reconcile` tests ghosts per `(area_id, kind)` - the old
  area-level test left thirteen stale channel rows out of reach - and gains
  `--unmask`: an ACTIVE for every key the fresh snapshot reports whose newest
  stored row is a clear or absent, `ts_source = saved_at`,
  `provenance=INFERENCE`, superseded clear in `raw_fields`, idempotent by
  content hash. A gate refuses `--apply` when a ghost sits on an area the
  snapshot reports and `--unmask` was not given, because closing it alone
  takes a live area dark while reporting success. `--dry-run` is accepted as
  the explicit form of the default, ending the runbook command that exited 2
  (F134).
- **D-045.** `kind` joins row identity. Two kinds asserted for one area at one
  instant were one row under D-013's hash, the second silently discarded -
  the measured mechanism behind the thirteen's missing activations, live on
  the primary source (the API stamps batches identically), and produced by
  `--unmask` by construction. Old rows keep their hashes; the expected
  duplicate count on the production store is zero, argued in the decision.
- **F135, F136, F137 registered open**: the API path's silently shrinking
  unparsed denominator, the unmarked substituted stamp that blocks E-0, and
  the duelling `ExecStart` drop-ins that settle only by a host read.

Deploys with `mavo reconcile --unmask` (dry-run first): the fifteen clear at
the first apply, and the class does not recur.

## 0.47.0.0 - 2026-08-30

**`mavo reconcile`: the closures a fresh snapshot licenses, and the census it
refuses to touch.** Twelve areas were rendering as active on 2026-08-30 from
channel-era rows - Kherson, Kirovohrad, Dnipropetrovsk, Mykolaiv, Zaporizhzhia
- for areas the API's two-minute full-state snapshots had not mentioned once
since the switchover and which were absent from the current snapshot. The API
never saw those episodes alive, so it will never emit their clears; nothing in
the store would ever end them.

- **D-041, executed, with one condition retired on a measurement.** The
  snapshot must be `fresh` or the command examines nothing: a stale or missing
  snapshot is a gap in observation and a gap licenses no closure, on either
  side of a restart. Membership in the fresh snapshot protects every live
  alarm from closure. The third condition - no parent area mentioned - is
  retired: its premise, that the API names the oblast and never the raions,
  was measured false on 2026-08-30, when one payload named eight Donetsk
  raions individually, each resolving.
- **Closures are rows, not edits.** `source_id="reconcile"`,
  `provenance=INFERENCE`, `ts_source` = the snapshot's own `saved_at` - the
  observation that licensed the closure - the ghost's kind and oblast carried
  over, the opener recorded in `raw_fields`. Idempotent by the store's content
  hash: a second `--apply` stores nothing, and the tests hold it to that.
  Dry-run is the default and prints exactly the rows `--apply` would write.
- **The mirror direction is named and never written.** Areas the snapshot
  holds whose newest stored row is *not* an API ACTIVE would be a live alarm
  the fold renders as something else - calm during an alarm, the worse
  direction. The command prints them as `MASKED` and refuses to act: the
  repair there is a decision about the fold, not a row from this command. The
  same reading that found the twelve also found 53 areas in the snapshot
  against 33 whose newest row is an API ACTIVE, and whether that gap is
  census double-counting or a real masked population is exactly what the
  first dry-run on the host will print.
- **`EventStore.newest_by_area` reuses the fold's own ordering** -
  `(ts_source, ts_ingest)`, later wins - so the command reasons about the
  picture with the picture's comparison rather than a second opinion that
  would drift from it.

## 0.46.0.0 - 2026-08-30

**Two defects in prose resolution, found by measuring the live payload instead
of trusting a constructed one, and the instrument that found them.** A reading
of `/alerts` on 2026-08-30 (52 regions, 42 raion-level) showed the API pipe
resolving 45 of 52 and carrying no wrong-level rows -- and showed that both of
the defects below are real and latent rather than firing, which is exactly the
distinction a constructed input cannot make.

- **The unit word filtered nothing unless two rows shared a name (F130).**
  `resolve_prose` read `район/громада/область`, mapped it, and used it only to
  break a tie -- which exists for one name in 132. For the other 131 the word
  was discarded, so `Харківська область` resolved to the Kharkiv city hromada
  with the city's 853-874 km border interval, and `Донецька область` resolved
  correctly by luck. The word now filters every match. Measured over the
  table's whole domain, 132 names by 3 unit words: 262 resolutions removed,
  every one at the wrong level, none correct, the Zaporizhzhia tie unchanged.
  583 tests passed identically on both sides of the old behaviour; the sweep
  is now pinned in `tests/test_prose_unit_filter.py` so it cannot drift back.

- **A name the register declines printed identically to a name it has never
  held (F131, W3 made live).** Rows marked `ambiguous_*` or codeless are
  dropped from the name index at load, so `Покровська територіальна громада`
  -- alerting with artillery in the same reading, present in the file as
  `ambiguous_4` -- reported with the same `unresolved` word as Vovchansk,
  which is absent. The two have different repairs: settle an ambiguity versus
  add a row. `from_csv` now retains the declined names,
  `resolve_prose_detail` returns them beside the resolutions, and
  `mavo collect-api` prints `declined by register:` as its own line. The
  attempts row counts both populations, as before.

- **`tools/region_levels.py` joins the tree.** The probe that took the
  reading: raw-JSON key inventory before interpretation, `regionType` and
  alert-type histograms, and a five-cell join (`ok`, `LEVEL` as a negative
  control that fired on a stub and read 0 on production, `declined`, `miss`,
  `ambig`). It reads `/alerts` once, writes nothing, and never prints the
  key. Its figures are readings of one moment, dated by hand where recorded,
  never pinned as properties of the system.

**What the reading refuses to license.** Seven misses decompose into four
causes: three plain gaps (Vovchansk, Lyptsi, Samarivskyi raion), one missing
oblast (Luhansk, the register's own row to be read, not invented), two
deliberate absences (Crimea, Kyiv city), one F131. The rows themselves are not
in this release, because their codes must come off the KATOTTG register, and
writing them from pattern or memory is F129 committed in a data file.

## 0.45.0.0 - 2026-08-30

**The switchover's own homework, found by looking at the page.** 0.44.0.0 made
the API the primary source in the afternoon, and by evening two of its defects
were visible to anyone reading the map: every alert claimed to be a missile,
and four areas that were alerting reported as unresolved. Both are failures of
translation from somebody else's vocabulary into this one, and neither could
have been caught by a gate that only checks this repository against itself.

- **Every alert from the new source claimed to be a missile (F129, D-042).**
  `AIR` mapped to `ThreatKind.MISSILE`. The channel named the means of attack
  because it wrote it in prose; the API has one type for everything that flies.
  `kind` crosses the contract, so the consumer drew a missile icon over alerts
  nobody classified, `r3_border_missile` was handed a match for every air alert
  in a border oblast, and `ThreatKind.DRONE` became unreachable, which would
  have made the drone rule's silence read as a measurement. `AIR` is now
  UNKNOWN; `ARTILLERY` keeps the name the API states, because discarding a
  classification the source *did* make is the same defect pointing the other
  way. **The cost is named rather than absorbed:** this release records that
  switching sources cost the classification of the means of attack, that the
  kind-dependent rules have no input rather than a low rate, and that their
  zero is `[unestablished]`.

- **Four areas the table already held were unreachable from prose (F128).**
  The register writes a hromada as `X територіальна громада` and the channel's
  hashtag drops the middle word, so a candidate built as a run of tokens
  ending at the unit word swallowed the filler and matched nothing. Harmless
  while the channel was the source, live the moment the API replaced it:
  Nikopol, Marhanets, Chervonohryhorivka and the Kharkiv hromada were alerting
  on switchover day and reported as unresolved. A single filler directly
  before the unit word is now stepped over. Five of the nine unresolved names
  stay unresolved and correctly so - they are not in the table, and a name the
  map does not know stays a finding about coverage rather than a loose match.

- **The frozen episodes have a decision and no mechanism yet (D-041).** 29
  areas carry an ACTIVE from the dead channel that the API cannot close, none
  of them western. The rule is written down: a synthesised all-clear requires a
  successful observation that the area is not alerting, and **no containing
  area may be alerting either** - Donetsk oblast alerts as a state while eight
  frozen Donetsk raions sit under it, and closing those on absence would record
  that the front line is quiet. The tool is deliberately not in this release:
  F128 changes which names the API can resolve, so the measurement the tool
  would be built on is one this release invalidates.

## 0.44.0.0 - 2026-08-30

**The publisher stopped and the project switches pipes.** The channel this
project was built on went silent on 2026-08-29 at 04:55 UTC, mid-attack,
through 28+ hours of measured strikes, and the collector could not tell a
dead publisher from a quiet sky because it had one pipe. This release is the
second pipe made primary (D-040), and the defects that stood between the
adapter and being deployable.

- **The adapter could never clear an alert in production, and the failure was
  invisible.** `UkrainealarmSource` held the previous snapshot in process
  memory; production runs collectors as `oneshot` units under timers, so
  every poll would have been a first poll, `cleared` zero forever, and every
  episode the API opened would have stayed open - the frozen-episode
  pathology this project refuses from the channel, manufactured locally, on
  a map that looks normal while it never goes dark. The snapshot now
  persists with the moment it describes and is read back only while younger
  than 360 s (three timer cycles); stale, missing, corrupt, or stamped by a
  clock that ran backwards, it licenses nothing, and the summary line says
  which. Written atomically through a `.partial` name, because a half-written
  file under the target's name is the artefact the 0.43.0.0 deploy's failed
  `scp` demonstrated. Persisted after the store accepts the events, so a
  failed append re-derives the same clears next run rather than losing them.

- **The invocation shaped like production did not name its own defect.**
  `--store` without `--snapshot` is exactly the unit file someone writes
  from the old manual, and it raises alerts that never end while printing
  nothing wrong. `[NO-SNAPSHOT]` now prints on every such run, and
  `[SNAPSHOT-UNWRITTEN]` when persistence fails - loud, not fatal, because
  the degradation left behind points the safe way.

- **The manual argued for the defect.** `docs/MANUAL.md` 4.7 stated that a
  restart forgets the previous snapshot *deliberately*, which was true of
  the in-process design and would have been read as licence to deploy it.
  The paragraph now carries the ceiling argument instead, and the option
  table carries the flag.

- **A dead constant shipped with the adapter.** `_UNIT_WORD` in
  `ukrainealarm_source.py` inverted a mapping `areas.py` already owns and
  was referenced by nothing. Removed; the review records how it got in.

- **The documents said the channel was the only source in use, and since
  04:55 on the 29th that sentence described a corpse.** README's source
  table, the module docstrings, and `docs/DEPLOYMENT.md` now carry the
  D-040 state: API primary, channel collector running as the watchman for
  the publisher's return, one upstream either way, and no sentence anywhere
  reading "two sources confirm". The switchover procedure is written into
  DEPLOYMENT before its deploy, with stop conditions, so the deploy can be
  checked against it rather than remembered.

## 0.43.0.0 - 2026-08-29

**Deploy day's homework.** 0.42.0.0 was installed on the host the afternoon it
shipped, and the deploy produced its own findings: an instrument that could
not reach the only machine that matters, two readers that would not survive
the table they read growing old, a manual asserting the live path parses
nothing, and nine hours of channel silence nobody can place in a
distribution. This release is those five things and no feature.

- **`mavo attempts` - the instrument moved to where its input lives (D-038).**
  `tools/attempts.py` read the store, `pip` installs the package and not
  `tools/`, and the first attempt to run it on `vm-mavo` - one command after
  `feed_attempts` gained its first production rows - found it absent and
  undocumented. Instruments that read the **store** now ship in the wheel as
  `mavo` subcommands, where the manual audit polices their documentation
  (4.9); instruments that read the **tree** stay in `tools/`, where the gate
  runs them. The old path remains as a one-screen forwarding shim.

- **Both store readers repaired against a table with no retention.**
  `newest_page_id` runs before every fetch, inside the warning budget, and
  walked every row of the feed: 112 ms over one synthetic year. A covering
  index (`feed`, `last_id`) takes it to 0.7 ms, asserted by query plan rather
  than by timing. The measurement pass streams one row at a time
  (`iter_attempts`, latency vector aside) instead of materialising the window:
  3.6 s and ~248 MiB of dicts over the same year becomes 2.1 s, and the memory
  now scales with the latency vector rather than the row count. Both verified
  red: index removed from the schema, stream rebuilt as a list.

- **`collect` takes no lock, and now that is a decision (D-039).** The
  arithmetic - 10 s fetch deadline against a 30 s timer, `systemd`
  serialising the unit, `MAX` cursor and content-hash idempotence making the
  manual-beside-timer overlap benign - is recorded with its reopen conditions,
  so a reader who goes looking for the lock finds the reason instead.

- **F127: the manual carried two claims their own text had dated.** 4.5 said
  `parsed=0` against live content and `--stub` is the only path that parses
  anything - beside eighteen days of the host measuring `parsed=19` of 20
  every 33 seconds. Two paragraphs down, a sentence promised to stay "until
  the cursor exists", and stayed one release past the cursor. The class: a
  claim that names its own expiry has nobody watching the date; `manual_audit`
  checks transcripts and options, and a transcript that reproduces is evidence
  about the transcript. Both rewritten to the measured present with the
  history kept, exit code 7 added to a table that had been complete for every
  reader who did not use the one option production uses.

- **The flow diagram catches up two releases (DATA-FLOW 1.1).** The kind
  stream (T16) had been beside the alert stream since sprint 7 while the
  picture showed one stream; the attempt row (D-036) and the dashed
  cursor back-edge (F123) - the one exception to the diagram's
  left-to-right flow - are drawn and named, and the loss table gains the
  attempt log's row.

- **The host document reads today's host (DEPLOYMENT 1.14).** Installed
  0.42.0.0, behind by one, deploy history extended, and the migration
  paragraph converted from prediction to reading: three `[STORE-MIGRATED]`
  lines, once, no row lost, `skipped` unknown-then-zero, with the pre-install
  copy's checksum as the point of return. The dist-info mtime is owed and its
  command is in the file.

- **T82 opened: nine hours of silence with no base rate.** The 2026-08-29 gap
  was verified from three vantage points and reported correctly by the
  pipeline; whether it is the tail of the channel's ordinary distribution or
  an event, nothing can currently say. T54's declined window is on the record
  in its entry, so the deferral is a decision rather than drift.

**Store schema unchanged** - the new index is created by the store itself on
first open, silently and idempotently, on any release at or above this one.
No migration line is printed for an index, deliberately: `[STORE-MIGRATED]`
announces new *columns*, places where NULL now means "before my time", and an
index changes no answer to any query.

## 0.42.0.0 - 2026-08-29

**The cursor that could not survive a process.** 0.41.0.0 decided where the
collector's record lives; this release spends that decision on the thing it
unblocked. One defect closed that had been open since deployment, one found
while closing it, and one decision that was overdue and is topical because two
pushes are about to happen.

- **`skipped` had read `unknown` on every poll the host has ever made.**
  `TelegramChannelSource._last_id` lives on the source object,
  `mavo-collect.service` is a `oneshot`, and no two polls have ever met in one
  process on that machine. T18 was recorded done in sprint 5 at tier 3 against
  an acceptance production does not reach - and the thing it guards is the one
  failure with no error code, the twenty-message window overrunning during a
  mass alert, which is the single condition under which this product matters.
  **F123 closes.** `feed_attempts` gains `first_id` and `last_id`, `mavo
  collect` seeds itself from `newest_page_id` before the fetch, and two
  separate `main()` invocations against one store now measure the window
  between them. **The cursor is the highest id observed, not the newest row's**,
  so a refusal between two reads does not lose the window and a short page
  cannot move it backwards - a retreating cursor re-counts a window it has
  already reported and looks like a measurement while doing it.

- **One note asserted one cause for three states.** The `NOTE: skipped is
  unknown` line said "a single poll has no baseline" whether there was no
  store, no earlier bound, or a page carrying no post ids at all with a
  baseline sitting right there. The third is what a restructured or hostile
  page looks like and is the only one worth waking up for, and a reader could
  not tell it from the other two. **F126**, F44's class in the diagnostics
  rather than in the schedule. Three branches now, and the third quotes the
  baseline it has.

- **The workflow triggered on everything by accident.** `on: [push,
  pull_request]` with no filter runs the matrix on every branch and every tag;
  measured on `v0.39.0.0`, two runs over one commit. `mavo-site` refuses the
  same duplication under D-S57 and this repository did not, which made the
  difference an accident rather than a position. **D-037** names the triggers
  and **keeps the tag run on purpose**: `actions/checkout` resolves the ref it
  is given, so a tag run asks whether the tree *this tag points at* passes,
  which is the failure the "tag on the full commit hash, never `HEAD`" rule
  exists to prevent and which nothing else here can catch. **T76 closes on
  both halves of its acceptance.**

- **`tools/attempts.py` gained the count the bounds made possible.** Messages
  that passed between two pages we did read, which is a different quantity from
  seconds in which we were not looking, and it is reported beside rather than
  added to it. Pairs whose bounds are missing on either side - every row
  written before this release - are counted as uncomparable and printed, so a
  total over half the pairs cannot read as a total over all of them.

**One expression was rewritten and it was not a defect.** `_window` set its
cursor with `max(last, self._last_id or last)`. The `or` reads as a guard
against a falsy cursor and guards nothing: every input already produced the
same value. It is written out because the field is now seeded from outside the
process. Checked before rewriting rather than claimed afterwards, and recorded
in `docs/METHODOLOGY.md` under F126 as a non-defect, because a release that
quietly claims a defect number for a tidy-up is padding the register.

**Deploy owed, and it is the second migration in two releases.** A host at
0.41.0.0 gains `first_id` and `last_id` and prints two `[STORE-MIGRATED]`
lines; a host still at 0.40.0.0 gains all three at once. Either way the line
appears on the first poll and never again, and its appearing on every poll
means the migration is not sticking. **The first poll after the deploy will
report `skipped=unknown`** with the "no earlier page bound" wording, because
the store has no bound yet; the second will carry a number. A first poll that
reports a large number instead would mean the cursor was seeded from something
older than the deploy, which cannot happen and is worth checking once.

**Still not in the contract.** D-034's field waits on a host reading, for the
reason 0.41.0.0 gave and this release does not overturn.

## 0.41.0.0 - 2026-08-29

**A decision, an instrument, and a guard that would have deleted the evidence
it was guarding.** Not sprint work, and calling it that would be the drift
`TODO.md` was rewritten at 0.37.0.0 to prevent: the open tier-1 items are
counsel, conversations, a population that has not appeared and measurements on
a host, and none of them shortens by writing code here.

- **The collector left no record either invocation could read, and the tree
  held two answers about where one should live.** `feed_attempts` has held
  polls for the RSO feed since 0.38.0.0 with a schema comment calling it a debt
  this project owes itself; T66 recorded that attempt completeness for the
  channel lives in journald and in `run.jsonl`, **not in the store**. One
  question, one tree, two answers, decided per feed by which sprint wrote the
  collector. **D-036** settles it: one row per attempt in the store, for every
  feed, and the discriminator is whether anything in the product reads the
  record back rather than which feed it came from. `mavo collect` now opens the
  store before the fetch and writes a row on both paths, so an hour this
  collector was blind and an hour the channel was quiet stop being the same
  empty set of rows. **D-034's rejection of poll outcomes in the store is
  reversed there against a measured cost** - 146 bytes a row, 372 KiB a day at
  the 33 s cadence - rather than the asserted one it was rejected on.

- **The schema guard prescribed a repair that destroys what it was
  protecting.** `_refuse_an_older_schema` refused a store missing a column from
  any of four tables and named one remedy for all four: rebuild from the raw
  corpus (D-013). That restores `events` and `kind_events`, which are derived,
  and **deletes `feed_attempts` and `communiques`**, which are not derivable
  from anything - a poll attempt is a record of a moment that will not come
  again. Adding one column to the attempts table in this release would have
  made the production store unopenable and the documented fix would have thrown
  away every poll record on the host. **F124.** Derived tables are still
  refused, with the scope of the remedy stated; recorded tables gain the
  missing column, nullable and without a default, so a row written earlier
  reads NULL rather than a number nobody observed. The migration names itself
  on stdout, because a silent repair is the same class as the guard that does
  not guard.

- **Attempt completeness has an instrument.** `tools/attempts.py` reports, for
  a window, the attempts made, the attempts that refused, and the stretches
  with neither, counted separately. It refuses to infer the cadence from the
  data it is judging, and it prints the window edges as outside the table
  rather than folding them into covered time. **T66 closes on a premise it got
  wrong**: its own sentence about the store is exact for the `events` table and
  false for a table with a row per attempt. The tool has never been run against
  a window with rows in it, which is a host measurement and belongs to T40.

- **A backlog entry cited a check that does not say what it was cited for.**
  T80 rested its argument on `tests/lint_domain.py` asserting that the pipeline
  never reads its own reader; that lint forbids `mavo/` importing
  `tools.progress` and nothing more. The conclusion holds on other grounds and
  was reached by citing a check that does not support it. **F125**, class
  three, and the cheapest instance of it in the register.

- **Two of T47's three criteria are met and one of them had been met for
  releases.** `check_every_kind_is_documented` was in the gate and green while
  the task read `ready` - the third instance of **F118** after T62 and T72.
  What was missing is the assertion that naming a kind is a reporting change
  and never an alarm one: a glide-bomb or artillery night with everything an
  alarm needs except the kind reaches no rule, verified red against a missile
  conjunct with its kind test removed. Item 2 is the consumer's and this entry
  stays open for it.

**Deploy owed, and the order matters.** This release changes `mavo/` and the
store schema. The first `mavo collect` after installation migrates
`feed_attempts` in place and prints `[STORE-MIGRATED]`; that line appearing
exactly once is the check that the migration ran, and its appearing on every
poll would mean it did not. **Nothing in the contract changes**, so no consumer
coordination is needed and no schema version moves.

**Not in this release, deliberately, with the sequencing stated.** D-034's
`state.json` field is not published: it composes from rows the host does not
have until this release runs there, and shipping the field and its first
production value in one step would put an unread number on a public page. The
attempt *count* is not recorded either - it exists only inside the text of a
refusal message, and surfacing it is a `Transport` protocol change that does
not belong in the same release as a store schema change (F110 is what that
costs). T18's cursor still has nowhere two invocations can both reach it, so
`skipped` remains `unknown` on every poll (F123).

## 0.40.0.1 - 2026-08-28

**Documents only, and all three were found by reading the one document that has
left this repository against its own section 2.** None came from a failing
test. `docs/FEED-SPEC.md` is the file linked in institutional correspondence,
so a claim it makes about itself is checkable by its reader in the same
sitting.

- **The header described an apparatus the body does not have.** It said that
  the Polish sources other than the RSO stream rest on `[reported]` rows and
  are marked as such. Section 2's table has five rows and carried one marker.
  Sirens, the RCB message, the CAP interface and the announced application
  carried no marking of any kind, so a reader checking the header against the
  table thirty lines below finds the document wrong about itself. The header
  now says what is true, the table says it underneath, and neither promises a
  scheme that is not there.

- **Two totals for one corpus, three hundred lines apart, in one file.**
  Section 2 gave 60,680 messages and property Twelve gave 61,041. Both are
  real collections: 60,680 is the corpus retrieved and lost on 2026-08-09,
  61,041 the re-collection inventoried the next day, and the internal
  documents citing 60,680 are describing the design split correctly. The
  external document used the superseded total in a present-tense claim about
  what this project holds, and nothing in it reconciled the two. The remaining
  question, which total belongs in a sentence about the measurement basis
  rather than about the corpus held, is recorded rather than closed.

- **Provenance carried by a bracket rather than by a sentence.** Fourteen
  sites in a document written for readers who have no reason to know the
  convention, and the distinction those brackets carry is the one thing in it
  that must survive contact with a reader. It moved into the sentences: a
  measurement now says who made it and when, a relayed claim names whose
  description it is and states that this project did not measure it. No
  bracket remains, no claim changed owner, and the fifteen properties of
  section 4a keep the counterweight their own preamble says they need.

## 0.40.0.0 - 2026-08-26

**Three defects fixed, one logged and deliberately left standing, and all four
were found by running the code and comparing it against a document that
described it.** None came from a failing test, because in each case the suite
and the gate were green over the defect and had been for releases.

- **F120, and it is the founding defect of this repository reached through a
  clock.** `staleness_s` subtracted the newest source timestamp from `as_of`
  and `feed_state` compared the result against `valid_for_s`; a negative age
  passes that comparison. One event stamped in the future pinned the feed to
  `ok`. Measured: a store dead for seven days plus one row stamped a year ahead
  published `state: "ok"`, `observation_age_s: -31536000`, an empty `events`
  block and `source_last_message_at` in 2027 - silence rendering as calm. The
  realistic cause is not the channel but our own host: any backward drift of
  the collector's clock puts every event in the future and makes `degraded`
  unreachable. `trailing_counts` already clamped for durations, with a comment
  recording that T40 measured the two clocks disagreeing in both directions, so
  one module treated the skew as a hazard and the module deciding whether the
  picture may be trusted treated it as evidence. The freshness basis is now the
  newest stamp within `SKEW_TOLERANCE_S`, the age is floored at zero, a store
  entirely past the tolerance is `blind` rather than fresh, and the
  disagreement is published as `clock_skew_s` instead of being absorbed into
  the sign of a number. The tolerance is 120 s and is **[assumption,
  unmeasured]**; the measurement that replaces it is the negative tail of
  `latency_s` on the host, which the store already carries and nothing has read
  for this purpose. **T54 is still open**, and it is the instrument that would
  have met this.
- **F121: the corpus was read with a different text normalisation than the
  channel.** `read_snapshot_messages` stripped tags and stopped; `_strip`, which
  every live poll goes through, also turns `<br>` into a newline and decodes
  entities. Measured on one message, the divergence runs both ways: the corpus
  over-reads states, because a marker broken by `<br>` is rejoined with a
  space, and under-reads areas, because an undecoded `&#39;` breaks the tag
  pattern. They do not cancel. The reader was moved into the package at
  0.31.0.0 under the argument that a copied reader is two readers that can
  disagree, and its docstring has claimed "one reader, one answer" since: the
  move fixed the duplication and left the divergence. **This release does not
  correct the figures taken with the old normalisation, it invalidates them** -
  `kind_coverage_1h`, `kind_join_coverage_1h`, the `unmapped_tags` pile, and
  the near-miss review behind the current `KIND_MARKERS` table. T78 is the
  re-run, with the difference recorded even when it is zero.
- **F122: the manual's onboarding transcript came from a parser deleted
  twenty-eight releases earlier.** Section 4.5 printed `parsed=2 unparsed=1`;
  the tree produced `parsed=0 unparsed=3`. The fixture beside it was a page in
  the pre-sprint-7 prose format, referenced by no test, and pointed at by the
  manual as the offline smoke test - so the documented first run demonstrated a
  pipeline understanding none of its input. The same section said the command
  does not write to the store fifteen releases after `--store` shipped, and
  four options had no row anywhere. **`manual-audit` had been a gate step for
  nineteen releases and was green throughout**, because it audits the manual's
  shape and not its contents. It now executes the fenced transcripts and fails
  on an undocumented option. Execution is restricted to `mavo collect --stub`:
  every other command reaches the network or constructs an `EventStore`, which
  creates the directory it was pointed at, and a check with a side effect is a
  check that changes its own answer.
- **F123 is logged and not fixed, and the reason is sequencing.** `skipped` is
  `unknown` on every poll the host has ever made: `_last_id` lives on a source
  object, `_cmd_collect` builds a fresh one per invocation, and
  `mavo-collect.service` is a `oneshot` under a timer, so no two polls have
  ever met in one process. **T18 is recorded done on an acceptance production
  never reaches.** F27 records that the post id is the only thing making a skip
  observable, which is the defence against a mass alert overrunning the page
  window - the one condition under which this project matters. The cursor has
  to live where two invocations can both read it, which is the question D-034
  raised for the age of the last successful poll and T66 answered the other way
  for the same feed: `feed_attempts` holds exactly this for RSO, with a schema
  comment calling it a debt owed to ourselves. T80 is the decision; the work is
  one entry behind it. The acceptance test is written and held outside the
  suite, because a permanently red gate is a gate nobody reads.
- **A decision number was issued from memory and the miss is logged beside
  F123.** T80's first draft cited D-035, inferred from `decisions_recorded` in
  `STATUS.json` rather than read out of the log, which is the act D-030
  forbids. D-035 was taken at this same release by the decision that tags stay
  unsigned, so the citation pointed at a real entry about something else and
  `make verify` was green over it. `docs_audit` fails on a cited `D-` number
  with no entry and did fail the moment the citation was corrected to an
  unissued one; it cannot fail on a number whose entry exists and is about
  something else. **A referential check does not catch a semantic collision**,
  and the repair is not a better check but not reserving numbers in advance.
- **Contract**: `state.json` gains `clock_skew_s`, always present, `0.0` on a
  healthy cycle, and `observation_age_s` can no longer be negative. Schema
  stays at 3 under D-020: a consumer that ignores the field is unaffected.
- **Backlog**: T78, T79, T80 and T81 opened. T81 is the asymmetry F120's
  neighbour exposed - `mavo/kinds.py` expires an unlifted declaration with the
  reason written out, and an alert episode has no expiry at all, so an ACTIVE
  from 300 days ago is still published as `active`.
- Tests 516 to 527, coverage 96.43% to 96.44%, defects logged 99 to 103.

## 0.39.1.0 - 2026-08-24

**Seven backlog entries closed, two of them by reading rather than by working,
and the gate grew four checks that each found something on their first run.**

- **T65, tier 1, closed by D-034 on 19,761 cycles.** The duty cycle it waited
  for is 20.5% `degraded`, daily range 13.2 to 32.8 over six full days. The
  contract gains the age of the last successful poll rather than a fourth feed
  state. Option 3, the cheap one, was refused because it is **already
  implemented by the consumer as a heuristic on its own render age**, and that
  heuristic failed silently for a fortnight under F116. A downstream guess
  standing in for an upstream fact is the thing to remove. **F107 closes with
  it**; T71 is named as the prerequisite.
- **T64 closed, and its check found its own class on the first run.** A
  sentence asserting a unit's contents must sit beside `systemctl cat` or
  `systemctl show`. It fired on the cadence section, whose claim was **true**
  and unsourced - which is what the check is for. Repaired by quoting both
  timers and their drop-ins, so four files deciding how often the instrument
  runs now exist somewhere other than the host.
- **T62 closed on evidence.** Every clause of its acceptance already held. The
  entry sat `ready` through six releases over finished work. **F118**, with
  T72's wrong file list as the second instance: the backlog is gated on the
  state each entry declares and on nothing it asserts.
- **T72 closed, and the defect was not where the entry said.** Four sites wrote
  `with sqlite3.connect(...)`, which commits and does not close; neither named
  file was among them and one site is a tool, not a test. **F119.** It surfaced
  only because CI runs 3.14, where the warnings appear that 3.12 prints none
  of - the matrix as evidence rather than as policy.
- **The first draft of that repair fixed three of the four and said four.** The
  edit script raised partway down and `tools/latency.py` sat below the raise;
  3.12 could not tell, and the gate ran green over it. The 3.14 job caught it,
  and so did the fact that the failure it printed named a module containing no
  database - `pytest` attributes an unraisable to whichever test triggers the
  collector, not to the one that leaked. Both are recorded in F119 rather than
  quietly corrected.
- **T9 closed by enforcement rather than by restatement.** Its acceptance was a
  rule, and a rule nobody can fail is a preference. The floor now fails the
  gate when it drifts more than five points below the measurement, in that
  direction only, so a ratchet cannot become a target.
- **T4 closed.** `tools/adapter_lint.py` is a gate step, keyed on parsing
  external bytes rather than on `ThreatSource` - which matters, because
  `rso.py` implements no protocol and parses somebody else's JSON.
- **T63 closed by D-035.** Tags stay unsigned, with reopen conditions. One
  claim from the entry did not carry into the decision: nothing in this tree
  establishes that the Software Heritage and OpenTimestamps record exists, so
  resting on it would be F100 inward again.
- **F117's deferred check came due and was paid.** That entry gave itself a
  due date of the next release touching `tools/docs_audit.py`. The `main` row
  of the host table is now compared against `STATUS.json`.
- **And the row beside the one it enforced went stale on the next release.**
  `Behind by` said one release while the host sat two behind, inside the release
  that logged F117 for a freshness gate reading a date and not the rows under
  it. The check now **counts** the distance from `CHANGELOG.md` instead of
  reading a sentence, which is the difference between the repair and the class.
- **Four entries added from this session's readings**: the delivery stage has
  no record in our own sink (T73, tier 1), the delivery timer describes a
  cadence it stopped running (T74), a drop-in dead since it was written (T75),
  and a tag push re-running the same bytes through CI (T76).

**Not a major release, and the version says so.** A review is one reading of a
tree by somebody who does not know what they will find; `docs/reviews/README.md`
defines a major release as a change to the second component precisely so that a
release like this cannot buy itself a review document written from its own
changelog.

## 0.39.0.1 - 2026-08-24

**Four of every five composed pictures never reached a reader, and neither end
of the channel recorded it.**

- **F116. The delivery timer kept the base cadence while everything feeding it
  was tightened.** `mavo-collect.timer` and `mavo-report.service` both carry
  drop-ins taking them to 30 s; `mavo-push.timer` carried `OnUnitActiveSec=120`
  and no `AccuracySec`. Measured: 645 delivery rounds against 2,861
  compositions in a day, gaps of median 139 s and maximum 162 s against a
  nominal 120. Zero failed pushes throughout, which is why nothing complained:
  the channel was reliable and rare.
- **The cost landed in the other repository.** Payload age at the consumer
  reached roughly 190 s against a 120 s threshold, so a healthy pipeline
  rendered the sentence saying something on our side is not working. Logged
  there as F-S45; the cause is here.
- **D-033. Delivery is paced to composition rather than to a fraction of it.**
  Sixty seconds would also have cleared the consumer's threshold at half the
  connection cost. Thirty is chosen because it makes the property an invariant
  a reader can check in one sentence rather than a ratio between two numbers
  that must both stay put, and F116 is what a ratio does when one of them
  moves.
- **F117. The host-state section's freshness gate reads its date, not its
  rows.** Four of them were false across two releases while the gate passed:
  the installed version, the install time, the `main` row and the release
  distance. Re-measured here by importing the installed package through its own
  interpreter. One deploy went unrecorded and is now unrecoverable, so it is
  marked `[unknown]` rather than reconstructed.
- **The instrumentation gap is named and not closed.** `run.jsonl` carries
  `publish.interval`, `publish.cycle` and `sink.opened` and nothing naming a
  delivery. Every delivery figure above came from `sshd` in journald, which
  records the channel by accident. A delivery record belongs in this project's
  own sink and is not in this release.
- **No deploy.** Nothing changes but documentation and the version constant in
  three files, so the host stays at 0.39.0.0 and the deploy history says so
  rather than leaving it inferred. The version lives in `pyproject.toml`,
  `STATUS.json` and `mavo/__init__.py`, and this release's first draft bumped
  two of the three: `docs-audit` and `lint-hygiene` both caught it, which is
  what having the same fact in three gated places is for.

## 0.39.0.0 - 2026-08-23

**Kharkiv showed one alert for a week in which it was under alert almost
continuously, and the number was right about the rule it implements and wrong
about everything a reader takes it for.**

**F114. The alert count collapses under overlap.** `alerts_count` rises only
when an oblast goes from no raion under alert to at least one, and falls closed
only on an affirmative all-clear of the last one. Measured over eight Kharkiv
raions and a seven-day window: twenty oblast-wide alerts each cleanly cleared
count as 20; the same twenty with one raion's all-clear missing count as **1**;
forty single-raion alerts count as 40 spaced and **1** overlapping. The same
forty alerts, two answers, differing only in whether they overlap - and both
branches are the normal behaviour of an oblast under sustained attack and of a
source that closes declarations with silence.

**The count is therefore lowest where attack is heaviest**, and the consumer
shades its map from it, so the most continuously attacked oblast drew paler
than one with six discrete episodes. That is F76's failure in a new direction:
the shading stopped measuring how finely an oblast is subdivided and started
measuring how often it fell completely silent.

**`alert_seconds` and `still_under_alert`**, on `RecentOblast` and `RecentArea`,
in `state.json` and `feed.json`. The oblast figure is a **union** over
simultaneous raions rather than a sum, or it would measure subdivision again in
a new field. Clipped to the window at both edges, so a share of the window
cannot exceed one and a shading scale needs no bucket edges chosen by eye.
Clamped at `as_of`, because a source clock ahead of ours must not publish
minutes that had not happened. `tools/contract_check.py` bounds both fields
against the window they are reported inside.

`alerts_count` stays. "How many separate flare-ups" is a real question; it is
simply not the question the column was being read as.

**F115. The rationale defended a different quantity than the one rendered.**
Both folds carried *the count errs in the direction that does not understate*.
True of the alert state, false of the count, and the count is what a reader
sees. The same wrong word had travelled: `docs/WEBAPP.md` described
`recent_7d[]` as counting *declarations*, which is precisely the number F76 was
logged for removing, and the consumer's caption and its `contract_fields`
justification were copied from that row. One sentence in a contract document
became three wrong sentences downstream, in two repositories, in front of
readers. The consumer's half is F-S41 in its own log.

**F113. The index that cannot drift read an entry's prose as its status.**
`state_of` searched the whole status blob, which `ENTRY` extends to the first
blank line, so four entries declaring `` `ready` `` and carrying the note
*Moved from S8* were counted `moved` and rendered as closed. The backlog
under-reported open work by four: **24 of 70 closed rather than 28**, tier 1 at
eleven rather than ten, **S9 holding five tasks rather than three** and S11
three rather than two. `--check` was green throughout because it compares the
rendered block against the same classifier that produced it, and a
self-consistency check is not a truth check.

The first repair - reading only the first physical line - also moved T40 and
T50 and was refused on the measurement rather than on taste. A fifth instance
surfaced from the new regression: T61 declared `ready` and called itself a
decision in the same sentence, and its token is corrected.

**Fixtures, and why none of this was ever red.** `trailing_counts`' docstring
already recorded of F76 that *the regression that should have caught it used
one raion, so the mutation had nothing to bite*. That weakness was written down
and never repaired: a single-raion fixture cannot express overlap, so no
mutation of this fold could fail on it. Every fixture in
`tests/test_trailing_duration.py` carries two raions of one oblast. Six
regressions, five named mutations verified red, plus
`tests/test_todo_index_state.py` with its own.

500 tests, coverage 96.43% against a floor of 95.

## 0.38.0.2 - 2026-08-22

**Re-read the whole of FEED-SPEC this time, not just the parts the last
release touched.** Four claims did not survive it, and all four were things a
reader could have checked.

Section 5 said Ukraine publishes "exactly this". It does not. Section 3 of the
same document asks for register codes, a versioned schema, an API and a
heartbeat; what Ukraine has is a public channel with a naming convention.
Reworded to say what is actually there - considerably less than this document
asks for, published throughout the war against an adversary attacking daily,
which is the part that carries weight against the objection anyway.

Dropped the SMS reach figure. Nothing in this repository sources it and it
appeared nowhere else. The paragraph reads the same without it, which is a
fair test of whether a number was carrying an argument or decorating one.

Section 4 still carried the first-night failure rate on its own, without the
reconciliation the README and `docs/DEPLOYMENT.md` picked up at 0.36.0.0. The
number holds. What was missing was the correction behind it: a later release
pinned a much lower rate from a different window, and squaring the windows
against each other withdrew that pin as wrong by two orders of magnitude
(F109). Two documents in one repository, two answers, nothing checking between
them.

Cut "found the time to adopt a naming convention" from section 1. The header
says this document makes no claim about anyone's competence. That sentence was
one. The convention is still described, and the reader can draw the comparison
without being handed it.

Also: section 1 said the parser took an afternoon where the header says two.
The header was right.

Documentation only. No code path changes.

## 0.38.0.1 - 2026-08-22

**Documentation only, and it is an audit of the release before it.** FEED-SPEC
goes to 2.0 after being read against the evening's measurements as a document
with institutional exposure, and four of its claims did not survive the
reading.

**A date wrong by two years, in five files (F112).** The decision entrusting
the Government Centre for Security with publishing communiques is from April
2024. The tree said 2026 in the module docstring, the backlog, this changelog,
the release review and FEED-SPEC - in the one document written for the
institutions whose decision it dates. The session quoted the source correctly
in conversation and transposed it while writing the tree. Corrected
everywhere, and the corrections are marked in place rather than silent.

**"Not an open stream" was false.** Earlier editions described RSO as closed.
The stream is public XML and JSON with no token, measured by building against
it; section 2 now says so as a named correction, and says why what exists is
still not the feed the document describes.

**"Nobody outside the state can build anything" fell with it.** Restated as
what the measurement supports: alerting is absent from the place where the
state publishes data as data, and what exists lives outside the catalogue with
no contract underneath.

**Property sixteen withdrawn.** It generalised a lesson from this project's
own network configuration into an ask of publishers. The measurement stands;
the rank did not. A stub records the withdrawal openly, and what survives is
filed consumer-side, where it belongs.

Also tightened at 2.0: the date parameters are documented for the search
interface rather than the XML path and the text no longer implies otherwise;
the "all"-scope finding carries the charitable reading and the criticism lands
on unstated rather than on deliberate; the category sample names which 156
messages it was; STATUS.json's note now names which keys are hand measurements
of the live endpoint rather than gate output.

## 0.38.0.0 - 2026-08-22

**A communique reaches a table of its own, and reading the endpoint corrected
four things this repository believed.** `mavo rso` polls the Polish
civil-warning feed, stores communiques keyed on content digest, and logs every
attempt whether or not it succeeded. Communiques go to their own table: a
different author, a different scope and a different lifetime from an alert, and
a shared `state` column between them is F25 expressed in SQL.

**`wszystkie` is not all, measured.** The five published categories hold 461
distinct communiques and share none; the endpoint's own all-scope returns 156
and omits `stany-wod` without a word anywhere. The collector walks the category
list. A single-address default would have read a third of the feed with no
signal that it had.

**`totalItems` counts the page, not the total**, so `Page.total_items` is now
`Page.items_on_page` and nothing derives a page count from it. Pages 1 and 2
both reported 20 against 156 across the same data. The stop condition is an
empty page, returned with status 200.

**The docstring's claim that this feed never carries RCB was wrong.** Two
objects share the abbreviation: the statutory SMS, which has no feed and is not
in RSO, and the nationwide communiques, which that body has published into this
feed since April 2024. So the reader does read them, some of the time, and
cannot tell when, because no field names an issuer.

**An index on a missing column pre-empted the schema refusal.** `CREATE INDEX`
inside the same script as `CREATE TABLE` raised `OperationalError: no such
column` before `_refuse_an_older_schema` could name the version and the remedy.
Tables, then the column check, then indexes.

**The attempt log distinguishes a refusal from an empty page.** Null items
where the poll never found out, zero where the publisher had nothing. Without
it an hour with a dead collector and an hour with a quiet country are the same
empty table, and no care at rendering time recovers a distinction that was
never written.

FEED-SPEC 1.9 adds three properties, the first three drawn from a Polish source
rather than a Ukrainian one: a category belongs in the record, reachability is a
property of the consumer and publisher together, and a parameter the server does
not honour must be refused rather than accepted. F111 records the five counters
this session read as measurements of something they did not measure.

T68 removed from the backlog: the rendering surface is the operator's decision
and the entry was bookkeeping claiming to be a gate. T67 carries the endpoint,
its provenance, and what remains.

## 0.37.0.3 - 2026-08-22

**T69 closes on its binding reading, and the reading demotes the estimate it
shipped on.** Refusal rate on `vm-mavo` over 24 h 2 m: 24 of 2628 attempts,
0.9% against the 4% threshold, with exact three-way agreement between starts,
finishes and failures - the divergence check F110 taught this task to carry.
F109 stays closed. The retry rescued 23 of 47 first-attempt refusals: 49%
success, which excludes the 65% lower bound seven observations had suggested -
refusals are correlated at the one-second timescale, and the retry halves the
rate rather than eliminating it. Documentation only; no code path changes.

## 0.37.0.2 - 2026-08-21

**`docs/WEBAPP.md` stops naming the consumer's current version, after lagging
it a fourth time.** Revision 3.2 pinned `mavo-site` 4.41.0.0 from a dated read;
the consumer shipped five releases the same day and reached its host that
evening. The header now states the address and the fact that the consumer
versions itself, and any consumer version below is a dated measurement rather
than a claim about today. A cross-repository pin has no gate on this side to
keep it true, so the pin goes rather than the count going to five. No code
path changes.

## 0.37.0.1 - 2026-08-21

**Three corrections the operator called, all documentation, none cosmetic.**

- **The western hand-check sentence was false and is rewritten everywhere it
  appeared.** The README said no western area has ever been hand-checked. On
  2026-08-18 the operator read the page against the channel while eight
  western raions were under alert - the check this product exists for, on the
  population it exists for. What the tree lacks is the *record*: the by-hand
  verdicts were never written down, and the worksheet built for that night
  holds questions without answers. Every site now distinguishes the check
  (done once, as testimony) from the recorded rate (absent, T36), and the
  claim this repository stands on is "counts as done what it can show" rather
  than "never happened". Three README sites and the licence-disclaimer
  paragraph updated; T36 and the S12 criterion unchanged, because the
  instrumented sample is still the thing they wait for.
- **The README latency paragraph traded machine precision for prose.** Days
  with a decimal, second-exact percentiles and a message count to four digits
  read as an instrument talking; a reader gets the same decision-shaping
  facts from "half within about twenty seconds, inside a single poll" and "the
  slowest hundredth takes several minutes". The exact figures live in T40
  beside the caveats they need - including the two-cadence mixture that makes
  second-level precision misleading in a summary. Deliberate imprecision,
  chosen where precision would overstate what is settled.
- **The same README paragraph still said S9's seventy-two-hour clock was
  running.** It closed on 2026-08-20 with zero restarts. Rewritten to the one
  remaining clause, the unwritten 8a row.
- **Every mermaid diagram audited against the tree; five carried
  discrepancies.** `ARCHITECTURE.md` showed the pre-S7 source list: no
  `rso.py`, an alarm tier attributed to S7, and "pattern table scores 0 of
  20" thirteen sprints after the table was replaced - two prose sections
  carried the same era and are rewritten with both eras kept. `MOBILE.md`
  drew a `mavo watch` daemon that never shipped (D-031); the diagram now
  shows the timer-plus-oneshot collector and the report loop, with the
  correction dated in the header. `MVP.md`'s two sprint diagrams said S9's
  window was running. `WEBAPP.md`'s flow gained the push cadence. The
  README's own pipeline showed snapshots on the live path; they are an
  opt-in side branch and the diagram now says so.
- Document versions bumped where markers exist: MOBILE 1.4, WEBAPP 3.2.

## 0.37.0.0 - 2026-08-21

**The documentation catches up to the machine.** A week of field findings -
F108 through F110, a withdrawn pin, a closed hypothesis, a reopened one, two
deploys and a withdrawal - lived in session logs and a defect register while
the operational documents went on describing 2026-08-17. No code path changes;
one CI line.

- **`docs/DEPLOYMENT.md` is rewritten from readings, not reconciled.** The
  installed-package table carried two answers in one document (0.32.2.0 and
  0.32.7.0) and the repair is structural rather than numerical: the table is
  now the newest reading, a deploy-history table below it is every reading
  including 0.36.0.0's withdrawal after fourteen hours, and the two share no
  rows. Host state measured 2026-08-21, by symbol and digest.
- **Three sections that did not exist and each earned its place this week:**
  the network the host actually has (no external IPv4, an egress black hole
  that doubles the cost of every fallback, a public site the host cannot
  reach and must not probe); files staged in `/var/tmp` because `/tmp` lost a
  snapshot for reasons excluded one by one and never established; and
  counting refusals without repeating F110 - three counts that must
  reconcile, because a rate computed from any single token measures that
  token's printer.
- **The release-order table's tag row now says assert-then-tag**, because on
  2026-08-20 the assertion caught a hand-pasted hash that was the wrong
  commit before a tag existed, and the old row's advice began after the
  mistake.
- **T39 reverses one of its own closures.** The 600-packet probe it asked for
  ran: 0% ICMP loss at 99.8% power, 10.7% TCP failure in the same window, and
  the collector clean at its own cadence through both. Packet loss is closed;
  the rate-limit hypothesis, closed on 2026-08-11 by an n=10 probe with no
  power against a metered window, is **reopened**. The entry also records
  that step 4 was taken before steps 2 and 3, against its own ordering, and
  what that cost.
- **T40 carries the two-cadence caveat**: the distribution's first day and a
  half was taken at ~141 s, D-027's thirty seconds is true only from the
  drop-in's mtime, and the median is a mixture until the 8a row says so.
- **F109's entry records its reopening and the probe that moved the cause.**
  T69 carries the 0.36.0.1 anchor, 08:52:36 UTC, and the re-verified refusal
  path.
- **T71 and T72 opened**: a `collect.attempt` sink through the machinery
  `report` already has, argued from what this week cost to count by grep; and
  `filterwarnings = error` as recorded debt with its fifteen unclosed handles
  named as the work.
- **CI gains 3.12.** The comment beside the matrix claimed the development
  version was covered and the matrix did not contain it, so every "gate
  green" in a release note was a reading CI never took. One line; the claim
  and the matrix now agree.
- `TODO.md`'s "Where the project is" is rewritten at its own rule, version in
  the first sentence, with the sentence `todo_index` reads left intact and
  the reason written beside it.
- **The README's field-findings section still said the pinned figure stands.**
  0.36.0.0 withdrew the pin in `docs/DEPLOYMENT.md` and left the README
  paragraph that had been corrected *towards* it at 0.33.0.2, so for one day
  the two documents disagreed in exactly the way the audit at 0.33.0.2 was
  built to prevent. Rewritten, with the history of both corrections kept in
  place, and the rate-limiting closure in the same section reversed to match
  T39. The intro above the three findings now says two were corrected, one
  twice.
- **Every address in the tree is `mavo.org.pl`.** The README linked the
  temporary sslip.io address in two places and promised a domain that has
  existed for days; `docs/WEBAPP.md`'s header claimed `mavo-site` 4.12.0.0 at
  that address while 4.41.0.0 runs at the domain - the third time that header
  lagged the consumer, and its own lag count now says three. `docs/
  DATA-FLOW.md`'s transport paragraph carries the F109/F110 shape: every
  failure becomes the one refusal, a silent connect costs 2 s, a connected
  request is never repeated.

## 0.36.0.1 - 2026-08-21

**Hotfix. 0.36.0.0 killed 168 polls with a traceback and this session read the
resulting silence as a quiet network.** F110.

- **`connect_within` resolved without a `type`.** `socket.getaddrinfo(host,
  port)` returns `SOCK_STREAM`, `SOCK_DGRAM` and `SOCK_RAW` for each family:
  six entries for a host with an A and an AAAA record. The loop walked them
  all. `connect()` on a datagram socket returns immediately because there is
  nothing to negotiate, so what came back looked open, and `ssl.wrap_socket`
  refused it with `NotImplementedError` - a `RuntimeError`, caught by nothing
  in this package.
- **Latent from 0.28.1.0 and reachable from 0.36.0.0.** F98 spent the whole
  deadline on the first attempt, so the loop always broke on an exhausted
  budget before a second entry. F109's two-second cap left eight seconds
  behind. The bug was one release old the moment it stopped being unreachable.
- **What it cost, measured over 14 hours on the host**: 1,539 starts, 1,371
  finishes, 168 exits at `1/FAILURE` where the contract says `3`, and **not
  one `[UNREACHABLE]` line**. A refusal count over that window read zero. The
  rate had not moved at all: 168 of 1,539 is 10.9% against 9.9% the day
  before, so **F109 is reopened and T69 is not met**.
- **Three repairs.** `resolve_stream` asks for streams only; `_attempt_one`
  refuses a non-stream candidate, because the resolver is an injectable seam
  and a fix in the default protects the production path alone; and `fetch`
  maps **any** exception to `SourceUnavailable` with the type named in the
  message. The old tuple survives as `RETRYABLE` and now decides only what is
  worth a second attempt, where being narrow is correct.
- **The F109 regression could not have caught this.** It handed
  `connect_within` two addresses and made both `SOCK_STREAM`, because that is
  what its author believed the resolver returns. A fixture arranged from the
  implementation's belief rather than from the interface - the class this
  repository logs repeatedly, this time in a test written the same day. The
  new regression passes a datagram address deliberately, and a second test
  asserts against the **real** `getaddrinfo` that the six-entry premise still
  holds, so it cannot decay into testing a stub.
- Five regressions, 471 tests. Nothing else changed.

## 0.36.0.0 - 2026-08-20

**A pinned failure rate was wrong by two orders of magnitude, and the release
that "corrected" the README six days ago corrected it towards the wrong
number.** F109. `docs/DEPLOYMENT.md` carried 0.076%; the measured rate is
9.7% to 10.6% across three journal windows and four live probe series. The
older README sentence, "roughly one poll in eight", was closer and was
replaced at 0.33.0.2 by a pin that read F98's timeout bound as a frequency.

- **How the pin was built.** Numerator counted over seven days, denominator
  over nine, quotient described as a rate. Its denominator is within two per
  cent of the count of *successful* collections in the whole journal, which is
  what made it look plausible.
- **A refusal does not print `Finished mavo-collect`.** It prints
  `Failed to start` with `status=3`, so every count of polls taken from
  `Finished` lines has been a count of successes wearing the name of attempts.
  This is also what makes the S9 window close: 7,076 successes plus 774
  refusals is 7,850 attempts over 259,200 s, a 33.0 s cadence against a
  measured median of 33.0 s.
- **The failure is a SYN that goes out and is not answered.** `time_connect`
  zero, no bytes. Three explanations excluded by measurement rather than by
  argument: DNS (40 probes with resolution skipped refused at the same rate as
  40 with it), the missing IPv4 route (20 consecutive fetches all chose the
  AAAA record), and path MTU (a black hole there completes the handshake and
  stalls on transfer). **Which side drops the packets is `[unknown]`**, T70.
- **`CONNECT_BUDGET_S = 2.0`.** Every successful connect measured took 23 to
  55 ms, so two seconds is thirty-six times the slowest success and cannot cut
  off a connection that was going to work. It replaces paying the whole fetch
  budget for silence.
- **One retry, and only when the connection was never established.** A request
  that arrived may have been acted on, so repeating it would be a decision
  about the far side rather than about our own timeout; that every fetch here
  is a `GET` is not the reason it is safe, because a `GET` that arrived is
  still a `GET` that arrived. Attempts share the outer deadline, and no retry
  is made without room for a whole connect budget.
- **The estimate is seven observations and is labelled as seven.** 7 of 7
  retries connected; the one-sided 95% lower bound on retry success is 65%,
  putting the repaired rate between 1.1% and 3.7%. T69 carries the measurement
  that closes it, and F109 reopens rather than T69 closing if the host reads at
  or above 4%.
- **An F98 regression was preserved rather than adjusted.** The test asserting
  that a deadline is spent across addresses instead of repeated now names its
  connect budget explicitly, so the new cap cannot quietly retire the old
  invariant to make the new feature pass.
- **A test's clock stub held exactly two readings** and F109 reads the clock a
  third time to decide whether a retry still fits. Unbounded after the first
  reading now. Noted rather than only fixed, because that stub encoded how many
  times the code under test was believed to call `time.monotonic`.
- Nine regressions on the new behaviour. T69 and T70 opened.
- **Observed and not repaired:** `test_the_elapsed_figure_distinguishes_a_fast_failure_from_a_slow_one`
  patches `urllib.request.urlopen`, which stopped being the seam at 0.28.1.0.
  It passes because the real resolver fails on `example.invalid`, not because
  of the mock it installs. It tests the right thing for the wrong reason and
  reaches the network to do it.

## 0.35.0.0 - 2026-08-20

**Three claims that were maintained by hand and drifted, each now maintained by
the gate.** No runtime path changes. The pattern across all three is one
sentence: a check can only see what it was told to look at, and each of these
had a check beside it that was looking somewhere else.

- **A defect could be cited and never registered.** F108 was written into this
  file at 0.33.0.1 and never into `docs/METHODOLOGY.md`, and nothing failed:
  `check_defect_count_is_pinned` counts entries in the register and compares
  them against `STATUS.json` and the README badge, so three artefacts agreed
  about a number while the newest defect sat outside all of them. A count
  cannot notice an absence it was never told about. The new check reads the
  changelog and asks the register, which is the direction a citation travels.
  F108's entry is written. **F14, F17, F18, F28 and F29 are cited here with no
  entry** and are named in a frozen list rather than reconstructed: the
  releases that cited them are dated, the defects were real, and inventing
  what they said from the number alone would be fabricating a record in the
  one file whose worth is that it does not.
- **A badge's alt text could disagree with the badge.** It did, for a release:
  427 in the image and 410 in the words beside it. `check_badges_match_the_pins`
  reads the shields.io URL and not the text, and alt text is the only version
  of the figure a reader with images off ever gets. Compared after decoding,
  because the first attempt compared the raw path and reported every badge with
  a space in its label, and a check that cries on a clean tree is removed by
  whoever is trying to ship.
- **Nothing measured how precise this documentation pretends to be.** 288
  figures carry two or more decimals. `lint-precision` counts them per document
  against a ceiling that may fall and may not rise. It counts rather than
  judges because the class is not decidable from the shape: `0.076` and `7.84`
  look identical and only one is noise. Counts keep every digit, ratios whose
  digits are the claim keep them, and statistical output keeps three decimals
  where the reader is checking the sums. The README's own latency paragraph is
  swept: 7.84 days is 7.8, and 22.7, 109.7 and 266.7 seconds are 23, 110 and
  267.
- **The ceilings were first seeded from the wrong scan.** An early pass had
  used a pattern that also matched fragments of version strings, so
  `docs/METHODOLOGY.md` was recorded at 212 where it holds 81. Caught because
  the tool measured the tree instead of trusting the number. Same class as
  F102 and F104 and the fourth instance this week.
- **The release order after F108 could not be executed.** apply → add → verify
  → manifest fails at `verify` whenever a release adds a file, because
  `manifest-completeness` lives inside it. Measured twice while shipping
  0.34.0.0. `docs/DEPLOYMENT.md` now carries apply → add → manifest-write →
  verify → manifest → commit → tag, with what each step prevents.
- T40, T42 and T46 carried no state and the backlog index had been printing
  that as a defect in the entries for weeks. T40 is `ready` with the row
  waiting on T66, T42 is `moved` to `mavo-adsb`, T46 is `ready` and partial.
- Eleven regressions on the three new checks, each planted red before being
  read green.

## 0.34.0.0 - 2026-08-20

**A reader for the Polish civil-warning feed, and no decision about where it
renders.** RSO publishes XML; RCB publishes nothing, because it is not a
publication system. The reader has no `poll`, no store and no caller, which is
the position `ukrainealarm.py` holds and for a related reason: a module that
can be dropped into the collector by accident makes a product decision by
default.

- **The feed reports nothing in two shapes and this project has a rule for
  neither.** `<latitude></latitude>` is present and empty; `valid_from` on a
  road message is absent. An adapter testing presence reads the first as a
  value. Both now read `None`, and the collapse is deliberate: inventing a
  difference between them would be a claim about the publisher's intent that
  nobody has measured.
- **An unparseable page is not an empty page.** Damaged bytes, an oversized
  body and a doctype all refuse. An empty page is a real answer on a quiet
  day, so it must not also be the answer to a question we failed to ask. The
  doctype guard is there because `xml.etree` is documented as unsafe against
  entity expansion and this feed has never carried one, so refusing the
  construct removes the class rather than bounding it.
- **Timestamps arrive with no offset and are not converted in the parser.**
  `to_utc` takes the zone from its caller and refuses an hour the zone maps
  twice. A silently chosen offset is wrong for one hour of one night a year,
  which is the error profile nobody ever finds. `rso_alarm` stays text for the
  same class of reason: reading it as an integer asserts an ordering of
  MSWiA's severity levels that is undocumented and unverified here.
- **A row without an identifier is dropped and counted on the page.** A caller
  reading only the list cannot otherwise tell a short page from a damaged one.
  Same distinction as `gaps` against `unobserved` in `mavo-adsb`.
- Nineteen regressions. T66, T67 and T68 opened; **T66 existed in a handover
  and not in this file**, which is how a task can be discussed for a day and
  still not be work anybody agreed to.

## 0.33.0.2 - 2026-08-19

**A full read of `README.md` against the tree. Seven claims were stale and six
of the seven understated the project, which is the asymmetry `METHODOLOGY.md`
recorded and the first time it has been checked deliberately rather than
noticed.**

- **The measured-claims list disagreed with the badges in the same file.** It
  said 170 tests, 12 attacks and 96.90% coverage while the badges and the
  numbers table said 427, 13 and 96.61%. `docs_audit` checks the badges and the
  table; nothing checked the prose list, so one document contradicted itself in
  three places across many releases. The mutation bullet said one attack of
  eleven is unverified, where it is one of thirteen, and did not say that the
  current run kills 12 of 12.
- **The tests badge's alt text read 410 while the badge itself read 427.** The
  gate compares the shields.io URL against `STATUS.json` and does not read the
  text beside it. Corrected; the wider fix is not attempted here, because a
  lint for alt text is a different change from a documentation release.
- **"Four sprints from beta" was written while S8 was open.** S8 closed on
  17 August, so three stand between here and beta, and they are named.
- **"Fourteen sprints have landed, `STATUS.json` still records nine, raising it
  would assert three more."** Fourteen minus ten is four. The field lists S0
  through S9, which is ten entries, and the sentence did its own arithmetic
  wrong while being about the danger of rounding a count.
- **"Roughly one poll in eight fails" is a pre-F98 measurement, and
  `docs/DEPLOYMENT.md` has pinned 0.076% since the fix.** Two documents in one
  repository held figures two orders of magnitude apart, and the README held
  the worse one. Both are now stated with their windows, together with the two
  readings taken on 2026-08-19 that came out at 6.9% and 13.4% - and with the
  reason those two are not an estimate: the windows were chosen because the
  store had gaps in them, which is selection on the outcome. What they do
  establish is that the failures cluster.
- **T36's paragraph described a drawn sample waiting to be scored.** T36 was
  retyped at 0.32.9.0 as blocked on a population that has not appeared and
  moved to S12. A sample about areas near the border cannot be drawn from
  nights on which those areas were quiet.
- **The 2026-08-18 western raid is recorded as an observation and not as a
  check.** Eight western raions across four oblasts, both contract files
  preserved from the public address while it was happening, the first time this
  instrument has been watched doing the job it exists for. Reading a preserved
  payload back with a script compares the instrument's output against the
  instrument's own reference tables, so agreement there is guaranteed by
  construction. The snapshot is a frozen claim; it becomes evidence when the
  channel's own messages are put beside it by hand.
- **`tools/western_worksheet.py` builds that comparison and answers none of
  it.** One row per western area, nearest first, with `area_ok`, `time_ok` and
  `distance_plausible` empty, the snapshot's sha256 in the header, and the
  raion's own name resolved from the register, because `state.json` carries the
  oblast's name and the channel names raions. `--score` refuses a partially
  filled sheet and prints no pooled rate: eight rows carry neither a rate nor
  an interval, and a percentage over eight rows would end up in a sentence
  where it read as the correctness of the instrument. What eight rows can do,
  which neither the 2026-08-10 sample nor T36's fifty can, is judge intervals
  that reach the border; the 2026-08-10 sample judged intervals 700 to
  1,000 km wide, where an error of tens of kilometres is invisible.
- **Two duplicated horizontal rules removed.**
- **No runtime path changed**, and nothing is deployed. S9 closes
  2026-08-20 11:02:06 UTC.

## 0.33.0.1 - 2026-08-19

**F108. Two releases in two days shipped a manifest that did not describe the
commit, and the gate that exists to catch exactly that passed both times
because the files it was missing were invisible to it.**

- **`check_manifest.py` reads `git ls-files`, so an untracked file is not a
  file.** `--write` omits it, `--completeness` then holds against a list that
  does not contain it, and `make verify` goes green. `git add` follows, the
  file becomes tracked, and the manifest is already wrong one commit before
  anybody looks. Every check in that module shared the blind spot, so no
  amount of running them in a different order would have found it.
- **This is the second occurrence in two days and the first one was fixed by
  hand.** `5626e790` failed CI on 2026-08-17 and `bb85ec5` corrected it with a
  commit whose entire content was rewritten digests. That fix restored the
  state and left the mechanism, so the mechanism ran again at 0.33.0.0 and
  produced two failing runs, on `main` and on the tag. A rule enforced by
  remembering to type the commands in the right order is a preference, and
  this is the sixth confirmed instance of that in this repository.
- **The perimeter is widened by exactly one step.** `completeness` now also
  fails on a file that is present, not ignored, and not yet tracked - the one
  condition under which every other check in the file passes while being wrong
  about the next commit. `--exclude-standard` keeps `.venv`, `.gate` and the
  outreach artefacts invisible, which is the reason the wider check is safe to
  put in the gate at all.
- **The failure message now names the ordering.** `git add` first, then `make
  manifest-write`. The reverse writes a manifest that cannot see the new file.
- **Verified in both directions:** the check fires on a planted untracked file
  and clears when the tree is clean. A check that only ever passes is not a
  check, which is the same rule the fixtures in 0.33.0.0 were rewritten under.
- **`v0.33.0.0` stays on origin, failing.** Deleting a published tag to hide a
  red run would make the history lie about what was released, and this
  repository already carries two stated tag debts rather than reconstructed
  ones. The tag is real, the run is real, and this entry is why.
- **Still not deployed.** S9 closes 2026-08-20 11:02:06 UTC.

## 0.33.0.0 - 2026-08-19

**The consumer has no geometry below the oblast, so a distance at raion
granularity cannot be computed downstream at all. The producer now publishes
it, and the question of what an oblast-level interval would have meant is
withdrawn rather than answered.**

- **`recent_7d` gets no distance, and that is the decision.** The open contract
  question asked whether an oblast interval should span all its areas or only
  the ones that alerted. Both are wrong in the same way: the lower bound comes
  from one raion and the upper from another, so the interval describes no
  single place while carrying the same field names as the per-area interval
  that describes exactly one. Two quantities under one name, one line apart in
  the same payload, and a reader with no way to see it. The block stays a pure
  count per oblast.
- **`recent_7d_areas[]` in `feed.json`.** The same window at raion
  granularity, nearest first, with the interval copied from the same
  `border_km.csv` row the live picture reads. The weekly sentence and the live
  sentence are therefore comparable by construction rather than by the
  consumer's assumption.
- **`nearest_7d` in `state.json`, 241 bytes.** The page needs one sentence in
  its headline and the block it reduces travels in the other file. Placement is
  measured, not argued: the full block is 10.2 KiB for the west and 35.5 KiB
  for every area the map knows, against a `state.json` of **13,150 bytes**
  polled every thirty seconds on `vm-mavo` [measured, 2026-08-19]. Putting the
  block in the polled file would have grown it by 78% to 270%. The placement is
  asserted by the gate, not left to a comment.
- **The count is `episodes`, never `alerts_count`.** Summing the per-area
  counts across an oblast reproduces exactly the number F76 was logged for:
  one western episode lights every raion at once, so the sum measures how
  finely the oblast is subdivided while wearing the costume of how often it was
  attacked. A consumer reaching for the familiar key now gets a `KeyError`
  rather than a plausible number. Asserted twice, in the regression and in the
  contract check.
- **Three invariants restated rather than inherited.** `trailing_areas` keys on
  the area, so nothing it does follows from what was proved about a fold keyed
  on the oblast: UNKNOWN does not close an episode, an episode overlapping the
  window's left edge counts once wherever it opened (F85), and an area the
  register cannot resolve is dropped rather than folded into a neighbour.
- **Eleven mutants, eleven killed** - six against the fold, five against the
  contract check. Renamed key, UNKNOWN closing an episode, the F85 cutoff
  applied as a filter, unknown distance sorting first, the block copied into
  the polled file, the reduction taken from the far end of the order, and the
  oblast block growing a distance field.
- **One mutant survived the first attempt and the fixture was the reason.** The
  ordering test built a table where *no* area had a distance, so there was
  nothing for the unknown to sort against and the assertion passed whichever
  way the comparison went. Rewritten against a table where one area has a
  distance and one does not, which is the only shape in which the two orderings
  are distinguishable. Sixth logged instance of a fixture whose shape made the
  thing under test unable to fail, and it is recorded here rather than fixed
  quietly because the count is the finding.
- **Not deployed.** The S9 unattended window closes 2026-08-20 11:02:06 UTC and
  a deploy resets it. Tagged and pushed only.

## 0.32.10.0 - 2026-08-19

**The trailing block crossed the contract for eleven releases with no key set
behind it, and the granularity it is published at was written down nowhere a
gate could read.**

- **`recent_7d` had no `REQUIRED_*` tuple.** `REQUIRED_TOP` asserts the block is
  present; nothing asserted what is inside it. Every other block in the payload
  has had its keys checked since v3. A rename of `alerts_count` would have
  reached the consumer intact, and the consumer shades a whole oblast from this
  layer, so the failure mode is a repainted map rather than an empty list -
  which is the harder one to notice. `REQUIRED_RECENT` now checks the three
  keys, that the join field is a register slug and not a display name (F74, one
  block over), that the count is a positive integer, and that a null close is
  null rather than absent.
- **One entry per oblast is now asserted rather than assumed.** Two entries for
  one oblast would let a consumer sum them, and the sum is the F76 number: how
  finely an oblast is subdivided, rendered as how often it was attacked.
- **`areas` is per raion and `recent_7d` is per oblast, and nothing said so.**
  The two blocks were readable as one vocabulary at two resolutions, which they
  are not: an oblast is the parent of the areas, not a coarser measurement of
  the same place. A check now fails if an identifier appears in both key
  spaces. Documented in `docs/WEBAPP.md` beside the fields rather than in a
  decision nobody joins on.
- **The check's own fixture could not fail two of its assertions.** Every
  trailing entry it produced carried `last_alert_ended_at: null`, so a payload
  incapable of ever emitting a timestamp would have passed the null-or-string
  check. The fixture now opens and affirmatively closes one episode inside the
  window, in an oblast neither live area occupies. Fifth logged instance of a
  fixture whose shape made the thing under test unable to fail (F44).
- **Five mutants, five killed**, run against `mavo/report.py` before the entry
  above was written: renamed key, display name in the join field, close never
  published, zero count, duplicated entry.
- **No runtime path changed.** `mavo/` is untouched; the diff is one gate tool
  plus documentation. Deliberate: the S9 unattended window closes
  2026-08-20 11:02:06 UTC and a deploy would reset it.

## 0.32.9.0 - 2026-08-17

**S8 closes, a sixth sprint is added after beta, and the accuracy claim this
project rests on is stated as unverified in one place a reader cannot miss.**

- **S8 closed on an amended criterion, recorded as amended**, the way S7 did.
  The report composes, `mavo report` runs, the `state.json` contract ships and
  the distance column is verified three ways at 0.04 km between simplifications
  and 1.1 km against an independent geometry.
- **The hand-checked accuracy sample is withdrawn from S8, not met.** It was
  carried there as an engineering blocker and it is not one: `docs/MVP.md`
  types its blockers and says access and decision blockers do not shrink when
  code is written, and **this one shrinks for nobody.** The sample is drawn
  from western areas under alert, roughly 3.5% of what the channel carries,
  and it cannot be drawn from a population that has not appeared. T36 is
  retyped `blocked-external` and moved to S12. **A classification error, not a
  standard lowered.**
- **S12, and it ships no code.** The verification sprint: a hand-labelled
  sample from western rows with its Wilson bound, the whole chain observed once
  end to end during a real western episode with the latency measured rather
  than modelled, the distance column checked against areas that actually
  declared, and the staleness machine observed crossing on a real host under
  real load. **Beta means the thing is built. Finished means it has been shown
  to work on the case it exists for, and this project can reach beta by working
  and cannot reach finished by working.**
- **The western asterisk**, in `docs/MVP.md` section 7 and anchored so it can
  be linked. Every accuracy figure in this repository was measured on eastern
  areas. The sample behind them is twenty messages from twenty-six minutes of
  one afternoon, 0 errors with a Wilson upper bound of **16%**, and that bound
  is what "0 errors" is worth at n=20. **Nothing in the paragraph is a wish for
  the event**: the honest position is that the central accuracy claim is
  unverified, will stay unverified while western Ukraine is not attacked, and
  that this is the best of the available states.
- **Two mermaid diagrams in section 7a**, the second a progress bar. Read as
  **two of five met**, not as a percentage: sprints are ordered by dependency
  and not sized by effort, and a percentage would be a number nobody measured.
  S9's block is amber and it is one hour into seventy-two.
- **T37 and T47 move to S9**, because a closed sprint holding open tasks
  misreports both. `tools/todo_index.py` refused the release until they moved,
  which is the check doing the job the S7 tolerance entry exists to avoid
  needing.
- **The index knows S12.** Without it a task assigned there falls into
  `unassigned` and the tier and sprint guarantees stop covering it, which is
  T62's shape one row down.

## 0.32.8.0 - 2026-08-17

**Three corrections and one amendment. No code changes and no host contact:
everything here is a claim that was wrong, or a rule settled while it was still
free to settle.**

- **D-032 amends S9's exit criterion inside its own window**, which is a shape
  this project treats as a defect elsewhere, so the reasons are argued rather
  than assumed. 72 hours of **uninterrupted collection**, every cycle accounted
  for and every pause named, plus at most **two planned restarts of the report
  loop**, each reported as its own segment. `mavo-collect.timer` is untouched
  for the duration because its continuity *is* the measurement. The original
  clause said only "72 hours unattended" and **was written before the collector
  had run at all**; it survives on a reading found afterwards - three nights is
  the minimum at which time-of-day separates from night-to-night variance, and
  ~8,640 cycles bound the unexplained-gap rate at 3.5e-4 by the rule of three -
  and neither was the reason it was written. **Settled while nothing needs a
  restart**, because a rule decided at the moment it becomes expensive is
  shaped by what its author wanted then. The entry records that the amendment
  is convenient for the author, since convenience is a reason to distrust it.
- **F106. `MAVO_LOG_FILE` was on `mavo-report.service` all along.** 0.32.7.0
  stated here that it sat on the collector and belonged on the loop, and
  scheduled a `systemctl edit` to move it. Drawn from reading one unit and not
  the other. **Third instance of one mechanism in one session** - F102 about
  the host, F104 about the CLI, this about a unit file - each in a document
  whose subject is the previous one. The count is the finding: **naming the
  mechanism did not stop the next conclusion being decided by proximity of
  evidence.** F103 loses its second fault: the variable was on the right unit
  and unread, which is one fault, not two. The tag stands. **T64** proposes the
  check that generalises from three instances rather than one: a claim about a
  unit quotes `systemctl cat`.
- **F107. A measured quiet renders as a degraded instrument.** `feed_state`
  comes from the age of the newest **event**, so ten minutes without a change
  of alert state gives `feed=degraded` while the collector polls successfully
  every 33 seconds and the channel answers. **A successful poll with no state
  change is a measured quiet, not an absent observation**, and the report
  cannot see the difference because the store holds events and not poll
  outcomes. The project's central rule inverted: not silence rendered as calm,
  but calm rendered as a broken instrument. **Frequency is an anecdote and is
  labelled as one** - 13 `degraded` against 5 `ok` over eight minutes - and the
  S9 window is what settles it. **T65** carries the decision and three options,
  each with its cost. F107 ships open and closes when it holds the number.
- **The first thing the new run log was used for was a defect nobody had
  noticed in the thing it instruments.** That is the argument for T23 that
  T23's own entry never made.
- **`staleness_s` was a false alarm and the fault was in the query.** The
  contract carries `observation_age_s` and `source_last_message_at`; a
  `dict.get()` on a key that does not exist returns `None`, indistinguishable
  from a null, in a project whose whole subject is that distinction. No defect
  in the product. Recorded because the reading was published as an open
  ambiguity and closing it silently would leave the open one standing.
- **`docs/DEPLOYMENT.md` records the 0.32.7.0 deploy with its evidence**, the
  measured run-log growth (443 bytes per cycle, 1.28 MB/day, first rotation at
  ~6.6 days, ceiling 48 MiB), and the S9 window with its start and end. The
  window **ends before the first rotation**, stated as a thing it does not
  test.

## 0.32.7.0 - 2026-08-17

**S9 was described as five open tasks. Three of them were already running in
production. This release closes them, records why nobody knew, and adds the one
check that would have caught it.**

- **T60 closes and its premise was false.** The entry said `vm-mavo` ran
  pre-0.28.1.0 code with F98 undeployed. Read on 2026-08-17: 0.32.2.0,
  installed **2026-08-14 18:13:09 UTC**, `connect_within` present in the
  installed module. **The journal makes it a boundary rather than a
  correlation**: the last fetch over 15 s was 20.08 s at 18:12:34, thirty-five
  seconds before that timestamp, and all 366 events over 15 s in the entire
  journal fall before it. The fourteen timeouts since are all between 10.01 and
  10.16 s. Verified by a symbol, not a version string, and through the
  interpreter `ExecStart` names rather than the system one.
- **No deploy was needed, measured rather than assumed.** The host is three
  releases behind and none of them changes an executable line.
- **D-027's caveat is discharged.** n=2619 intervals over 24 hours: min 30.06,
  p50 33.00, p90 35.00, p99 35.01, max 36.06, against a configuration ceiling
  of 36. The one-hour figure taken on 2026-08-14 holds at twenty-four times the
  scale. **T27 closes** on the same measurement; `RandomizedDelaySec=5` has been
  deployed since 2026-08-11 while the backlog said `ready`.
- **T25 closes as D-031**, six days after a deployment answered it. Timer plus
  `oneshot`, not a daemon, with the consequence T25 could not have known
  written down: nothing holds state between polls, so **M0 is a new unit rather
  than a flag on this one**.
- **T24 closes on reading the suite.** Its acceptance was met at 0.23.0.0 by two
  named, mutation-covered tests. No new work; the entry was four months of
  releases behind the code.
- **F103. T23 is not the task it said it was.** `mavo.obs.from_environment` has
  no caller anywhere in the package; `mavo/report.py` uses `RunLog` only as the
  type of a parameter nothing passes; the production unit sets
  `MAVO_LOG_FILE=/var/lib/mavo/run.jsonl` and **no such file has ever existed**;
  `docs/OBSERVABILITY.md` shows the variable beside `mavo watch`, a subcommand
  that does not exist. Every observation point reports healthy - unit set,
  document written, module at 98% branch coverage - and nothing is connected.
  T23 retitled, raised to tier 1, and given an acceptance clause that did not
  exist: **a test that fails when nothing writes.** The variable stays, named in
  `docs/DEPLOYMENT.md` so its silence is not read as a quiet log.
- **F102, and the direction is the finding.** Three stale claims about the host,
  and with F100 and T24 that is five in one session. **Every one understated
  the project.** F98 was deployed and we said it was not; the cadence was
  measured and a handover said it was an estimate; jitter shipped and the
  backlog called it ready; the consumer mapped `kyiv` and this repository said
  in bold that it did not. The discipline that refuses to round completion up
  has no counterpart refusing to round it down, and an underclaim is stable,
  cheap and flattering. The one claim that ran the other way - that tags here
  are signed - came from a handover, the one artefact with no gate at all.
- **The gate now holds the freshness of a claim it cannot verify.**
  `docs/DEPLOYMENT.md` carries `Host state measured: YYYY-MM-DD` and
  `check_the_host_claim_is_no_older_than_the_release` fails when that date falls
  more than fourteen days behind the newest CHANGELOG date. Compared against the
  release rather than the clock, so an old commit stays green forever and the
  question is asked at the only moment anyone can answer it. **The check cannot
  verify the content and does not pretend to.**
- **`docs/METHODOLOGY.md` gains "The drift, and where its boundary is".** Not a
  defect entry: the answer to why there were six. Every stale claim crossed a
  boundary - to another repository, to a machine, or to a handover - and none
  was about this package's own code, because those are checked eleven ways
  before they can be committed. The perimeter is `git ls-files` and it is drawn
  correctly; the repair is never "check the far side" but "hold the part of a
  crossing claim that stays on this side": its version anchor, its date, the
  symbol that proves it rather than the number that asserts it.
- **`docs/DEPLOYMENT.md` records how to read the host without lying to
  yourself.** `journalctl -u <unit>` without membership of `adm` returns the
  operator's own empty journal and exits zero. The same query under `sudo`
  returns 77,162 lines. That zero is the project's own central error committed
  against its own machine, and it was committed during this session.

- **T23 closes, and the belief that it needed M0 first was wrong (F104).**
  `mavo report --watch --json` **is** the loop, it runs on the host as
  `mavo-report.service`, and `publish()` has accepted a `log: RunLog | None`
  since the sink shipped at 0.23.0.0. The repair is one argument at one call
  site. D-031's first draft said M0 needed a new unit; that was inferred from
  `Type=oneshot` in a unit file with the CLI unread, in the same session as
  F102, whose subject is claims made without measurement. **Proximity of
  evidence decided the conclusion and the conclusion was written in the
  register of a settled decision.**
- **The tests found what the wiring alone would not.** The only `log.line` in
  the loop was `publish.interval`, emitted before sleeping, so a cycle that did
  not sleep - the last of every run, every run ending on a write failure - left
  no trace: **the record of the loop was a record of its pauses.** A
  `publish.cycle` line now carries feed state, `as_of` and both counts, with
  `skipped` absent rather than zero, because this loop reads a store and has no
  window to have missed.
- **The first version of the T23 test was a test of the constructor.** It
  asserted the log file was non-empty and passed against a tree with the wiring
  removed, because `RunLog.__init__` writes its own retention line. It asserts
  on `publish.cycle` records now. Both attachment tests are verified red
  against the unwired tree, which is the whole reason this defect is closed
  rather than moved.
- **`MAVO_LOG_FILE` is on the wrong unit as well as unread.** It sits on
  `mavo-collect`, the `oneshot` poller, copied from a documented invocation for
  `mavo watch`, a subcommand that does not exist. The run log belongs to
  `mavo-report.service`. `docs/DEPLOYMENT.md` carries the deploy order -
  package first, unit second - and the two commands that are the only evidence
  the sink is attached, because the whole of F103 is that every other indicator
  reported healthy.
- **This is the first release in the series that changes an executable line**,
  so production needs it. S9's clock starts at the restart: 72 unattended hours
  and the first end-to-end latency distribution, neither compressible and
  neither written up before it exists.

**Not repaired, and named rather than implied.** Nothing asks at release time
which backlog entries a release closed. That question would have caught T27 and
T60 many releases earlier. It belongs with `tools/release.sh` and is not here,
because a check that asks a human a question is a preference until it can fail.

## 0.32.6.0 - 2026-08-17

**F101. A control shipped one release ago produced the behaviour it forbade.**

- **The manifest check is split, and the split is the point.**
  `tools/check_manifest.py` asked two questions in one command, second in
  `verify`. The first edit to any tracked file after 0.32.5.0 made the gate
  unrunnable, because the digest of an edited file disagrees with its entry,
  which is what an edited file is. The only way past was `make manifest-write`,
  and that tool's own error message forbids running it for that reason.
  **Completeness** - every tracked file listed, nothing listed untracked -
  survives an edit and stays in `verify` as `manifest-completeness`.
  **Digests** describe a commit, so `make manifest` leaves the gate: it runs in
  the release chain, on the detached worktree where the tree is clean by
  construction, and in CI after the push, which is where a release that skipped
  regeneration becomes visible to somebody other than whoever forgot.
- **The placement is held by a test that reads the `verify` line of the
  Makefile.** A test of the functions alone stays green if the digest target
  comes back to the gate, which is the regression this is about. Verified red
  by putting it back.
- **Why five red cases were not enough**, recorded rather than glossed: every
  one was release-shaped - file added, file removed, content changed on a clean
  tree, manifest absent, no repository. None was an edited tree with the gate
  being run to find out whether the edit is sound, which is the state the
  operator is in most of the time. The suite reproduced the author's workflow
  and the author's workflow was the unrepresentative one. **Coverage of a
  control's inputs is not coverage of its placement.**

- **T63. Tags are annotated and unsigned, and a document said otherwise.**
  Measured across five tags spanning the project: none carries a signature, no
  key exists on the operator's machine. The 0.32.5.0 release attempted `git tag
  -s` on the belief that signing was the practice here and failed loudly, which
  is the only reason the belief was checked. The belief came from a document
  about this repository rather than from the repository, which is F100's class
  turned inward. Filed as a decision: signing is cheap to start and expensive
  to start badly, and a signed tag in the middle of an unsigned series is a
  question rather than an assurance.

## 0.32.5.0 - 2026-08-17

**Backlog truth. Three numbers in this repository were wrong while the gate
reported that pins held, and the reason was the same each time: a check that
could not see the thing it counted.**

- **T62. The identifier parsers admit a letter suffix.** `TODO.md` held 61
  `## T` headings and `tools/todo_index.py` reported 59, because `T8a` and
  `T8b` did not match `^## (T\d+)\.`; `docs/DECISIONS.md` held 29 `## D-`
  headings and `STATUS.json` pinned 28, because `D-012a` collapsed into
  `D-012` inside a set. The citation resolver was `\bD-\d{3}\b` and could not
  match a suffixed number at all, so a dangling citation of `D-012a` was not
  reported wrong, it was not seen. Both patterns widened, the index
  regenerated, `decisions_recorded` re-derived. Five tests, each verified red
  against the narrow pattern. **Both figures had to be counted by hand to be
  found**, which is what a generated index exists to make unnecessary, and it
  is why this is the first item in the release rather than merely in it: every
  other count here is produced by a tool that could not see the whole file
  until this landed.

- **`tests_passing` and `coverage_percent` are read from the gate's own run.**
  `check_measured_block_is_recomputed` re-derives the two fields that are
  outcomes and says in its docstring that the rest stay typed claims. That was
  honest and the uncovered fields drifted anyway: the pin said 96.17 while the
  gate's coverage step reported 96.22, and the README badge repeated the stale
  figure. `make coverage` now writes `.gate/coverage.json` and `.gate/tests.xml`
  and `docs-audit` reads them, so the numbers come from the run rather than
  from a second computation or a keyboard. **A missing artefact fails rather
  than skips.** The test count is compared against the *collected* count, not
  the passed count: one test skips where `/proc` is absent, so passing is 397
  on macOS and 398 on Linux while collected is 398 on both, and a pin that
  changes with the operator's laptop cannot be enforced in CI. Failures and
  errors are checked separately, because a collected count alone would let a
  red suite satisfy a green pin.

- **`MANIFEST.sha256` is checked, and `shasum -c` was not enough.** That
  command answers one of the two questions and is silent about a file the
  manifest never listed. Measured before the repair: **23 of 137 listed hashes
  disagreed with the tree and 13 tracked files were absent from the manifest
  entirely**, among them `tools/check_no_private_artifacts.py` and
  `tools/vocab_gaps.py`. The second figure had never been counted, and it is
  the weaker failure precisely because nothing reported it.
  `tools/check_manifest.py` reads `git ls-files` as truth, covers both
  directions, and is in `verify`. Regeneration is `make manifest-write`, a
  release step; running it to make the gate green is the same act as moving a
  tag. **`docs/ARCHITECTURE.md` no longer implies tamper evidence**: the
  manifest sits in the repository beside the files it lists, so whoever can
  change a file can change its line. What it detects is accident, and the
  entry now says which accidents.

- **F100. A correction about another repository, in the present tense, stale
  for eleven of its releases.** The F74 entry recorded a sentence asserting
  without measurement that the consumer mapped `kyiv`; the repair was to check,
  find it false, and say so. Correct on 2026-08-10, false from the consumer's
  next release, and still standing in bold at 0.32.4.0 in the paragraph that
  exists to explain why a claim about another repository must be measured.
  Read against `mavo-site` 4.27.1.1 on 2026-08-17: the alias is present with a
  test. The passage is restated with both measurements, both dates and their
  version anchors. **The convention this makes explicit: a statement about
  another repository carries the version it was read against, or it is not
  written.** No check enforces it, and that is stated in the entry rather than
  implied.

- **T44 closes against evidence on both sides.** The consumer carries
  `SLUG_ALIASES`; `docs/WEBAPP.md` now names the slug pair, which was the half
  owed here. A task that exists because a claim was made without measurement
  does not get closed by another one.

- **T51, T52 and T53 leave this backlog.** Site work: layers and their byte
  budget, three languages, layout and theme. They sat in the producer's tier-2
  list while nothing on the side that would do them was tracking them at all.
  A new `moved` state takes a task out of this repository's open count without
  claiming it is finished, because nothing here can observe that. **The text
  travels to `mavo-site`'s `docs/ROADMAP.md` and no copy stays**: a mirrored
  entry is F100's shape, two descriptions of one thing with one of them going
  quiet. **The cost is named rather than hidden**: between this release and the
  consumer's next, the full text of those three entries lives in neither
  repository. It is delivered alongside this release as a transfer artefact and
  the gap closes when `mavo-site` ships it.

- **T12 says what it is not.** Its acceptance is hashing the ukrainealarm offer
  PDF; `tools/contract_check.py` exercises the `state.json` schema. One word in
  common, and an entry that can be closed against the wrong evidence will be.

- **The prose under the generated index is rewritten, with its version in the
  sentence.** It described 0.19.0.0 to 0.19.4.0 as "the last four releases" and
  was still saying so thirteen minor versions later. The block above it cannot
  drift by construction; this part can, did, and is what a reader reaches
  first.

- **The README gives the address it has been claiming.** It has said "deployed
  and publicly reachable" since 0.28.x and "the page is public" in the FAQ,
  without a link, which asks a reader to take on trust the one claim they could
  check in a second. The link carries the fact that it is an IP-derived
  hostname on one small VM and dies with the address.

**Not in this release, and named rather than folded in.** A `claim_lint` rule
enforcing the F100 convention: a lint written in the same hour as the defect it
targets encodes the instance rather than the class. Until it exists the
convention is a preference, by this repository's own standing test.

## 0.32.4.0 - 2026-08-17

**The vocabulary gap was assumed, then measured, and the assumption was
wrong.** The kind table holds eight stems, and a list of twenty-five plausible
additions was proposed from general knowledge of the war: specific missile
designations, carrier aircraft, launch phrasing, direction, count. Measured
against the corpus, every one of them recovers zero messages, and only two
occur in 61,041 messages at all, eight times between them. The real residue is
122 messages, 0.2% of the corpus, and reading them shows they are all-clears
carrying continuation lists, which name no means because there is none to
name.

- **`tools/vocab_gaps.py`.** Sizes the gap, ranks candidate stems from the
  corpus rather than from memory, and costs a proposed stem in three columns:
  what it recovers, what it collides with, and what it touches outside the
  population it was proposed for. It isolates the kind layer from the area
  layer deliberately: `classify_kind_message` also resolves an area, so a
  message naming a clear means over an unmapped tag would otherwise be
  counted as a vocabulary gap when it is an area gap with a different repair.
- **The ceiling is now measured, not assumed.** Join coverage is 0.187 over
  the whole corpus and does not move with the join window - 1 hour and 24
  hours both give 0.187 - so `DEFAULT_KIND_TTL` governs nothing that was
  attributed to it. 52,589 messages carry an alert state and 7,428 carry a
  kind marker: roughly four alerts in five will never have a declared kind,
  whatever the parser does. `docs/METHODOLOGY.md` labelled the regime split as
  speculation pending this measurement, and this is the measurement.
- **`docs/FEED-SPEC.md` 1.6 -> 1.8.** Property twelve, the classification
  ceiling, which is a property of a source and belongs in a specification for
  one. Thirteen, a null's meaning stated per field, and a second field where
  absence encodes a second fact - with the corollary that a field nobody
  reads is untested contract surface. Fourteen, an aggregate publishes its
  denominator as a field beside it, not in prose.
- **README.** The alert path as a mermaid diagram, and a section naming the
  second purpose of the project: the specification is written from having
  built against the data, not from having read about it.

## 0.32.3.1 - 2026-08-15

**Three task identifiers had been issued twice, the index could not see it,
and the release that fixed it was tagged over a red gate.**

- **A count is blind to identity.** `TODO.md` carried fifty-eight entries
  under fifty-five distinct names: `T56`, `T57` and `T58` each named two
  tasks, one opened in 0.32.0.0 or 0.32.1.0 and one that had held the number
  for months. Every number in the generated index stayed correct throughout,
  because fifty-eight entries with fifty-five names still total fifty-eight.
  Completeness and uniqueness are different questions and only the first had
  a check.
- **What it cost is not tidiness.** `docs/DEPLOYMENT.md` says a thing is
  tracked as `T57` while the changelog closes a different `T57` four hundred
  lines away, so a sentence naming a task named two. The number was issued
  from memory rather than derived from the file, which is the mechanism of a
  version typed at tag time.
- **Resolved by precedence, recorded as D-030.** The entry that held a number
  first keeps it; the three opened in 0.32.x become `T59`, `T60` and `T61`,
  and the references in `CHANGELOG.md`, `docs/DEPLOYMENT.md`,
  `docs/METHODOLOGY.md` and `docs/reviews/0.32.0.0.md` move with them.
- **`check_identifiers_are_unique` runs before the index comparison**, because
  a colliding identifier makes every later message ambiguous. Verified red on
  the tree as it stood and green once the three were renamed.
- **The fifty-eight is the parser's count, not the file's.** `TODO.md` holds
  sixty headings; the entry regex is `^## (T\d+)\.` and does not match `T8a`
  or `T8b`, so two open tier-2 tasks are outside the index, outside the new
  uniqueness check and outside the tier and sprint checks. A check for
  uniqueness that cannot see a suffixed collision is the same shape one level
  down. Recorded as T62 rather than repaired here, because widening the regex
  renumbers nothing but does change every count this release quotes.
- **0.32.3.0 was tagged over a red gate.** That commit carries the rename and
  the check and does not carry this record. `make verify` had already stopped
  at `lint-hygiene: CHANGELOG top entry 0.32.2.0 != pyproject 0.32.3.0`, and
  the assertion before the tag read a clean worktree and a version string,
  neither of which can see a failing gate. The tag stands: deleting it would
  remove the evidence rather than the defect. Logged as F99.
- **And that defect entry was first numbered F80**, over an entry that had
  held the number since 0.21.2.0, in the release whose subject is an
  identifier issued from memory rather than read from the file. The pin
  agreed throughout, because eighty entries under seventy-nine names still
  total eighty. `check_defect_identifiers_are_unique` in
  `tools/docs_audit.py` now runs before the count it was hiding behind,
  verified red against the collision and green after the rename to F99.

## 0.32.2.0 - 2026-08-14

**A category is not a kind, written down before the assumption gets made a
third time.**

- **D-029.** `api.ukrainealarm.com`'s `type` is a category of alert: air,
  artillery, street fighting, chemical, radiological. `AIR` covers a drone, a
  glide bomb, a cruise missile, a ballistic missile, a MiG-31K takeoff and a
  threat from the sea under one value, so the one question a reader has - what
  is coming - is exactly the one it does not answer. It will not resolve
  `ThreatKind` and no enum member is added because that API has a matching
  category.
- **The assumption was made twice** before anybody read what the values mean,
  because a category and a kind are the same shape: a short enum on an alert.
  The fixtures made it worse: all five in `tests/test_sprint13.py` carry
  `"type": "AIR"`, invented by their author. Being right by coincidence looks
  identical to being right by measurement.
- **`TYPE_TO_KIND` is complete and honest.** Four of five values map to
  `unknown` and that is the answer, not a gap. Provenance is `[reported]` from
  three independent descriptions, and `tools/api_kind_compare.py` prints the
  returned vocabulary so the entry can be upgraded to `[measured]` or reopened.
- **`docs/FEED-SPEC.md` 1.6, property eleven: a category must say what it does
  not distinguish.** One sentence per category from the publisher costs
  nothing and removes a consumer error no care on the consumer's side
  prevents. The consumer's half is harder and is stated with it: **a category
  must never be rendered as a closed set of the kinds it might contain.** This
  project came close to drawing three icons beside an alert whose kind was
  never declared; three icons assert "one of these three", which the source did
  not say. Prediction in the form of iconography, the same failure as a bearing
  arrow.
- **CHEMICAL, NUCLEAR and URBAN_FIGHTS get no member**, and the reason cuts
  both ways. A `ThreatKind` member exists when the channel names the thing and
  the schema cannot hold it - the criterion `ARTILLERY` states about itself
  after F71. Whether this channel names them is unmeasured: if it does not, the
  members are unreachable; if it does, those messages are being discarded now
  and it is a defect rather than a request. A corpus count decides it.

## 0.32.1.0 - 2026-08-14

**Two items that were living in a handover file outside version control.**

- **T60: production runs older code than `main`, and nothing here said so.**
  The collector on `vm-mavo` was last installed before 0.28.1.0, so F98 is not
  deployed and its fetch timeout means 20 s per resolved address rather than
  10 s for the whole fetch - measured at 20.1 s in the journal on 2026-08-13.
  `docs/DEPLOYMENT.md` described F98 as a repair and nothing recorded that the
  repair was not on the host. Measurements are being read off that host and
  written into this repository, which is why this is tier 1 despite changing no
  code.
- **`docs/DEPLOYMENT.md` 1.4 gains a state, not just a shape.** A table of what
  is installed against what `main` holds, and the rule the handover paid an
  hour for: the version string is not evidence of an install, because a
  reissued archive under an already-built version number makes `pip` report
  success against a host running different code. Grep the installed module for
  a string the release added.
- **T61: S7 against T31, T33 and T34.** The tolerance in `todo_index.py` is
  visible, reasoned and self-removing, and it is not a decision. Either the
  `MVP.md` row is amended again or the three tasks are reassigned; whichever,
  it gets a `DECISIONS.md` entry. The third outcome, tolerating it
  indefinitely, is what the task exists to prevent.

## 0.32.0.0 - 2026-08-14

**Two instruments for the question the map keeps answering with "unknown", and
a correction to where that question was filed.**

- **`tools/unmapped_tags.py`, P1.** `tag_map.csv` holds 127 rows built from the
  design window, 48,540 messages over 99 nights. The corpus is 61,041 over 118
  days, so tags appearing only outside the window are absent from the map **by
  construction**. This reads `AreaTable.resolve_all`'s second element across
  the corpus and reports what those tags cost: how many distinct ones, how many
  messages, and how many of those messages carry a kind marker that the join
  therefore never sees.
- **`docs/METHODOLOGY.md` filed the artillery near-misses under T34, and T34 is
  a different population.** T34 is the 321 design-window messages carrying **no
  tag**. `Загроза артобстрілу` over `Покровська територіальна громада` carries
  a tag the map does not hold. No task covered that, so the work looked
  scheduled and was not. Corrected, and T59 opened.
- **`tools/api_kind_compare.py`, P4.** Compares the API's `alert_type` against
  the join's `kind` over the same oblasts. It refuses the framing that would
  make it valuable and wrong: the API, `alerts.in.ua` and the channel share one
  upstream, so this is two parsers over one text. Agreement is not
  corroboration; disagreement is the finding, because at least one reader is
  then wrong about a message that can be read.
- **The corpus reader moved into the package.** `read_snapshot_messages` was
  local to `kind_coverage`; a second tool needed it and `tools/` cannot become
  an importable package without failing `check_single_namespace`. Copying it
  would have made two readers that can disagree about what the corpus contains
  while both report confidently. Seven regressions pin it, five mutants
  verified red - one of which survived the first attempt because the fixture
  reached the wrong guard, which is this repository's recurring shape and is
  recorded as such.

## 0.31.0.0 - 2026-08-14

**A gate whose scope had stopped covering what it promised, and a count that
agreed only with a copy of itself.**

- **The egress lint scanned half the tree.** `docs/DEPLOYMENT.md` section 2
  states the egress inventory "completely" and says a lint fails the build if a
  second module acquires reach, "which is what makes the table above checkable
  rather than aspirational". `network_reach_is_one_file` scanned `mavo/` only,
  so `tools/` - which the `Makefile` calls "inside the net", and where half of
  STATUS.json's measured numbers are produced - was outside it. Nothing had
  slipped through; the scope was narrower than the claim. Widened, and verified
  red against a planted import on both sides.
- **`decisions_recorded` was not counted from the decision log.**
  `defects_logged` has been derived from METHODOLOGY and cross-checked against
  the README badge since 0.6.0.0. Its sibling was compared against a README row
  and nothing else, so two hand-typed numbers agreed with each other. Both said
  27 against a log holding 25 entries.
- **`D-025` is cited and does not exist.** `docs/WEBAPP.md` gives it as the
  reason publication went ahead without T6, the legal position, and says the
  reason "is in the decision entry". There is no such entry, and none for
  D-023 either. The new check names D-025 in `CITED_WITHOUT_AN_ENTRY` rather
  than deleting the citation, and fails if the entry appears or if the citation
  goes away, so the finding cannot rot in either direction. **Resolving it is
  the operator's, and it is the strongest claim in this repository resting on
  the weakest evidence.**
- **D-027's outstanding measurement is taken.** One uninterrupted hour after
  `AccuracySec=1s`: 107 intervals, all 31 to 36 s, mean 33.06 against a nominal
  30 plus 5 of jitter, against 33 to 60 s before. The drop-in's stated
  mechanism holds and the margin in that entry is a bound rather than an
  estimate.
- **D-028, the ADS-B sampler.** Sixty seconds, raw state vectors rather than
  derived landings, eight days of retention, and a row per poll attempt beside
  the observations so a dead sampler and a quiet sky are not the same empty
  set. Collection only; D-019 still governs publication and is unchanged.
- **`docs/FEED-SPEC.md` 1.5.** Two properties from the same week, both learned
  by building rather than by specifying: nine, that a consumer facing a feed
  with no heartbeat owes itself an attempt log, with the rule that a failed
  poll records null and an empty one records zero; and ten, that a metered feed
  must state its meter, because otherwise the consumer's own coverage is
  unknown to the consumer.

## 0.30.0.0 - 2026-08-13

**T40's instrument: how late the channel is, measurable at last.**

- **`tools/latency.py`.** Reads `ts_source` against `ts_ingest` across both
  streams in the store and reports the distribution T40's acceptance names:
  median, p90, p99, max, count, window, with the poll interval printed beside
  them.
- **It refuses a window under seven days.** The acceptance asks for a week, and
  a distribution over one afternoon is an anecdote with percentiles on it. This
  repository already owns one of those and the defect log says what it cost.
  `--allow-short` prints anyway, marked `NOT A T40 MEASUREMENT`.
- **It never calls the lag the channel's latency.** What is measured is the
  source's delay plus the web view's plus our own poll interval, and only the
  third is known. The upstream figure is reported as an upper bound and carries
  an `[inference]` label.
- **Negative lags are reported rather than clamped**, because a post received
  before its own timestamp is two clocks disagreeing, which is a finding about
  the instrument and not an outlier to be tidied away.
- **Percentiles are nearest-rank**, so every printed figure is an observation
  that happened rather than an interpolation between two that did.
- **A naive timestamp is dropped, not assumed to be UTC** (F61's class), and a
  store where every row is naive is a refusal rather than an empty report.
- `docs/CHANNEL.md` gains section 8a: the instrument, the three properties that
  decide what the number will mean, and the empty table waiting for the row.
  Until that row is filled, the argument that thirty seconds is a defensible
  poll interval rests on an unmeasured assumption about the term it is compared
  against, and the section says so.
- Eleven regressions. **The measurement is not in this release**: it needs a
  week of a live collector, which is a host and a calendar rather than an
  afternoon of typing.

## 0.29.0.0 - 2026-08-13

**A documentation pass, and the README learns to speak to two readers.**

- **The README opens for a reader who is not an engineer.** Five new sections
  before the thesis: what the system does in a minute, one alert followed from
  the channel to a line on a map, what it will not do, a glossary of the terms
  the rest of the document uses without introduction, and the questions people
  actually ask. Nothing below them changed and nothing in them softens a claim:
  the status line, the unmeasured western correctness rate and the defect log
  are stated in plain words as plainly as they are stated in technical ones. A
  reader who stops after the glossary has an accurate picture rather than a
  flattering one.
- **`docs/WEBAPP.md` catches up with the consumer, and says it fell behind
  twice.** It described `mavo-site` 4.1.0.0 while the site had shipped through
  4.12.0.0 and been publicly reachable since 2026-08-12. Its "what gates
  publication" section listed three blockers as open; two of them are not, and
  publication went ahead with the third open under D-025. The section now
  records what happened rather than what was planned.
- **`docs/DEPLOYMENT.md` records what actually runs.** Thirty seconds plus
  jitter under D-027, the timer measuring from activation with an `AccuracySec`
  default larger than the interval it paces, and the measured consequence that
  a failed fetch costs its own wall clock rather than one interval.
- **The check that does not exist is named in the file that needs it.** Nothing
  fails when `docs/WEBAPP.md` falls behind the consumer, and it has now done so
  twice. A weaker but honest check is proposed there; it is not built, and
  saying so in the document is the minimum a rule without a gate check earns.

## 0.28.2.0 - 2026-08-13

**Sprint status stops being three documents' opinion.** Review R-4 of the
0.23.1.0 archive found `STATUS.json` counting nine sprints shipped, `TODO.md`
declaring S8 partial and open, and `docs/MANUAL.md` speaking of sprint 6 in
the future tense.

- **`shipped_sprints` is now `sprint_test_files`.** F93 established six
  releases ago that the field means "a regression file exists" and not "the
  sprint met its exit criterion". The reconciliation stayed in the defect log
  while the misleading name stayed in the file a reader opens first.
- **`todo_index --check` fails when the plan and the backlog disagree.** The
  sprint TODO declares open cannot be one `docs/MVP.md` gives a closing
  window, and a sprint the plan closes cannot still carry open tasks.
- **One real disagreement is named rather than resolved by this release.**
  MVP.md closes S7 while T31, T33 and T34 still carry it. Whether the row is
  amended or the tasks are reassigned is a decision, and the frozen list that
  holds it carries the reason and is itself checked: an entry that stops being
  a disagreement fails the gate rather than aging into an exemption.
- **The sentence the check reads is load bearing**, so rephrasing it fails the
  gate instead of quietly disabling the check.

## 0.28.1.0 - 2026-08-13

**The ten-second timeout took twenty seconds, twice, on the production host.**

- **F98: `timeout_s` bounded each socket operation, not the fetch.** `urlopen`
  hands the value to the socket, where the connect, the TLS handshake and the
  read are each allowed the full amount, and `socket.create_connection` applies
  it again to every resolved address. The collector host is IPv6-only, so the
  address that cannot work is tried at full price first. The number now names a
  deadline for the whole fetch: `connect_within` spends one budget across the
  addresses, and the connection hands the read whatever the connect left.
- **The diagnostic that would have caught it had been correct for two
  releases.** T55 put the elapsed time in every refusal at 0.26.0.0. The
  evidence was in the journal; the question "does the bound hold" was not being
  asked of it.
- **D-027 carries a correction rather than a rewrite.** Its deciding
  arithmetic - two failures costing 90 seconds against a 600-second staleness
  threshold - assumed a failure costs one interval. It costs its own wall
  clock too, and that wall clock was double the constant. The decision survives
  with a smaller margin, and the entry now says that the margin is an estimate
  until the host reports a measured cadence.
- **What is still unbounded, stated rather than discovered later:**
  `getaddrinfo`. Bounding a resolver needs a thread inside the network seam,
  which is a larger change than this defect justifies.

## 0.28.0.0 - 2026-08-13

**A second view of the same alerts, built as a measuring instrument and unable
to become a source. And the poll interval drops to thirty seconds.**

- **`mavo/sources/ukrainealarm.py` reads `api.ukrainealarm.com`.** It has no
  `poll`, does not implement `ThreatSource`, and its reading has no
  `content_hash`: the only way it reaches `state.json` is if somebody writes
  that adapter deliberately, and the module docstring argues with them first.
  **The API and the channel share an upstream**, so two of them agreeing says
  the views agree and nothing about whether the origin is right. Any sentence
  reading "two sources confirm" would be false.
- **What it is for, and neither number exists today.** End-to-end latency from
  a state change at the source to a rendered report, which is T40 and one of
  two things between here and beta. And coverage: how many alerts the API
  reports that the parser did not, and the reverse, which no amount of
  hand-labelling produces because a labeller reads the same messages.
- **The region vocabulary had to be reconciled.** The API appends a word the
  channel's hashtags do not; joining without stripping it produced an empty
  slug for every region, which would have reported the parser missing
  everything - the most flattering possible error for the API and the most
  damning for the thing being measured.
- **Kyiv city gets no oblast, on purpose.** Inventing an administrative
  mapping here is what F90 and T44 exist to prevent.
- **A record the adapter cannot read is kept and marked**, never skipped: a
  coverage measurement whose denominator quietly shrinks flatters whichever
  side it was built to test. A missing timestamp is `None` and never `now`,
  for the same reason.
- **The architecture check earned its place.** The first version opened its
  own urllib connection and `test_the_network_seam_is_one_file` failed in the
  same run. `Transport.fetch` gained an optional `headers` argument instead,
  so the API key goes through the one seam and travels in a header rather than
  in a URL, where it would reach every proxy log on the way.
- **D-027: the poll interval goes to thirty seconds.** The floor on
  channel-to-render latency halves from about sixty seconds to fifteen, and
  more importantly a run of two failures now costs 90 seconds of blindness
  instead of 390 against a 600-second staleness threshold. Ten requests in
  fifty seconds all returned 200 when measured, which is evidence about a
  burst rather than a sustained rate, and the entry says so. **The unreachable
  rate is the number that would reopen it**, and T55 made that readable a
  release ago.

## 0.27.1.0 - 2026-08-13

**D-026: beta stops depending on anyone asking for it, and the status
paragraph stops describing the operator's private correspondence.**

- **The beta definition loses its middle clause.** It read "delivering to
  people who asked", written when the only imagined delivery was a push to two
  named phones. The site has been publicly reachable since 2026-08-12; who
  visits it is not a property of the instrument and does not shrink by writing
  code. Beta is now the reporting instrument, live, with its correctness and
  latency measured and published.
- **T11 still gates push delivery**, and `docs/MVP.md` section 3 keeps it
  there. Waking somebody's phone at three in the morning requires that they
  asked; a page they chose to open does not. The two were one clause because
  the project once had one delivery path.
- **The README status paragraph no longer mentions who has or has not been
  contacted.** That was the operator's correspondence, not a property of the
  code, and a public repository is the wrong place for it.
- What still blocks beta is unchanged and is stated in the same paragraph:
  correctness measured on western areas (T36) and end-to-end latency as a
  distribution (T40).

## 0.27.0.0 - 2026-08-13

**T46, partial: a message shape the parser had been failing on every poll for a
day.**

- **`КАБ напрямок Краматорськ` was unparsed roughly seven hundred times.** Two
  in every twenty-message window, on the production host, from 2026-08-11
  until somebody read the journal. It carries a kind marker, no declaration
  word and no alert state, so it failed the declare test and was counted
  rather than resolved - honest and lossy at once, which is what the unparsed
  counter exists to make visible.
- **`напрямок` joins the declare markers**, which is narrower than what T46
  proposed. That entry offers treating a munition's name as a declaration in
  its own right and warns it would classify summaries and after-action
  reports; a direction is a word about something in flight now.
- **The inversion ordering was re-checked rather than assumed**, as T46
  demands: lifts are evaluated first, verified by reading and by a regression
  that puts the new marker inside a lift message.
- **The fixture is verbatim from the production journal**, line break
  mid-word included. A fixture written from the parser's expectations is the
  failure class this repository has logged five times, and this message is the
  reason the marker exists.
- **Status of the marker: [assumption, unmeasured].** One day of live evidence
  says the shape exists and recurs; it says nothing about prevalence across
  118 nights or about false positives. T45's acceptance applies.
- Four mutations verified red: the marker removed, the declare test moved
  ahead of the lift test, the one-kind requirement dropped, and the alert-state
  check moved after the declare test.

## 0.26.0.0 - 2026-08-13

**T55: the refusal now answers the question it is asked.**

- **`[UNREACHABLE]` carries the elapsed seconds and the exception class.** A
  stall that hit the ten-second ceiling and a rejection that bounced in twenty
  milliseconds were the same line in a journal, so the field measurement in
  T39 could close two hypotheses and not choose between what was left. Eleven
  refusals were logged over one night before anybody noticed the line answers
  no question, which is F44 in the diagnostics rather than in the schedule.
- **Monotonic clock, not wall clock.** An NTP step during a ten-second wait
  would otherwise report a negative duration or a wild one, and a diagnostic
  that produces nonsense under load is worse than one that produces nothing.
- **Measured in the command as well as in the transport.** A transport that
  refuses without timing itself would produce a line with no duration, and a
  diagnostic present for one implementation and absent for another teaches a
  reader to stop trusting it.
- Four mutations verified red, including a constant elapsed figure: the
  regression asserts on two different durations rather than on the presence of
  a number, so a build that printed the same value every time fails.
- **One test was rewritten before it shipped.** The first version asserted on
  a string in `cli.py` and would have passed against a build that printed the
  substring in a comment. It runs the command against a refusing transport
  instead.
- **What this does not do.** It does not explain the 11% unreachable rate. It
  makes one night of journal able to explain it, which is a different thing
  and is the measurement T39 still needs.

## 0.25.6.0 - 2026-08-12

**The status paragraph stops making two claims it could no longer support, and
the check that reads it is rebuilt around what it can actually verify.**

- **"Sprints 0 to 9 shipped" was false by the definition in its own sentence.**
  Shipped means the code landed with its regression file; the tree has thirteen
  such files and `STATUS.json` records nine. The field stays wrong on purpose,
  because raising it would assert that three more sprints met their exit
  criteria, which is a larger claim than a test file can carry. The README now
  states the count from the tree and says the field is behind deliberately.
- **"No command polls the channel in a loop yet" was literally true and carried
  a conclusion that had stopped being true.** A collector has run unattended
  against the live channel since 2026-08-11, so S9's seventy-two-hour clause is
  a clock that has started rather than an untouched criterion. The comparison
  "S9 is further from its criterion than S8" was a judgement stated as a fact
  and has not been recomputed since; it is gone rather than reversed.
- **Deployment is stated as its own axis.** The site is public, which meets one
  of beta's three clauses and the cheapest: the instrument is live. Nobody has
  asked for it (T11) and correctness is unmeasured where it counts, because no
  western area has ever been hand-checked and western areas are the only kind
  this product is for (T36). The maturity label stays at pre-alpha: moving it
  because something runs is the confusion between running and measured that
  this repository's defect log largely records.
- **`docs_audit` compares the README against the tree rather than against the
  field.** It also fails when the two disagree and the README does not say the
  field is behind on purpose, which keeps the deliberate wrongness from
  decaying into ordinary drift. Two mutations verified red.

## 0.25.5.0 - 2026-08-12

**The documentation catches up with a week that ended in production.
Documentation only; no code changed.**

- **`docs/FEED-SPEC.md` gains three properties, numbered separately because
  they are weaker claims: each rests on one deployment rather than on a
  corpus.** A cap needs a published flag *and* an independent bound on the
  consumer, because a limit that lives only on the publishing side holds until
  the two versions differ. A window needs its left edge published rather than
  derived, because a device that slept cannot otherwise tell a gap from a
  quiet stretch. A version number needs a stated overlap period, because v3
  was a strict superset of v2 and the consumer still refused it, correctly,
  and the two had to be deployed inside one window.
- **Section 4 gains the measurement that strengthens its own argument.**
  Eleven unreachable polls in ninety-five. The number that matters is not the
  failure rate but that the consumer could tell on every one of them, because
  the channel publishes continuously enough that absence is legible. A feed
  publishing only on transitions would have made all eleven look like a quiet
  sky, and no amount of consumer instrumentation could have recovered the
  difference from outside.
- **README gains the commands an unattended host actually runs** - `collect
  --store`, `report --json --feed --watch` - and a section on what the first
  unsupervised night measured, including the two explanations that were tested
  and closed and the one that stays open.
- **`docs/WEBAPP.md` records what the consumer taught the contract** and that
  the coordinated deployment happened, in five steps no gate on either side
  can check.
- The unfinished half of T50 is named in three documents rather than one: the
  deprecation policy is survivable with one consumer under the same
  authorship, and that is exactly the circumstance a public contract does not
  have.

## 0.25.4.0 - 2026-08-12

**Three tasks recorded from the consumer's wish list, one of them as a
refusal. Backlog only.**

- **T56: is there an alert feed for the Romanian border or the Baltics.**
  Unmeasured, worth an afternoon before it is worth an architecture, and
  measured against FEED-SPEC's five properties like T8a. A negative result
  closes it and goes into `docs/FEED-SPEC.md` beside the Polish finding.
- **T57: a week of the picture, openable.** Counts per day, west against the
  rest, kinds, and the collector's own uptime for the same window, because a
  bar chart of announcements will be read as attack intensity unless the
  instrument's blindness is shown beside it. The Jasionka density chart is its
  second half and waits on T42.
- **T58: road conditions near the border, refused as posed.** A live traffic
  overlay is either the reader's browser talking to Google, which the site's
  D-S16 refuses, or a server redrawing a product whose terms do not allow it.
  Recorded as a refusal with the reason, so it is not rediscovered as an
  oversight, and with the measurement that would reopen it.
- 53 tasks in the backlog. No code changed.

## 0.25.3.0 - 2026-08-12

**Two tier-1 tasks recorded before the deployment window opens. Backlog only.**

- **T54: the staleness machine has never been watched crossing.** Started once
  and abandoned after two minutes against a 600-second threshold; on 2026-08-12
  an IAP failure came six seconds short of demonstrating it by accident. At the
  unreachable rate T39 measured, the degraded state will be reached, and the
  first person to see it should not be a stranger who was sent the link.
- **T55: the refusal does not say how long it waited.** A stall at the timeout
  ceiling and a rejection that bounced in twenty milliseconds look identical in
  the journal. Eleven refusals were logged before anyone noticed the line
  answers no question, which is F44 in the diagnostics rather than in the
  schedule. Explicitly not in scope: a retry, a longer timeout or a different
  interval, each of which would mask the symptom before its cause is known.
- 52 tasks in the backlog, 9 at tier 1. No code changed.

## 0.25.2.0 - 2026-08-12

**T39 gets its first field measurement, and the entry is rewritten around it.
Backlog only; no code changed.**

- **The collector misses roughly one poll in eight.** 9 of 60 over 20:18-22:37
  UTC on 2026-08-11, 11 of 95 over the wider journal, Wilson 6.6-19.6%.
  Consecutive failures happen: the longest run is two and the longest gap
  between successful reads is 7.0 minutes against a 600-second staleness
  threshold. The margin is three minutes, not the eight an independence
  assumption predicted.
- **Two explanations closed.** Source-side rate limiting: ten requests in
  fifty seconds all returned 200 at a median 0.24 s, twenty-six times more
  aggressive than production. The IAP tunnel: the collector reaches the
  channel directly over IPv6 and knows nothing about IAP. The tunnel does drop
  and that is a separate finding about operator access.
- **One left open with a mechanism.** Packet loss on the IPv6 path fits: a
  successful poll takes 0.24-0.45 s against a 10 s timeout, so a failure is a
  stall of an order of magnitude, and a lost SYN retried at 1, 2, 4 and 8
  seconds lands past the ceiling. The 60-packet ping that showed 0% loss had
  45% power against a 1% rate and settles nothing.
- **One claim retracted before it could travel.** The apparent rise from 6.7%
  to 30.8% across the window is Fisher p = 0.145 on nine failures. It was
  written before the arithmetic and is recorded as retracted rather than
  removed.
- **Next step is a diagnostic, not a fix.** `[UNREACHABLE]` does not say how
  long it waited, so a stall at the timeout ceiling and a refusal that bounced
  immediately look identical in the journal: a probe whose outcomes do not
  separate its hypotheses. Changing the interval, adding a retry or raising
  the timeout would each mask the symptom before its cause is known.
- **T39 raised to tier 1.** It stopped being a politeness question about a
  future daemon and became the instrument's own measured blindness, in
  production, on the artefact about to be publicly reachable.

## 0.25.1.0 - 2026-08-12

**The regression the last release shipped without, and two documents that had
fallen behind the things they describe.**

- **The publishing loop was never exercised with a feed.** `--feed` reached
  the CLI and `feed_path` reached `publish`'s signature; the one-shot path had
  a test and the continuous path, which is what production runs, did not. Both
  files are now checked on the second cycle, because a first-cycle-only write
  is indistinguishable from a heartbeat that works, and a negative control
  checks that a loop without `--feed` writes no file nobody asked for.
  Mutation observed red: the `write_feed` call dropped from the loop.
- **`docs/WEBAPP.md` said the consumer was at 1.2.0.0 while it was at
  4.1.0.0.** Four releases, and nothing in this repository's gate could have
  noticed, because the consumer lives in another repository. Recorded rather
  than quietly corrected; the document now describes what the consumer does
  with v3 and why the two deploy together.
- **`docs/DEPLOYMENT.md` said NOT BUILT while a collector had been running
  unattended for a day.** It gains a section describing what is actually
  deployed, including the three steps the schema-v3 window requires and which
  none of them a gate can check: `--feed` in the report unit, both files
  across the push channel, and the forced command pointing at the
  version-controlled `accept-state` rather than the copy on the host.
- **T50 gains a measured fact.** The consumer refuses v2, verified by running
  it, so the deployment window is a property of two programs that exist rather
  than a precaution against something that might happen. The task stays
  partial: the deprecation policy and the size measurement under a mass alert
  are still missing.

## 0.25.0.0 - 2026-08-12

**T50, partial: the contract carries history. Schema v3, and the site cannot
read it yet.**

- **`state.json` v3 adds `events`, a twenty-minute window of every transition,
  and `counts_24h`.** v2 carried the current picture and seven-day counts and
  no history, so a consumer could not build a panel of what happened tonight
  however the page was written. The contract belongs to the producer (D-020),
  so the absence was ours.
- **`feed.json` is a second file over twenty-four hours, from the same
  composition.** Two files rather than one longer window because the costs
  differ: `state.json` is re-read every cycle by every open tab, `feed.json` is
  fetched when a reader opens the history. Roughly 800 events a day is about
  18 KiB gzipped, against 0.3 KiB per cycle for the short window.
- **The stream carries all of Ukraine and both roles.** Filtering to the west
  was drafted and rejected: a quiet twenty minutes in the west while the east
  is burning is a different fact from a quiet night. Filtering to `subject`
  would drop the areas a message names as still under alert, which is the loss
  this repository made once already before T37.
- **The cap is 5,000, not the 200 first proposed.** That 200 rested on a
  figure describing western areas while the stream carries all of them: two
  denominators for one number, the shape of T49. Measured, production ingested
  27 events in 97 minutes on 2026-08-11, about 400 a day. A cap binding every
  day makes `truncated` permanently true and therefore useless.
- **`window_start` is published rather than derived.** A consumer compares it
  against its own last successful read and refuses to render continuity across
  a hole. Twenty minutes is short enough that a phone asleep in a pocket
  crosses it, which is the cost of the operator's choice of window and the
  reason the field exists.
- **The window block is always present, empty or not.** An absent block and an
  empty one read alike to a careless consumer, and at eleven events per twenty
  minutes the empty case is the common case at four in the morning.
- `tools/contract_check.py` reads the stream, the items, the roles, the counts
  and the second file, and its fixture carries a continuation event so the
  role check can fail. Four mutations verified red: filtering to subjects,
  truncating the newest instead of the oldest, widening the window to an hour,
  and dropping `window_start`.
- **Not shipped, and named in T50 rather than rounded off:** the deprecation
  policy for v2, and a size measurement under a mass alert rather than a quiet
  night.
- **This release must not reach production alone.** `mavo-site` 3.0.0.0
  refuses a version it does not know, by design. The producer and the site go
  out in one window.

## 0.24.2.0 - 2026-08-12

**F97: replay dropped a row when a sort-key tie straddled a chunk boundary.**

- **The chunked reader assumed a uniqueness the schema does not provide.**
  Paging resumed on `(ts_source, area_id)` with a strict comparison while the
  only unique key is `content_hash`. Measured: a tied pair placed at rows 500
  and 501 with `CHUNK = 500` gives 501 appended and 500 replayed; the same
  pair away from the boundary gives 402 and 402.
- **The tie is what T37 describes.** One message clears an area and lists the
  same area as still under alert. The row the boundary dropped was the second
  one, which is the one that says the area is still dangerous.
- **The test that named this failure was green.** Its factory built keys that
  never tie, so the data could not tell a tie-safe keyset from a strict one.
  Fifth instance of test data chosen by the implementation.
- **`replay_kinds` was affected identically**, where a tie is two threat kinds
  declared for one area in one second.
- Repair: `(ts_source, area_id, content_hash)`, the hash appended as the final
  SELECT column so reader column indices are untouched. Mutation observed red.

## 0.24.1.0 - 2026-08-11

**Backlog only. Four tasks for the consumer tier, one of which is a producer
change and is the reason the other three cannot start with it.**

- **T50, tier 1: an event stream in the contract, schema v3.** `state.json` v2
  carries the current picture and seven-day counts and no history, so the site
  cannot build a feed of transitions from it however it is written - the
  contract belongs to the producer (D-020). The task is mostly a decision: how
  long a window, given that every reader pays for every event on every two-minute
  poll, and that a file which grows without bound during a mass alert grows
  exactly when the reader is on one bar of signal. Recorded with it: MAVO sees
  about a dozen transitions a day, so a feed panel will read as empty most of
  the night, and a panel that looks broken when it means "nothing is happening"
  repeats this project's oldest failure in a new place.
- **T51, tier 2: geographic layers fetched only when asked for.** Voivodeship
  borders, border-region cities, possibly routes. The budget is already
  measured - 117.4 KiB first visit, and `nginx.conf` records that geometry is
  the difference between eight seconds and twenty-two at 120 kbit/s - so detail
  ships lazily and a reader who never asks pays nothing. **It explicitly does
  not introduce map tiles**: a third party's tiles would send every reader's
  viewport and address to that party, which is what D-016 refused, and
  self-hosted vector tiles would cost the zero-dependency hashed-CSP posture.
  Either way that is a decision entry, not a commit.
- **T52, tier 2: Polish, English and Ukrainian.** Ukrainian is in on
  demographic grounds rather than symmetry: roughly two million Ukrainians live
  in Poland, which makes them the largest single audience this project can
  have, and for them the page is a view of the country their family is in
  rather than an instrument about a neighbour.
- **T53, tier 3: full-width map, fullscreen, theme switch.** Cheap and
  conflict-free; the acceptance is that the reduced-motion refusal and the
  staleness rendering survive, checked by the browser harness rather than by
  looking at it.
- 50 tasks in the backlog. No code changed.

## 0.24.0.0 - 2026-08-11

**F96: the live command polled the channel and dropped what it understood.
There was no path in this product from the channel into the store.**

- **`mavo collect` fetched, parsed, printed a count and discarded the events.**
  `probe()` returned a report and a duration; the events and the declaration
  stream went out of scope with the source. The full flag list of the only
  command that touches the network was `--stub` and `--save-raw`.
- **How it survived is not the usual answer.** Not a rule with no reader, not a
  test pinning the wrong call shape. Every store this project has rendered from
  was filled by hand on a laptop, by `fixture` or by an import that lived in a
  session rather than in the package. The gap was invisible for exactly as long
  as nobody ran the thing unattended - which is shadow mode, which is S9, which
  has never run.
- **Found within an hour of the first real deployment**, by the report writer
  restarting in a loop against a store that did not exist, on a machine whose
  whole purpose was to answer whether that loop can run for 72 hours. The gate
  was green at 310 tests throughout and could not have caught it: the defect is
  a missing edge between two components that are each complete and each tested.
- **`poll_once` returns the source, its events and the elapsed time**; `probe`
  keeps the counting-only reading and delegates rather than reimplementing.
- **`mavo collect --store` appends both streams**, alerts and declarations,
  because they are separate events with separate lifetimes (T16) and storing
  one would produce a store whose kind coverage silently read zero.
- **A store that cannot be written exits 7**, not 0, for the same reason
  `--save-raw` has its own code: a wrapper reading stdout must not mistake a
  lost write for an empty sky. That failure - the store path being a directory -
  is exactly what stopped the first deployment.
- **Idempotence was already there and is now load-bearing.** The store
  deduplicates on content hash, so a poll every two minutes over a twenty-message
  window appends only what is new; the regression asserts the count does not
  grow on a repeated poll, because a log that grew every cycle would record the
  polling rather than the channel.
- **Still one-shot.** Running it on a timer is a deployment decision, and
  `skipped` stays `unknown` on every poll because a fresh source has no baseline
  for post ids. A resident source is what turns that into a measurement.
- 313 tests, coverage 96.48% (Python 3.12.3, sandbox). Mutation observed red:
  storing only the alert stream.

## 0.23.1.0 - 2026-08-11

**F95: a task outlived its reason and kept the reason. T8 is replaced by a
measurement and a decision.**

- **T8 justified itself with "sprint 6 assumes a Polish feed exists to switch
  to".** Sprint 6 closed long ago and `shipped_sprints` reaches 9; the
  acceptance clause still asked what a result "does to sprint 6", a question
  with no addressee. The task was still worth doing and every word explaining
  why was stale.
- **`blocked-external (access)` was false, and the label did the damage.**
  Nothing in T8 needs anyone's permission - RCB posts publicly, and scraping a
  public web preview is the technique that produced this project's entire
  Ukrainian corpus. A wrong status is worse than a wrong priority: priority
  invites argument, status ends it. Six sprints of waiting for nobody.
- **Two unlabelled assertions.** "RSO and NOTAM are machine readable" carried
  no provenance in a repository where every load-bearing claim carries one, and
  neither was reconciled with `docs/FEED-SPEC.md` when that document appeared.
- **The acceptance was unfalsifiable in the positive direction.** "One working
  read" does not say a read of what, resolved to what geography, at what
  latency. FEED-SPEC section 3 defines five properties; T8 measured against
  none of them.
- **T8a**, the measurement: a verdict per Polish source against all five
  properties, with a real read committed as a fixture, an area resolved to a
  TERYT code or an explicit statement that only prose exists, latency by T40's
  method over a week as a distribution, and the absence of a heartbeat stated
  where there is none. **A negative result closes it and is worth as much as a
  positive one** - it is the empirical backing FEED-SPEC currently argues
  without. Tier 2, own action.
- **T8b**, the decision: whether Poland enters scope. Separated because one
  entry was carrying a measurement and a product decision, and the measurement
  was hostage to the decision nobody was making. Gated on T8b's own blockers -
  T8a and T6 - both of which are the project's own rather than external.
- References repointed in `ARCHITECTURE.md`, `DECISIONS.md`, `FEED-SPEC.md` and
  `MVP.md`. The MVP row reading "unresolved access" had inherited T8's false
  label and is corrected in place, with the correction stated rather than the
  words quietly swapped.

## 0.23.0.0 - 2026-08-11

**S9's observability layer, against acceptance written before the code. Five of
seven criteria met, and the two that are not are named rather than the sprint
being rounded up.**

- **`mavo/obs.py` is the sink and the only writer.** One module owns the stage
  vocabulary, the line schema and the file handle, which makes `SCHEMA = 1` a
  single point of change rather than a convention. Lines are one `os.write` on
  an `O_APPEND` descriptor, so a process killed mid-run leaves the last line
  whole or absent, never truncated (F51). Asserted against an actually killed
  child process, not described.
- **Unknown is a value.** `Unknown("first_poll_has_no_baseline")` serialises to
  `null` beside a `*_reason`, and a bare `None` with no reason is dropped from
  the line rather than written - so a consumer can never meet a null and guess
  what it meant. The reader prints `unknown`; a rendering containing
  `skipped=0` fails a test.
- **T24: the sink carries no message text.** Six body-shaped field names are
  redacted by default and the redaction is visible in the line rather than
  silent. A hostile fixture with a canary in every body produces the canary
  nowhere. `MAVO_LOG_BODIES=1` works and writes its own `sink.bodies_enabled`
  line, because a switch that disables an evidential guarantee should leave a
  mark in the record it weakened.
- **Rotation renames, never truncates, and the retention is stated in the
  sink's own first line**, so a reader holding one rotated file learns the
  policy from that file rather than from documentation it may not have. A
  fragment with no `sink.opened` line renders `retention: unknown` instead of
  reading as a complete history.
- **`tools/progress.py` is the reader, and nothing in the pipeline may import
  it.** Enforced by a new `lint_domain` rule and, separately, by a test: a rule
  with one reader survives exactly as long as that reader. A progress indicator
  wired into the run would be a second statement about where the run is, and
  the first thing it would do is disagree with the log.
- **T27: the poll interval is drawn per cycle and recorded.** Default spread
  15%, the draw injectable, every waited interval kept on `PublishReport`. It
  goes in now because adding it later would invalidate every interval
  measurement taken before it, and those measurements are the evidence that
  would justify tightening the poll.
- **Not met, and stated in `docs/OBSERVABILITY.md` beside the criteria:** the
  degradation-notification criterion needs a notifier (S10), and the
  live-view-agreement criterion needs a live view, which waits on `mavo watch`,
  which waits on T25 - a decision rather than an implementation.
- 310 tests, coverage 96.41% (Python 3.12.3, sandbox).

## 0.22.1.0 - 2026-08-11

**F94: a streaming reader held its database connection across every yield, and
the first account of it was wrong.**

- **Found from a terminal, not the suite.** `make verify` on Python 3.14
  printed `ResourceWarning: unclosed database`. `replay` and `replay_kinds`
  yielded from inside `with closing(self._connect())`, so the handle lived as
  long as the generator, and an abandoned iterator kept it.
- **Measured before being repaired, because the first account was a guess.**
  Consumed to exhaustion, 200 times: **0 descriptors held**. Started and
  retained, 100 iterators: **201 held**, of which **102 survived `del` and an
  explicit `gc.collect()`**. So the production path never leaked - `publish`
  and `compose` both consume to exhaustion - and the claim that a 72-hour
  `--watch` would accumulate handles is **retracted**. It was read off the
  shape of the code.
- **Garbage collection is not the backstop.** Half the handles survived a
  forced collection. The mechanism is not asserted; the unreliability is.
- **Repair: chunks of 500 with a connection per chunk**, keyset paged on
  `(ts_source, area_id)` rather than `LIMIT`/`OFFSET`, so a write landing
  between chunks cannot skip or repeat a row. Abandoning a replay now costs one
  chunk of tuples and no handle. Latent when found, in the F62 and F88 family:
  nothing in the tree abandons a replay.
- **Given up, and stated rather than left to be discovered:** a replay is now
  several statements, so a row appended mid-replay can land in a later chunk.
  The single-connection version took no transaction either, so it is not a
  weaker guarantee - only one neither version ever made explicit.
- **The `sys.path` trap, third occurrence in one session.** Two attempts to
  measure the repair reported it ineffective; both ran the probe from outside
  the tree, so the installed package answered. Same failure as the F91
  verification. A probe that does not print `module.__file__` is not a
  measurement of the tree in front of you.
- 291 tests, coverage 96.40% (Python 3.12.3, sandbox). Two mutations observed
  red: the inclusive keyset comparison, and the restored long-lived connection.

## 0.22.0.0 - 2026-08-11

**F90: the live path never reached the table that fixed F23, and the assertion
built to announce that fix was wired to the same wrong path.**

- **Sprint 7 closed F23 in the code and not in the product.** `probe()` is the
  whole live path - `mavo collect` runs it - and it constructed its source
  without an area table. The `None` default selected the sprint 6 oblast-stem
  dict, so the 127-row register map shipped in sprint 7 was opt-in and the
  superseded table was what every live poll ran, for two sprints.
- **The tripwire certified the defect's absence.** Two assertions pinned `0 of
  20` with the message "update this pin and close F23", written so the fix
  could not be made quietly. Both called `classify(message)` with no table.
  They were designed to go red when the gazetteer landed; it landed and they
  stayed green. The README, the limitations list and the licence disclaimer all
  cited that pin as the reason the number could not drift.
- **The true numbers, on the same twenty real messages held since sprint 4:**
  20 of 20 resolve their area to a unique register code, 15 of 20 classify as
  alerts, and the other 5 carry no alert-state marker because they are threat
  declarations belonging to the kind stream. 15 and 5 are disjoint, sum to 20,
  and were both already pinned in `STATUS.json` beside the 0.
- **Repair removes rather than guards.** `AREAS` is deleted, `None` means "load
  the shipped table", and the same missing default that silenced the kind
  stream in `classify_kind_message` is closed with it. A superseded
  implementation left reachable is not a fallback; it is the version that ships
  to whoever forgets an argument.
- **Seven tests went red on the repair, all for one reason.** `PAGE`, the A12
  attack page and the F50 pairing fixture were written as oblast prose with no
  hashtag - a shape this channel does not emit, since 99.34% of its messages
  carry a tag and oblast names appear in 515 of 69,676 occurrences. The
  fixtures had been written to match the implementation. **Third instance this
  session** after F85's cutoff fixture and F82's sample, which makes it the
  dominant failure mode in this repository rather than a recurring accident.
  All three fixtures are rewritten to the live shape.
- **F91, F92, F93: three claims this release's own review made and did not
  measure, two of them already pushed.** F91: the F85 entry, the 0.21.5.0
  changelog and its commit message all say `recent_7d` counts "can move only
  upward"; they can move down, measured 2 to 1 on the operator's machine
  against `d988094` in a worktree, and the regression that would have caught it
  could not exist because every F85 fixture used one area per oblast. F92: the
  F89 entry, whose subject is an inference recorded in the position of a
  measurement, labelled its own inference "measured 2026-08-11" - a run that
  was impossible, since `data/raw` is in no package. F93: `shipped_sprints`
  means a test file exists, not that a sprint met its exit criterion; the
  status paragraph was made to agree with it without that being read, said
  "three sprints from beta" where four remain, and a gate check was added
  enforcing the misleading sentence.
- **One defect entry withdrawn before release rather than shipped.** A draft of
  this release logged 321,498 as a post id standing in for a count of posts, on
  the reasoning that Telegram ids include deletions. The corpus contradicts it:
  61,041 ids span exactly 61,041 posts, no gap across 17% of the sequence. The
  entry is removed, the original sentence restored, and the real open question -
  whether the sequence starts at 1, which one `before=20` request settles - is
  stated with the assumption made visible.
- **The README status paragraph is rewritten and now has a reader.** It said
  "Sprints 0 to 6 shipped" while `STATUS.json` listed nine, "five sprints from
  beta" after S7 closed, and described the corpus as retrievable rather than
  collected. `docs_audit` gains
  `check_the_readme_status_agrees_with_the_shipped_sprints`, which also refuses
  a sprint list with a hole in it, because "0 to N" is only truthful over a
  contiguous list. Mutation observed red.
- **The disclaimer's claim is replaced with a stronger true one.** It said the
  classifier scored 0 of 20; it now says no hand-checked correctness rate
  exists for the western areas this product is built for, which is the actual
  reason not to deploy it for someone else's safety.
- 287 tests, coverage 96.34% (Python 3.12.3, sandbox). `classifier_hit_rate_on_
  real_messages` is removed from `STATUS.json` and replaced by the two figures
  that measure the shipped path.

## 0.21.6.0 - 2026-08-11

**The corpus figure is corrected on measurement, and F89: the discrepancy that
made F81 survive was not unnoticed, it was explained.**

- **61,041, measured.** `corpus_inventory` on the operator's machine: 3,062
  pages, 61,041 distinct posts, ids 260790 to 321830, **199 posts appearing in
  more than one snapshot across 20 files**, no contiguity gaps. Digest
  `sha256:10266cbf...`, **unchanged**. The digest not moving is the part that
  matters: this is the same corpus counted correctly, not a different corpus.
  Corrected in `STATUS.json`, the README, both briefs and the kind-coverage
  section of the methodology.
- **F89: the gap had a story, and the story was wrong.** This document said
  "61,240 messages ... 61,041 messages carried parseable text", presenting the
  difference as unparseable posts. `kind_coverage` keys by post id and had
  always counted distinct posts, and the number of posts without parseable
  text is zero. An unnoticed discrepancy gets found by the first person who
  lines the numbers up; a discrepancy with a plausible explanation beside it
  never gets lined up again. The claim carried no provenance label, which is
  the rule that would have caught it: it was an inference sitting in a
  measurement's position.
- **F88 closed as null on the real corpus.** No snapshot repeats a post id
  inside itself. Recorded as a measured null rather than dropped.
- **Also measured, and it changes a sampling assumption:** western messages are
  1,006 of 42,854 resolved design-window messages, **2.35%**. The figure quoted
  elsewhere, 3.5%, is a share of *tag occurrences*, not of messages, and the
  two are not interchangeable - western alerts routinely name seven raions in
  one message. Both denominators are legitimate; using one number for both is
  not. Logged as T49 rather than corrected blind, because which denominator
  each existing sentence meant has to be read, not assumed.

## 0.21.5.0 - 2026-08-11

**Six defects from the 0.21.4.0 code review, F83 through F88. Two are the
items the review named; four were found by reading the repairs for the case
beside the one they fixed.**

- **F83: the cause of blindness reached nobody.** `publish()` printed the
  store-read failure only when no `on_cycle` callback was installed, and the
  CLI installs one unconditionally, so in the one mode an operator runs the
  loop said `feed=blind` and discarded the reason. Printed unconditionally
  now, on stderr, so a redirected stdout still carries only announcements.
- **F84: a broken observer could stop the heartbeat.** An exception from
  `on_cycle` - a `BrokenPipeError` from an announce print is enough -
  propagated out of `publish()` as a stack trace with no `PublishReport`,
  F46's shape reintroduced through the observability hook, and stopped the
  contract file because a console listener went away. The callback is
  disabled after its first failure, the failure is counted and named in
  `PublishReport.callback_failures`, and publishing continues: the observer
  is not the product, the file is.
- **The loop's tests all fed it a constant**, so a loop that read the store
  once and republished the first picture forever would have passed every one
  of them - the handover's second pattern, in the newest code. A sequence
  regression now drives the loop through active, cleared and unreadable, and
  the hoist mutation was observed red on a scratch copy.
- **F85: the trailing counter lost the episode that outlived the window.**
  The seven-day fold filtered events before folding, so an episode opened
  before the cutoff vanished: the oblast under the longest single alert
  rendered as the quietest, and a close inside the window went unrecorded -
  against the module's own invariant, standing since F76, that the count does
  not understate. The fold now replays the whole log; episodes open at the
  window's edge count once, and only an episode both opened and affirmatively
  closed before the window is outside it. `recent_7d` counts can move only
  upward under this change. The old cutoff regression's fixture was exactly
  the case the counter was wrong about and is replaced by the correct guard.
- **F86: the alert path picked a threat kind by dict insertion order.** An
  alert naming missiles and drones classified as whichever `KIND_MARKERS` row
  was typed first, while `classify_kind_message` refuses the same ambiguity
  three functions up. The alert path now makes the same refusal: exactly one
  named kind resolves, two resolve to UNKNOWN, and one kind in two forms
  still resolves. Corpus frequency of two-kind alerts is unmeasured and
  folded into T45's second run.
- **F87: the fingerprint promised a comparison that did not exist.**
  `label_sample`'s docstring said `score` reports a mismatch; the hash was
  stored nowhere and compared against nothing - a rule with no reader, in the
  instrument built to be hard to fudge. `draw` now writes a draw record
  (seed, fingerprint over post ids, stratum counts) beside the CSV and
  `score` refuses a file whose rows do not match it. The `post_id` column
  carries the channel's real ids rather than a row number, and messages
  refused by `classify` are counted in the draw output instead of silently
  leaving the population. The sample a given seed draws is unchanged, so the
  planned seed 20260810 stands.
- **F88: a post repeated inside one file was counted twice, twice.** The F81
  repair closed the cross-file duplicate and left the within-file one:
  `messages` counted occurrences and `new_messages` counted every repetition
  in the first file as new. Latent - no live page has been observed doing
  this - and closed the way F62 was: deduplicated, and reported rather than
  absorbed.
- 286 tests, coverage 96.22% (Python 3.12.3, sandbox). Every fix verified red
  before repair; named mutations observed red on scratch copies.



## 0.21.4.0 - 2026-08-10

**F81: the corpus total counted 199 posts twice, and two tools had been
disagreeing about it in plain sight.**

- **Two backfill runs produced snapshots on different offsets over the same
  posts.** `page-000321631-000321650.html` beside
  `page-000321650-000321669.html`, ten such pairs from post 321631 to 321829.
  `corpus_inventory` summed per file, so every post in that range was counted
  in both.
- **The arithmetic closes exactly.** The inventory reports 61,240;
  `kind_coverage`, which reads posts rather than files, reported **61,041** on
  the same corpus. The difference is 199, which is the size of the overlap.
  Both numbers were in the repository and neither was questioned.
- **Why it survived.** The inventory checks that a filename agrees with its own
  content, and every one of these files passes: each is internally consistent
  and the problem exists only between files. Contiguity was checked;
  disjointness was not. A snapshot set was treated as a partition with nothing
  testing that it is one.
- **What limits the damage, and it is not a defence.** Every duplicated post is
  above 309380, so all of it is in the holdout. The design window is untouched
  and no measurement so far used a duplicated post. What is wrong is the
  advertised size of the corpus, which is a claim about how much evidence this
  project has.
- **The count is now over distinct post ids**, duplicates are reported rather
  than silently deduplicated, and a `new_messages` column shows which snapshot
  first contributed each post. Verified on a synthetic corpus with a
  constructed overlap.
- **Still owed on the operator's machine:** re-run the inventory and correct
  `STATUS.json`, the README, both briefs and `docs/CHANNEL.md`. Until that
  happens the figure in this repository is 199 too high **and is known to be**,
  which is the state this defect log exists to make visible.

## 0.21.3.0 - 2026-08-10

**The instrument for T36 could not have met T36's acceptance, and nobody would
have noticed from its output.**

- **`label_sample draw` sampled proportionally.** The west is 3.5% of tag
  occurrences, so a fifty-row draw held one or two western messages on
  average, while the acceptance asks for a figure about the areas near the
  border. The sample would have been the right size, with a recorded seed and
  a fingerprint, and about a question nobody asked.
- **Three strata now**: `western`, `front_line`, `unknown_tag`, with half the
  resolved rows western by construction. When the corpus holds fewer western
  messages than requested it says so, rather than returning a short stratum
  quietly.
- **`score` prints no combined rate, deliberately.** Pooling an oversampled
  stratum with a proportional one averages over weights the sampler chose,
  which is neither the rate for the product nor the rate for the channel. The
  western whole-row figure is the one S8 is judged on and it is labelled as
  such.
- **Files drawn before this are refused rather than scored.** Their `resolved`
  stratum is a mixture nobody chose, and scoring it would report a number about
  that mixture.
- **Verified end to end on a synthetic corpus** before hand-off: draw, fill,
  score. The first real run should be a measurement, not a debugging session.

## 0.21.2.0 - 2026-08-10

**F80: a fabricated detail and an overstated adjective, in the document written
to be believed. Both were in prose, which is the one surface here with no
reader in the gate.**

- **A specific incident, unsourced, and carrying a number wrong by a factor of
  two.** The brief opened its origin section with a date, a voivodeship and a
  duration, unlabelled, in a document that promises every figure carries a
  label. Deleted first; then checked. The incident is real and well reported: a
  Kh-101 entered Polish airspace on the night of 29 to 30 July 2026, was
  detected at 03:40, was lost from radar at 03:46 and came down near
  Tarnawa-Kolonia in Lubelskie. **The duration was six minutes, not thirteen**,
  and thirteen was also in **D-015** and in the T39/T40 latency thread, carried
  unsourced since each was written. Both corrected.
- **That is worse than the fabrication it was first taken for.** An unsourceable
  detail is visible the moment somebody asks. A true event with a number wrong
  by a factor of two travels, gets cited by the decision it supports, and reads
  as verified because everything around it is. Deleting the brief's copy would
  have left the two load-bearing ones untouched.
- **The correction strengthens what it corrects.** Six minutes is less room
  than thirteen, and the same reporting supplies the mechanism D-015 could only
  assert: Ukrainian fighters pursued the missiles to the border and their radar
  return was hard to separate from the missiles, which delayed identification
  on the Polish side. The paragraph is restored to both briefs with sources and
  labels.
- **"Checked three independent ways."** The methodology says "checked three
  ways, and the three answer different questions": one independent source, one
  re-check of the same outline simplified differently, and one measurement of
  the source's own error whose own row says it rules out nothing. Restated as
  the methodology states it.
- **Both briefs said 34 open items while the backlog held 35.** The count was
  removed entirely rather than pinned: a figure that changes weekly does not
  belong in a document nobody re-reads weekly.
- **`docs/reviews/0.21.0.0.md` is corrected in place.** It had verified eleven
  figures, found them sound, and concluded that no figure in the brief was
  unsupported. True and irrelevant: the two defects were a fabricated fact and
  an adjective, and neither is a figure. A review that enumerates the checkable
  and reports clean is a review of the checkable, and its summary must say so.
- **`tools/brief_check.py` in the gate**, comparing the figures the two briefs
  share and their pinned values. Deliberately narrow, and the narrowness was
  forced by its first run: Polish decimal commas and English decimal points are
  the same number in two unmatchable spellings, and comparing them produced
  three false positives inside a minute. It now reads whole numbers of four
  digits or more, which is the class that actually drifted.
- **What no check will catch, said rather than assumed.** A fabricated date and
  an overstated adjective are not reachable by any heuristic worth having.
  Both were caught by the operator asking where a claim came from. That is an
  argument for reading prose, not for building a weak check and feeling
  covered.

## 0.21.1.0 - 2026-08-10

**The one requirement where the answer may simply be no now has a task and a
stage table.**

- **T48: the Apple critical-alerts entitlement.** On iOS, waking somebody
  through Do Not Disturb needs an entitlement Apple grants per application, on
  application. `docs/MOBILE.md` opens with "the alarm path must wake a person
  through Do Not Disturb at 02:00", so this is the single item in the
  notification design that an external party can refuse outright.
- **Tracked with stages rather than a status word**, because the lead time is
  entirely outside this project's control and a pending application reads as
  progress for months. The table carries the trigger, the submission, the
  response and the fallback, and says in as many words that a pending
  application is not progress.
- **The progress table states requirements rather than the author's readiness.**
  A public repository saying which accounts and subscriptions its author does
  not hold is publishing a fact about a person, not about the project. What
  Apple's request needs is written as the requirement, and the table tracks
  only the steps that belong to the application itself.
- **Tier 2 and self-service, after the first version of this entry got it
  wrong.** It was filed as blocked-external and tier 3, reasoning that there is
  nothing to apply with because no app exists. Checked afterwards: Apple's
  request is a form needing a developer account, a Team ID, a bundle
  identifier and a description of the use case, and **the app does not have to
  be published or written**. The prerequisite is an account and an identifier,
  which is an hour, not a blocker.
- **The use-case description is the part this project is unusually well placed
  for.** The entitlement is granted on the strength of what the app is for, and
  a public repository with a test suite, a defect log and a written statement
  of what the tool refuses to claim is a stronger case than the unbuilt idea
  most applications describe. The material already exists in `docs/BRIEF.md`.
- **A drift caught in the same release that introduced it.** The first version
  of T48 gave the "call bridge" a row in its progress table and a
  recommendation to exercise it early. That phrase exists in
  `docs/MOBILE.md` as **one clause in parentheses**, with no decision, no
  architecture and no costing behind it; promoting a passing remark to a
  component with a plan is the drift this repository exists to catch, and it
  was caught by the operator rather than by any check.
- **Examined properly, the idea conflicts with three things already written.**
  Phone numbers are personal data, in a project that refused Google map tiles
  so a reader's viewport never reaches a third party (D-016) and keeps client
  addresses out of the access log. A carrier is an external dependency with a
  contract and a bill, under a stdlib-only rule. And telephoning people at
  night is a larger change of class than a push notification, in a system that
  has just decided that moving from reporting to warning needs T6 and T11
  answered first.
- **Nothing about it is decided and T48 no longer pretends otherwise.** What
  happens on a refusal is out of scope until there is a refusal, and the
  options are recorded in `docs/MOBILE.md` for whoever has to choose.

## 0.21.0.0 - 2026-08-10

**The brief was written for somebody who does not write code and read like a
specification with the jargon removed.**

- **Rebuilt from nothing**, 402 lines to 209, thirteen sections to nine. The
  table of contents and the glossary are gone: a reader who needs a glossary is
  reading a document that failed earlier than the glossary.
- **Numbers explained rather than named.** "Base rate", "recall" and
  "confidence interval" no longer appear as terms to learn. What appears is
  "it will fire more than 200 times a year and be right 3 times", and a coin
  that might be loaded but not on twelve tosses.
- **The argument is corrected, and the corrected one is stronger.** The old
  text said a calendar rule tells the reader nothing, which is not quite true
  and is checkable: such a rule does beat chance slightly. The defensible claim
  is that with three events a year the improvement cannot be demonstrated, and
  it has no counter of the form "but it does beat the calendar".
- **The status section described a tree from fifteen releases ago.** It said
  the component that reads a message does not work, citing 0 of 20. That was
  repaired in 0.12.0.0 when the reader moved to the channel's own hashtags. The
  0 of 20 stays as history, because it is the best evidence in the repository
  that reasoning loses to real data, and the current weak point is named
  instead: threat kind resolves in about 20% of alerts.
- **`docs/BRIEF-PL.md`, and it is the original.** The readers this document is
  written for are Polish: a journalist, an analyst, somebody near the border
  deciding whether to pay attention. The English version follows it. Everything
  else in this repository stays in English.

## 0.20.2.0 - 2026-08-10

**Two figures in the README were read as one thing and are three.**

- **57% of days and 3.5% of tag occurrences sat in adjacent paragraphs without
  their units.** One counts days, the other counts times the channel names a
  place; one is somebody else's `[reported]` figure over a period this
  repository did not observe, the other is measured on the corpus. Together
  they read as a contradiction, and read carelessly the second becomes "3.5% of
  the time something is near the border", which it is not.
- **The 57% is not this project's definition of the west, and that is now
  stated.** The source's "western Ukraine" may include Kyiv oblast or
  everything past the Dnipro; this project means the 36 raions of eight oblasts
  as the register lists them. The two have never been compared, so the figure
  is context rather than evidence.
- **A table of the three quantities**, because they are easy to swap: share of
  traffic (measured, 3.5%), share of nights under alert (not measured here),
  and how often anything approaches the border (a dozen events in four years,
  reported, and invisible to this feed at any point).
- **`docs/CHANNEL.md` section 10 accounts for the tags themselves**: 127
  distinct, 118 raions, 7 hromadas, 2 oblasts, every one carrying its unit
  suffix, **zero spelling variants across 69,676 occurrences**, every name in
  the nominative where prose would decline it. That shape reads as a register
  field being formatted rather than a sentence being written, so the tags are
  almost certainly machine-generated, recorded as `[inference]` because nobody
  here has seen the channel's internals.
- **Four things about the tags nobody has checked**, listed rather than
  glossed: who attaches them, whether the tag is the alert's own identity or an
  annotation that could disagree with it, whether one has ever named the wrong
  area, and whether 127 is stable outside the design window. A silent mislabel
  would be invisible to every check here, because the tag is what this
  repository trusts.
- **One tag, two symptoms, connected only once both were written down.**
  `Покровська_територіальна_громада` is the single ambiguous tag, because the
  register holds four Pokrovska hromadas in four oblasts. It is also the tag
  behind the artillery near misses in the threat-kind measurement: those
  messages carry a declare marker and a kind and fail on the area.

## 0.20.1.0 - 2026-08-10

**`docs/reviews/` said one per release and held nine for fifty. The reviews had
been happening; they had been landing somewhere else.**

- **F79.** Reviews were carried out on 0.13.0.0, 0.15.0.0, 0.16.0.0 and
  0.20.0.0 and every one became a session artifact outside the tree. Four
  documents kept describing a record that had stopped being kept, including the
  README a reviewer reads before deciding whether to believe anything else.
  Nine of fifty is not a bookkeeping lapse; it is the difference between
  "reviewed before every push" and "reviewed sometimes, filed rarely".
- **D-021: one review per major release**, meaning a change to the second
  version component. One per release, at five releases in an afternoon, is a
  rule nobody can follow, and a rule nobody can follow is not a stricter
  version of this one.
- **The rule has a reader now.** `check_major_releases_carry_a_review` fails
  the gate on a major release with no file. The twelve that shipped without one
  are a **frozen list** rather than a cutoff date, because a cutoff silently
  absorbs the next skipped review, which is how the first nineteen
  accumulated.
- **Three reviews filed late, unedited**, each carrying a note saying when it
  was written. Editing a review after the fact to read better is the same
  failure as writing one after the fact.
- **Twelve major releases have no review and never will**, and they are named
  in `docs/reviews/README.md`. Producing one now from the changelog would
  assert that a tree was examined when it was not. A fabricated review is worse
  than an absent one, because the absent one is visible.
- **0.19.0.0 is listed among them for a different reason**, stated rather than
  folded in: it opens a run of five releases worked in one sitting, and
  `0.20.0.0.md` reviews that whole run. Splitting one reading into two files to
  satisfy a counter is the compliance this repository is meant to be able to
  spot.

## 0.20.0.0 - 2026-08-10

**Sprint S8, worked to the end of what this side can do, and still partial.
The remaining gap is named rather than rounded off.**

- **The distance column is verified three ways, and they answer different
  questions.** An independent geometry and method (OSM outlines, WGS84
  geodesic) puts three of four spot-check points within 1.1 km. An independent
  simplification of the same Natural Earth outline, the one the companion site
  carries at 1,039 vertices against this repository's 1,332, diverges by at
  most **0.04 km**. The source's own positional error, 183 shared border
  vertices against OSM, is median 0.0 and maximum 2.6 km. So the arithmetic is
  right, the sphere costs +0.31% at worst, the simplification costs two orders
  of magnitude less than the source, and the remaining uncertainty is the
  source's. That half of S8's exit criterion is met.
- **What those checks do not establish**, stated because it is the part the
  product cares about: every one of them measures distance from a *point*, and
  the column publishes an interval for an area's nearest edge, derived from a
  disc of equal area rather than from the polygon. For border raions the
  interval reaches zero and is right by construction; for an oddly shaped raion
  it is an approximation nobody has measured.
- **`tools/label_sample.py` grew the three verdict columns S8 asks for**:
  `area_ok`, `kind_ok`, `distance_ok`, plus a **whole-row** rate beside the
  three, because a reader sees one line and not three fields. A row is wrong if
  any of the three is. A file drawn before this split is refused rather than
  scored against the wrong column.
- **A first hand-checked sample exists and does not close the sprint.** The
  twenty real messages in the tree, rendered as the report would render them,
  judged one at a time: 0 errors on all three dimensions, Wilson [0%, 16.1%].
  **All twenty are eastern.** They resolve to Kharkiv, Dnipropetrovsk,
  Zaporizhzhia and Sumy, which is the traffic this product filters out, and
  the intervals they tested are 700 to 1,000 km wide where an error of tens of
  kilometres is invisible. The intervals that matter reach zero at the border
  and none was tested. They also span twenty-six minutes of one afternoon, so
  they are not independent draws.
- **S8 therefore stays partial in `docs/MVP.md`**, with the gap written into
  the row rather than into a footnote. Zero errors in twenty bounds the true
  rate below 16%, which is compatible with a report wrong on one row in seven.
- **T47 has a patch on the producer's side and a document for the consumer.**
  MAVO classifies four kinds; the site labels three, so glide bombs at 2,104
  declarations and artillery at 934 arrive named and render as *typ nieznany*.
  The producer's gate now fails when a kind is missing from
  `docs/WEBAPP.md`, so a fifth kind cannot reach the consumer silently. The
  labels themselves belong on the consumer's side and the patch says so.

## 0.19.5.0 - 2026-08-10

**The backlog can now be read without reading all of it, and two threat kinds
turned out to arrive named and render as unnamed.**

- **`TODO.md` carries a generated index**: closed against open, split by
  state, by tier and by sprint. Generated by `tools/todo_index.py` and checked
  by the gate, so the summary cannot drift from the list under it, which is
  the F31 and F73 failure applied to a backlog.
- **Three tiers, declared per task rather than inferred.** Tier 1 blocks
  something already promised or is a measurement without which a shipped claim
  is unsupported; tier 2 is real work nothing waits on; tier 3 is worth
  dropping if the project turns. An open task with no tier fails the gate: a
  task nobody has ordered is a decision nobody has made.
- **Where the project actually is, stated at the top of the file.** Sprint S8,
  partial, closed by T36 and the by-hand distance check. The last five
  releases were an audit and its consequences and moved the sprint zero
  distance. Both facts belong in the same sentence, or the next reader infers
  the sprint advanced.
- **T47: MAVO classifies four kinds and the consumer labels three.** Measured
  over the corpus: glide bombs 2,104 declarations and artillery 934, against
  missile 242 and drone 2,756. Both render as "typ nieznany", so three
  thousand declarations arrive named and display as unnamed. "The source said
  nothing" and "the source said something this page has no word for" are
  different facts, and one label for both is the UNKNOWN against PARTIAL_CLEAR
  collapse one layer out.
- **Glide bombs stay a category of their own even though they do not reach
  Poland.** Largest class in the corpus, and they say which oblast is being
  worked over right now. Neither they nor artillery can reach an alarm rule,
  by construction: the regimes name missile and drone explicitly and the rules
  compare by identity.
- **The contract check fails when a threat kind is missing from
  `docs/WEBAPP.md`.** The producer cannot fix the consumer's labels and it can
  stop adding an enum member silently, which is the half it owns.
- **`ENGINEERING.md` 1.1**, with the three gate additions and what each cost,
  a rule that a producing gate encodes its consumer's needs without importing
  the consumer, and a section on test data: three times in two sprints a
  mutation survived a test that named it, every time because the data could
  not distinguish the two implementations. The question that catches it is
  what data would let the wrong implementation pass.

## 0.19.4.0 - 2026-08-10

**T45 ran, and the near-miss pile was worth more than the coverage figure.**

- **The repair is measured**: coverage 0.128 to **0.196**, `join_coverage`
  0.104 to **0.170**, MISSILE 25 to **242** declarations, unparsed down 56%,
  near misses down 46%. ARTILLERY, which had no member before, accounts for
  934. Recorded in `docs/METHODOLOGY.md` with both columns so the improvement
  can be checked rather than taken.
- **TTL is still not the binding constraint**, at 0.196 from one hour to
  twenty-four. Same finding as the first measurement, on a substantially
  different table.
- **The lift table listed one of the channel's four phrasings.** `Відбій
  атаки дронів-камікадзе`, `Відбій атак дронів` and `Відбій по КАБам` were
  being dropped. Widened to `відбій`.
- **An inversion was measured before it was introduced, not after.** The
  obvious next improvement, adding `атак` so `Атака ударних БПЛА` resolves,
  would have turned every lift of the first shape above into a fresh
  DECLARED: an alarm raised by the message announcing its end. Those lifts are
  refused today only because `атака дрон` does not match `атаки дронів`, an
  accident of declension rather than a control. The lift table is therefore
  widened **before** the declare table, never after, and the declare extension
  is deferred to T46 with its own run.
- **`небезпека` removed.** Zero hits at both measurements, on two tables that
  otherwise differ substantially. A marker that has never matched anything is
  a claim about the channel that the channel has refused 61,041 times. A test
  holds it out, so re-adding it is a decision rather than a line.
- **The artillery near misses are not a kind-table problem.** `Загроза
  артобстрілу` over `Покровська територіальна громада` carries a declare
  marker and a kind and fails on the tag, which is not in the 127-row map.
  That is T34 and it measures something else.

## 0.19.3.0 - 2026-08-10

**F71's repair: the kind tables now accept the four forms they were measured
refusing, and a fifth found while testing that.**

- **`загроза` replaces the two longer declare markers.** The channel announces
  ballistics as `Загроза балістики`; the table listed only
  `загроза застосування` and `загроза удар`, which are its superstrings and
  therefore unreachable. That single omission is why MISSILE resolved on 25 of
  2,392 declarations, and why the only rule that has ever passed its own
  regime gate was invisible to the join almost every time it applied.
- **Breadth is bounded on the other side rather than by a longer marker.** A
  declaration needs a declare marker **and** exactly one kind marker, so
  `загроза` on its own resolves nothing. Held by a regression.
- **`дрон` and `авіабомб` added**, closing `Атака дронів-камікадзе` and
  `Загроза керованих авіабомб`.
- **`ThreatKind.ARTILLERY` added, and it carries no timing regime.**
  `Відбій загрози артобстрілу` was refused outright because artillery had
  nowhere to land: a means of attack the source names and the schema cannot
  hold is a message discarded, not classified. `Regime` names MISSILE and
  DRONE explicitly and the rules compare with `is`, so artillery is reported
  and never reaches an alarm rule. That is a geography decision, not caution:
  artillery does not range to the Polish border.
- **F78: `балістик` was one letter too long for the adjectival form.**
  `балістичного озброєння` diverges from the stem at the eighth character, so
  half the ballistic vocabulary was invisible. Found by testing the repair
  against the quoted forms, not by the measurement that motivated it: a second
  cause producing the same symptom does not show up in a number, only in the
  texts. Now `баліст`.
- **Six mutations run, one passed, and the test was rewritten.** The inversion
  test used `Відбій загрози застосування балістики`, which contains `загрози`
  in the genitive and therefore no declare marker, so reversing the lift and
  declare ordering did not fail it. Third time in two sprints that a test
  passed on data unable to distinguish the implementations.
- **The first measurement against real text: four of twenty became five.**
  The pinned means-layer count over the twenty real messages in this
  repository since sprint 4 gained `Атака дронів-камікадзе типу Молнія`, one
  of the four forms F71 recorded, which had been sitting in the fixture
  unmatched the whole time. `real_messages_with_kind_marker` moves 4 to 5 in
  `STATUS.json`. Twenty messages is not a sample for a coverage claim and this
  is not one.
- **The new entries are `[assumption, unmeasured]` and say so.** They are
  derived from five message forms, which is evidence the parser accepts what
  it demonstrably refused and evidence for nothing else. **How much of the
  corpus this recovers is not measured**, and no coverage claim about this
  release should be made until T45 runs on the operator's machine, with the
  near-miss pile reviewed by hand. A table tuned against a number it also
  produces is the failure this project was founded on refusing.

## 0.19.2.0 - 2026-08-10

**An audit of the two releases before it, at the author's request, and it
found more than expected.** Three of the findings are corrections to claims
this repository made about itself.

- **F76: the trailing counter measured how finely an oblast is subdivided.**
  One episode over Lviv oblast produced `alerts_count: 7`, one per raion,
  because the channel declares per raion and the counter added one per
  transition. The consumer shades by that number, so the map would have
  rendered administrative subdivision as intensity and oblasts with more
  raions as systematically darker. An episode now opens when an oblast goes
  from no active raion to one and closes when the last is affirmatively
  cleared; `UNKNOWN` does not close one, because silence is not an all-clear
  inside a counter either.
- **The regression that missed it used one raion.** Second time in one sprint
  that a test passed because its data could not distinguish right from wrong,
  after the distance sort whose two orderings agreed on the chosen pair. A
  test whose data is picked for convenience is a test whose data is picked by
  the implementation.
- **F77: `tests/test_sprint10.py` claimed every test in it was
  mutation-verified.** 40 tests, 22 naming a mutation, 13 actually run against
  one. The sentence was written before any verification happened and survived
  three releases. It cost nothing operationally and everything in standing:
  an unearned assurance makes every earned one need re-reading. The header now
  says which tests are verified and claims nothing about the rest.
- **The claim that the consumer maps `kyiv` was false.** Written in the
  present tense about somebody else's code, in the entry recording F74, which
  is a defect caused by exactly that. Checked afterwards: no `kyiv` in the
  consumer's geometry, no mapping in the package, seven Kyiv-oblast raions
  drawing nothing. Corrected in the log and carried as T44.
- **"A measured failure" about the palette was somebody else's inference.**
  `docs/WEBAPP.md` described the theme-inversion diagnosis as measured. The
  site's own audit records it as an inference from two screenshots, with the
  client never seen and no control image. Relabelled; the design it produced
  stands on its own regardless of which explanation is true.
- **`tools/contract_check.py` runs in the gate.** D-020 moved contract
  ownership here arguing the producer's gate can exercise the schema, and then
  nothing did, which is how F74 shipped. The check composes a report, writes
  the file and asserts what a consumer relies on: the join field is a register
  slug or empty, nulls stay null, a cleared area leaves the list, an
  unresolvable area stays in it. It deliberately does not import the consumer,
  which would rebuild the coupling D-020 removed. Verified by reintroducing
  F74 on a scratch copy: three of its four assertions fire.
- **Every diagram is mermaid, and the rule now has a reader.** A deployment
  diagram shipped as ASCII art into a repository where four documents already
  used mermaid, so the convention existed only in the files that happened to
  follow it. `tests/lint_mermaid.py` fails on a non-mermaid block containing a
  bare arrow that is not a shell command, and `ENGINEERING.md` section 8 says
  why: ASCII does not render on a phone, cannot be diffed usefully, and falls
  out of alignment the moment a label grows.
- **The cost of composing a report is a number now**: 57 ms at 5,000 events,
  211 ms at 20,000, 723 ms at 60,000, linear. Not binding at a 60 s interval,
  and a curve rather than a constant, because the store grows and nothing
  prunes it. Recorded so a latency claim carries this term instead of assuming
  it away.

## 0.19.1.0 - 2026-08-10

**The map mockup was a grid of rectangles, in the document whose argument is
that a map reads as a measurement.**

- **Redrawn from the site's own geometry asset**, through the site's own
  projection: Natural Earth 10m outlines, all 25 oblasts, the Polish border
  where the border is. The shapes in the document are now the shapes on the
  page. Alert states in it remain sample data and the caption says so.
- ** 2.1 states the map as a requirement rather than a
  feature.** A page that answers "which raion" with a name and a distance asks
  a reader at half past three to hold Ukrainian administrative geography in
  their head. The interval says how far; only the map says where.
- **The control panel is documented in the order it appears**: zoom out, zoom
  in, "Przy granicy", "Cała Ukraina". The two presets are the map's two jobs:
  the working view at the border, and the context view that is the reason all
  25 oblasts are carried rather than the six the distance list needs.
- **The geometry's own verification is quoted rather than assumed**: 22 checks
  against external values, the shared border measured at 24 parallels with a
  worst offset of 3.9 km, every marker anchor confirmed inside its polygon.
  Including the failure that produced the rule: mixing 10m admin-1 with 50m
  admin-0 once put the two sides of the border 59 km apart.

## 0.19.0.0 - 2026-08-10

**The contract was joined on a display name, and the consumer's map drew
nothing.** Found by running the site's own code over a file this repository
produced, rather than by reading either.

- **F74: `oblast` carried `Львівська` where the consumer indexes `lviv`.**
  Measured against `mavo-site` 1.2.0.0: **0 markers, 4 of 4 areas
  unplaceable.** The distance list would have rendered completely, because it
  prints the field rather than joining on it, so the failure was a page showing
  areas under alert beside an empty map, with nothing saying why. A reader
  takes the map for the truth. `oblast` is now the ASCII slug and `oblast_name`
  the register name, two fields because they answer to different readers.
- **D-020 was ownership without a control, and this is the control.** Moving
  the contract to the producer one release earlier did not move the consumer's
  vocabulary. The slug came from `oblast_slug()`, which already existed and
  already agreed with the consumer on 22 of 23 oblasts. The twenty-third,
  `kyiv` against `kyiv-city`/`kyiv-oblast`, is a real administrative
  distinction this project does not make. **The sentence originally written
  here said the consumer maps it, in the present tense, and that was false**:
  checked afterwards, no such mapping exists and seven Kyiv-oblast raions draw
  no marker. Corrected at 0.19.2.0.
- **`recent_7d` and `window_days`: the trailing window MAVO was assumed to
  compute and did not.** The site built a whole visual layer on a field its own
  audit recorded as a contract for data that might not exist. It exists now.
  Counts declarations rather than days under alert, because an area under one
  six-day alert is one declaration and shading it as the busiest oblast on the
  map would be the opposite of what the layer is for.
- **`source_last_message_at`**, distinct from `generated_at`. A consumer
  showing only the latter would tell a reader the page is fresh while the feed
  behind it is hours old.
- **Schema bumped to v2**, and this is the first exercise of the rule
  `docs/FEED-SPEC.md` section 3 asks of everybody else. `oblast` changed
  meaning, so the version had to move; a consumer pinned to v1 refuses rather
  than misreads.
- **`docs/WEBAPP.md` 2.0 and a map mockup.** The document described the page
  and omitted its largest surface. It now carries what a marker means, why
  nothing translates across the map, why the uncertainty field scales with the
  map while the badge does not, and why there is no tile server. Every claim in
  it was read out of `mavo-site` 1.2.0.0 rather than remembered.
- **F75: the terminal announced a schema version the file did not carry.**
  `contract=... v=1` was printed from a literal that had been correct until
  this release moved the schema. Caught by reading the output of the release
  smoke test, not by a check, because the file was right and only the message
  was wrong. A constant copied into a message has a shelf life nobody writes
  down.
- **The map mockup is drawn from the site's own geometry asset**, through the
  site's own projection, rather than sketched. The first attempt was a grid of
  rectangles, which is a diagram wearing a map's clothes in a document whose
  argument is that a map reads as a measurement. `docs/WEBAPP.md` 2.1 also
  states the map as a requirement rather than a feature: a page that answers
  "which raion" with a name and a number asks a reader at half past three to
  hold Ukrainian administrative geography in their head, and almost nobody can.
- **Recorded, not fixed: MAVO publishes no raion centroids**, so every marker
  is oblast-anchored and two raions under alert in one oblast render as one
  marker. Honest and coarse. The fix is a centroid column beside the distance
  column.

## 0.18.0.0 - 2026-08-10

**The web tier gets a document, a heartbeat and mockups; the ADS-B thread gets
an honest task.** Sprint continues from S8, which stays partial.

- **`mavo report --watch`: the heartbeat as a loop rather than a cron line.**
  Writes the contract every cycle whether or not the picture changed. Stops on
  the first of three named conditions and says which, the way `mavo backfill`
  does since F46. **A failure to read the store publishes blindness rather
  than skipping the write**, which is the one place in this codebase where
  reintroducing silence-means-safety would be easiest. Held by three
  mutation-verified regressions, one per stop condition.
- **What cron would not have given:** a process that can report how many of
  its cycles were blind. A dead cron job cannot report anything about itself,
  and the count is the number an operator needs.
- **`docs/WEBAPP.md`**, the web tier's counterpart to `docs/MOBILE.md`: the
  contract field by field with the trap in each, three feed states with the
  sentence each must produce, the palette rule that replaced "no red" after a
  measured theme-inversion failure, and what the page must never say. The
  clause about `kind` is the one worth arguing with: the tables cover roughly
  one alert in ten (F71), so the missing icon is the common case and a legend
  implying otherwise would turn a parser limitation into a safety claim.
- **Three mockups, versioned as SVG rather than pasted as screenshots**
  (`docs/assets/webapp-state-{ok,quiet,blind}.svg`). Generated from sample
  data, deterministic, so a design change is a diff rather than a memory. No
  number in them is a measurement and the caption on each says so.
- **T42: the operating intensity of the Jasionka hub, from ADS-B.** Registered
  in 0.16.1.0, and the premise it was registered under was false: ADS-B cannot
  see the drone tier. What it can see is how hard the logistics hub is working,
  which has diagnostic value during a war. Reported, never scored (D-019), and
  the semantics are load-bearing: the count is a lower bound on *transmitting*
  aircraft, so a high number means something and a low number means nothing.
  Acceptance requires a base rate before anything is published.
- **The README names its author.** Apache-2.0 waives neither attribution nor
  the warranty disclaimer, and for warning software the second matters more
  than the first: pre-alpha, never delivered a warning to anyone, classifier
  0 of 20 on real messages. Anyone deploying it for someone else's safety is
  taking a decision the author has not taken.

## 0.17.0.0 - 2026-08-10

**Sprint S8, partial and recorded as partial.** The report composes, the
command runs, the contract file is written by the producer instead of guessed
at by the consumer. The exit criterion in `docs/MVP.md` is a hand-checked
sample of real messages (T36), which is not done, so the sprint is not closed.

- **`mavo/report.py`: the picture at one moment, with its own blindness in
  it.** `compose()` folds the event log into the current state per area;
  `render_text()` prints it for a person; `to_contract()` and
  `write_contract()` publish `state.json`. The feed state leads the output
  rather than trailing it, because a reader who stops after one line must have
  read whether the picture can be trusted.
- **Three feed states, and the exit code carries them.** `ok` is 0, `degraded`
  is 5, `blind` is 6. A wrapper that reads only the status cannot treat a dead
  pipeline as a quiet sky, which is the failure D-015 revision 1 moved from
  backlog into the core.
- **The all-clear asymmetry is now executable.** An area affirmatively cleared
  leaves the list; an area whose state is unknown stays on it as `unknown`.
  Held by a regression verified red against a fold that drops both.
- **Staleness is measured and printed, and null is never zero.** A store with
  nothing in it reports an observation age of `unknown`, not `0`, in both the
  text and the JSON.
- **The western list sorts by the nearest edge, not the centre.** The first
  version of that test used a pair of areas the two orderings agreed on, so
  the mutation passed it. The pair in the test now was found by searching the
  distance table for an inversion: Sarnenskyi is nearer by edge (162.2 against
  162.9) and further by centre (206.7 against 202.9), so a centre sort hides
  the closer area. **Two of the five mutations passed on first run**, and both
  tests were rewritten rather than the mutations being declared unrealistic.
- **`write_contract` is atomic and unconditional.** Written through `mkstemp`
  in the target directory, fsynced, then renamed, because rename is the atomic
  operation and rename is only atomic within a filesystem. Written on every
  cycle whether or not anything changed: a file that is only rewritten on a
  change is indistinguishable, to its reader, from a producer that died during
  a quiet hour (`docs/FEED-SPEC.md` section 4, applied to this project's own
  output for the first time).
- **D-020: the contract belongs to the producer.** The companion site had an
  adapter that imported MAVO, walked the event store and read attributes off
  the domain types, with the binding labelled `[inference]` because it had
  never run against the package. That puts the schema in the hands of the
  party that cannot check it: a rename in `AreaRef` passes this gate, ships,
  and breaks a web page nobody is watching. MAVO now writes the file its own
  gate exercises, and the site's adapter becomes dead code to delete rather
  than a second path to maintain.
- **`AreaTable.by_code()`**, because a stored event identifies an area by its
  register code while the table was only indexed by the channel's tag. Built
  lazily, since most callers never need that direction.
- **`docs/MANUAL.md` section 4.7**, which the gate demanded: `manual_audit`
  fails on a command with no section, and did.

## 0.16.1.0 - 2026-08-10

**The gate said pins held while nine documents disagreed with theirs, and the
README claimed a check on its own tables that did not exist.** A documentation
release: no package code changes, and what changes is what the repository
asserts about itself.

- **F71: the threat-kind tables cover one alert in ten, measured rather than
  assumed.** `tools/kind_coverage.py`, built one release earlier for exactly
  this question, was run against 61,041 messages: coverage 0.128, join_coverage
  0.104, and 36,697 of 42,910 alerts leaving the join as UNKNOWN. Of 2,392
  declarations, 25 were MISSILE. The channel announces ballistics as
  `Загроза балістики`, a form carrying no declaration marker, so the only rule
  that has ever passed the gate on its own regime (7 of 7) is invisible to the
  join almost every time it applies. Four failure modes are recorded with the
  corpus text that produces each. Logged rather than repaired: the repair needs
  this measurement as its reference point.
- **TTL is not the binding constraint, and knowing that removes a piece of
  work.** Coverage moves from 0.128 to 0.127 between a one-hour and a
  twenty-four-hour TTL. The parser's reach binds; tuning the TTL would have
  been effort spent on the wrong term.
- **A guessed risk was wrong in its direction, which is recorded too.** The
  marker `небезпека` was flagged in 0.16.0.0 as possibly over-broad. It has
  zero hits: dead, not wide.
- **F72: nine documents disagreed with their pins while `docs-audit` printed
  that pins held.** `docs/FEED-SPEC.md` declared 1.0 against a pin of 1.3,
  `docs/MVP.md` 3.0 against 3.2, seven more by one or two minor versions.
  `check_every_document_is_pinned` compares the set of documents against the
  tree and never reads a version marker - and its own docstring said so, which
  makes this an unguarded pin whose failure mode was written down in the file
  that needed the guard. `check_document_versions_match_their_pins` is that
  guard, held by five regressions.
- **F73: the README said its tables were recounted on every run.** They were
  not. 0.6.2.0 closed one edge of the triangle, comparing STATUS.json against
  the tree, and the paragraph above the table announced the whole of it. Every
  row of both tables was stale, including 206 tests, 96.14% coverage and 49
  defects sitting twelve lines below enforced badges reading 208, 96.16% and
  51. `check_readme_tables_match_the_pins` reads rows by label, reports a
  missing label rather than skipping it, and fails on the pre-repair README.
- **D-019 records the OpenSky decision with the objection it rejected.**
  Aggregate counts of transmitting military aircraft may be published;
  positions, callsigns and addresses may not. The published figure is a lower
  bound on transmitters and carries that framing in the field itself, because a
  low count means nothing and transponder silence plausibly correlates with the
  situations a reader most wants to know about. The counterargument raised in
  review, that this inverts the argument of `docs/FEED-SPEC.md` section 5, is
  recorded and rejected rather than omitted.
- **D-015 is revised: warning infrastructure, not a reporting instrument
  alone.** The epistemic boundary does not move - no crossing prediction, and
  the 0 of 22 result stands. The standard does move. A reporting instrument
  that goes quiet has missing data; warning infrastructure that goes quiet
  tells its reader the sky is calm, so heartbeat, staleness and an explicit
  blind state become core requirements, end-to-end latency becomes a measured
  property, and T6 and T11 stop being formalities.
- **T7 is resolved after six releases of deferral, as scope rather than
  compliance.** Repository visibility is not an Audience C criterion: the two
  remaining blockers describe the quality of what a reader finds, not whether a
  reader may find it. A tree that must be complete before it is visible cannot
  be reviewed before it is complete, and the reviews are where F72, F73 and the
  0.16.0.0 audit came from.
- **T20 is done, and the assumption underneath it was false.** The OpenSky
  account exists and one authenticated read is measured (token 276 ms, states
  275 ms, one credit per call on the western box). The task was recorded as
  gating the drone tier. ADS-B cannot see the drone tier: Shahed-type munitions
  and missiles carry no transponder, and the feed shows only what chooses to be
  seen. The premise is corrected in place rather than deleted.

## 0.16.0.0 - 2026-08-10

Review release. No new capability: two defects found by auditing what the
previous two releases took for granted, and three claims demoted from assertion
to labelled assumption.

**F69, the inventory writer ate the freeze record beside it.**
`corpus_inventory.py --write-status` replaced `STATUS.json`'s `corpus` block
instead of merging into it and erased the D-012a holdout boundary, with the gate
passing because nothing read those fields. Repaired on both sides: ownership by
explicit list in `patch_corpus_block()`, and
`docs_audit.check_the_holdout_boundary_survives_in_the_corpus_block` as the
reader those fields never had. Two regressions, both verified red.

**F70, one counter for two different events.** `JoinReport.resolved` merged
"the message named the kind itself" with "the join supplied one", so `coverage`
took credit for regimes the join never touched. Split into `carried` and
`joined`, with `join_coverage` as the join's own figure; `resolved` survives as
their sum.

**Claims demoted to their actual provenance.** The threat-kind marker tables in
`mavo/sources/telegram.py` now carry `[assumption, unmeasured]` and name the two
failures a corpus review must look for, an over-broad `небезпека` and a lift
phrasing that inverts into a declaration; `tools/kind_coverage.py --sample N`
prints classified messages and near-misses from a seeded draw so that review can
happen before any coverage figure is quoted. T41's MTProto latency is an
inference from the protocol rather than a property, and its citation of D-010 no
longer claims a shared upstream that D-010 deliberately does not assert.

**In the 0.13.0.0 line, carried forward.** Three of four `border_distance.py`
spot checks are now measured against an independent border geometry rather than
against the author's recollection (Lviv 57.2, Lutsk 85.4, Uzhhorod 51.6 km,
each within 1.1 km of this tool); the Natural Earth positional error and the
sphericity cost are measured (median 0.0, p95 1.6, max 2.6 km; at most +0.31%)
rather than quoted from general knowledge; and the border-touching regression's
docstring no longer states as proven a geographic fact its assertion does not
test.

## 0.15.0.0 - 2026-08-09

**F68. The corpus was lost, and it had no inventory to lose it against.** Sixty
thousand posts, one copy, no checksum, no location recorded, under every
measurement this project publishes. The tree had a `MANIFEST.sha256` over its
own source files and nothing over the data those files analyse. Tier 1 means not
committed; it had been read as not tracked at all.

- `tools/corpus_inventory.py` writes `data/aggregates/corpus_manifest.csv`: one
  row per snapshot with id range, message count, byte size and SHA-256, and a
  header carrying the aggregate digest, the id range, the contiguity verdict and
  the date. Three separate questions kept in three separate columns: the digest
  answers *is this the same corpus*, contiguity answers *is it complete*,
  id_range answers *is it the right window*.
- `--write-status` patches the `corpus` block in `STATUS.json` from the
  inventory, because a figure retyped by hand from a measurement is a figure
  from memory with extra steps.
- **`docs_audit` now refuses a corpus-derived measurement with no inventory.**
  Any design-window figure in `STATUS.json` requires the manifest to exist and
  to agree with the pinned block. The rule is executable rather than remembered,
  which is the only kind this project keeps.
- **This release ships with that check red on purpose.** The corpus is being
  re-collected as it is written; the gate goes green when the inventory exists,
  and not before. A release that stayed green while its evidence base was
  unidentifiable would be the defect wearing the fix as a costume.

Recovery is possible because Telegram addresses posts by id: the same range
yields the same pages, so this is the same corpus fetched twice rather than a
new dataset. Whether it *is* the same is now a question with an answer, which is
the whole point of the release.

**Three backlog items and one decision, all from the same afternoon.** The
re-collection raised the question of what request rate the source tolerates
(T39), and the observation that a strike is measured in seconds rather than
minutes reframed it: polling is the wrong instrument for seconds however fast it
runs, and MTProto is a push interface that removes the interval entirely (T41).
Both are downstream of a number nobody has: how late the channel already is
relative to publication (T40). D-018 separates the two axes a move to cloud infrastructure gets confused
between: collection is one stream and does not scale, delivery does and arrives
with M2, and a host is an availability decision - with the consequence that a
change of address class restarts T39's ladder rather than continuing it. D-017
records what was refused along the way -
rotating addresses to raise throughput, which would measure a limit we do not
intend to approach, make availability depend on concealment, and cost the
standing to ask Polish institutions for an honestly consumable feed.

## 0.14.0.0 - 2026-08-09

**Sprint 9, T16. The means of attack becomes its own stream, and the regime
split becomes able to fire on real input.**

- **F67. Every regime rule was unsatisfiable on live data.** `kind` was read off
  the alert message; the channel emits it as a separate message, tied to a
  hromada, with its own lifetime, exactly as F25 recorded in sprint 4. Measured
  on the twenty real messages held as fixtures: 15 carry an alert state, 4 carry
  a kind marker, none carry both. The regime split is this project's central
  finding, and on real input it had nothing to split by.
- `KindEvent` and `KindState` in the schema, a `kind_events` table beside the
  alert table rather than a discriminator column on it, and `mavo/kinds.py`
  holding the index and the join. The join runs before the rules, so the rules
  are unchanged and still know nothing about where `kind` came from.
- **Ambiguity resolves to unknown.** Two kinds live over one oblast at the same
  moment, which is a mixed strike, leaves the alert UNKNOWN and counts the case.
  Picking the first, the newest or the more dangerous would each be a
  fabrication with a rationale attached.
- **The source outranks the assumption.** A declaration expires after
  `DEFAULT_KIND_TTL`, six hours, because one whose lift never arrives would
  otherwise stay attached to an oblast forever. A lift that does arrive is
  honoured whenever it arrives, even past the TTL: a number written in this
  repository does not get to shorten a statement made by the channel. The first
  draft of `KindIndex.active` capped it and that inversion is recorded in the
  code.
- Threat-kind messages previously parsed as nothing and were counted as
  unparsed. They now have a reader, so part of the old parse-failure rate was
  never failure.
- `tools/kind_coverage.py`: the measurement that decides whether any of this has
  coverage. It prints declaration counts, the declaration-to-lift interval
  distribution that replaces the assumed TTL, and join coverage at five
  candidate TTLs. **It cannot run here**: the corpus is tier-1 data and is not in
  the tree. Until it has been run against `data/raw`, the honest claim is that
  the regime split *can* fire, not that it *will*.

## 0.13.0.0 - 2026-08-09

**T32, and sprint 8 closes.** Distance to the Polish border, 127 of 127 areas,
computed offline and stored as a column. `AreaRef.border_km` was `None` for
eight releases; it is now three fields and an interval.

- **The column is an interval, not the scalar the criterion asked for.** The
  register gives a centre point, not a polygon, and a centre point puts
  Самбірський район 14.2 km from a border it shares an edge with. Five areas'
  intervals reach zero. `border_interval` renders `0-46 km`, which tells a
  reader the alert may be at the border and that the report cannot say more; a
  bare `14 km` would tell them something false to one decimal place. Deviation
  from T32 recorded in `TODO.md` and `docs/METHODOLOGY.md` rather than taken
  quietly: a criterion may move only when the replacement is harder, and this
  one is.
- `tools/border_distance.py` regenerates the column from the KATOTTG-to-OSM
  register join published by `ua-geo` (MIT) and `data/reference/poland_outline.json`,
  a 29 KB unmodified extract of the Natural Earth 10m Poland feature, vendored so
  the measurement is reproducible from the tree. Both source checksums and the
  method go in the output header. Geodesic point-to-arc, no projection, no
  runtime dependency; the count stays at zero.
- **A spot check caught the author.** Four settlement distances were written
  down by hand before the run. Lutsk was bounded at 90-130 km from an estimate,
  the tool measured 85.1 km and refused to write the file. A flat-earth
  cross-check gave 86.4 km, so the bound was the error and was widened with that
  reason recorded in the source. The four checks now run in the suite as well as
  in the generator, since the generator runs rarely and the suite runs always.
- A checkout without the generated column still resolves areas and reports every
  distance as `unknown`. The one thing it must not do is fall back to a
  plausible number.

## 0.12.2.0 - 2026-08-09

- **A prediction made in this repository's own working notes was wrong, and the
  correction is better than the guess.** The expectation was that the Government
  Centre for Security published its two catalogue datasets as PDFs, which the
  state technical standard rules inadmissible at every openness level. Measured:
  four resources, XML and HTML, all at **openness level 3**, all declaring an
  update frequency of *not applicable*. The entries are correct under the
  standard; XML is permitted at level 3 and HTML is only discouraged above it.
- **The corrected finding is narrower and harder to answer.** Level 3 is the
  level at which the standard recommends API delivery specifically so data can be
  machine-processed, so the publisher already sits at that threshold and
  publishes files. The gap is therefore not competence, not format and not the
  platform: **alerting messages are not treated as a category of data at all.**
  The category exists on the portal for air quality, with a dynamic API. For
  alerting it does not exist, and the publisher who would own it is already
  present and already compliant.
- That version of the claim cannot be met with "our format is fine" or "we
  cannot do this", because both are consistent with it.

## 0.12.1.0 - 2026-08-09

- **`docs/FEED-SPEC.md` section 3 rewritten around a document that already
  exists.** The Ministry of Digital Affairs publishes a *Standard techniczny*
  defining minimum technical requirements for public data, and four of the five
  properties this project asked for are already in it: re-use without a request,
  TERYT codes rather than prose names (the standard defines a *universal address*
  and states outright that it is not for human reading), ISO 8601 timestamps, and
  API delivery from openness level 3 with JSON per RFC 8259. The specification is
  now a citation with a table showing where each property already lives. A
  request nobody has to invent is much harder to decline than one somebody does.
- **The fifth property is marked as a gap in that standard rather than as a
  demand.** The standard describes how a *dataset* is formatted; a stream needs
  a different guarantee, namely a signal that it is alive. DCAT-AP's
  `accrualPeriodicity` declares an intended update frequency in the metadata and
  says nothing about now. For most public data that costs nothing; for alerting
  it is the difference between a quiet night and a dead system.
- **T8 stops being inconclusive.** The portal's full catalogue metadata was
  downloaded and searched: 1,510,768 resources, 29 datasets matching alarm,
  warning, siren, RCB, civil protection, crisis management or evacuation, and
  none of them a stream. RCB is in the catalogue with two datasets, both
  documents, neither flagged dynamic; IMGW publishes meteorological warnings;
  dynamic feeds exist on the portal, including an air quality API. The absence is
  specific to this category rather than to the publisher or the platform, which
  is a sharper claim than the one the document previously made.
- The limit of that measurement is stated where the figure is: absence from the
  open data catalogue is not absence from the world, and a non-public interface
  would never appear in it.

## 0.12.0.0 - 2026-08-09

**The schedule is removed. It rested on an assumption nobody had measured.**

- `docs/MVP.md` v3.0 gave every sprint a two-week calendar window and beta a
  date of 4 October. Those numbers rested on something never written down and
  never checked: that this project is worked on continuously. It is a weekend
  project, and the parser at the centre of sprint 7 took two afternoons spread
  across the days that were free. **A schedule built on an unmeasured assumption
  is the same defect class this repository removes from its own gate** (D-014,
  the alarm budget), and it is removed for the same reason: the number was
  invented rather than observed. The window column now reads `N/A` and beta has
  no date.
- What survives is what was always true and is checkable: the order of the five
  sprints, the dependency chain, and an exit criterion per sprint that is
  produced by running something rather than by declaring progress.
- **One date stays, and it is not an estimate of effort.** T6, the legal
  position, is due at the beginning of September. It is answered by counsel or
  it is not, and no engineering week shortens it. It carries a date rather than
  a condition deliberately: a condition like "before anyone else receives a
  notification" cannot be checked until it has already happened, which makes it
  an intention rather than a criterion, while a date passes on its own and the
  passing is visible.
- **`docs/FEED-SPEC.md` lands, with a correction to its own first paragraph.**
  The draft claimed four months of consuming the Ukrainian channel. That was the
  span of the corpus, 118 days of history retrieved in a single backfill, not
  the span of the work. Restating a true figure in a context where it means
  something else is the shape of several defects already in this log, and this
  one was caught before the document was published rather than after.
- The README status line says outright that the plan carries no dates and why,
  so that a reader who expects a roadmap is told the reason rather than left to
  infer one.

## 0.11.2.0 - 2026-08-09

**Documentation release, plus the check that would have caught it being wrong.**

- `docs/reviews/0.11.1.0.md`. The external review that produced F61 to F63,
  written to the convention every review session in this repository follows. It
  records what was repaired, the one finding raised and deliberately left for a
  sprint (T38, the border predicates that cannot fire on real input), four
  findings left untouched because each is a measurement or an owner decision,
  and what the review did not do. It describes 0.11.1.0 and is not updated
  afterwards: a review is a record of a moment, not a living document.
- **F64. A pin that nothing compared against the tree.** `STATUS.json` carries a
  `documents` block, eleven checks read `STATUS.json`, and none of them read that
  block against `docs/`. A document could be added unpinned and the gate would
  still print `pins hold` - which is exactly what it did while this release's own
  review document sat unpinned. The block looked like a check and was a sentence
  in JSON. `docs_audit` now compares it against the tree in both directions.
- The coverage figure quoted in the new review names the interpreter that
  measured it, applying that review's own finding about environment-dependent
  pins to its own numbers.

## 0.11.1.0 - 2026-08-09

**External code review.** Three defects found by composing contracts rather than
reading layers, each with a regression verified red before the fix; the lint net
widened to cover its own instruments. Entries F61 to F63 in `docs/METHODOLOGY.md`.

- **F61.** A valid-but-offsetless `datetime` attribute parsed cleanly, crossed
  `poll()` under the never-raise contract, and the store refused the resulting
  event at `append` (F52) - malformed content became an outage one layer up.
  A naive timestamp is now malformed at the parser and takes the unparsed path.
  `test_telegram.py::test_f61_a_naive_content_timestamp_never_becomes_an_event`
  asserts the poll-to-append composition itself.
- **F62.** `UrllibTransport` passed URLs straight to `urlopen`, which also
  speaks `file://`: a latent local-file-read behind constants. Non-http(s)
  schemes are refused as `SourceUnavailable`.
  `test_transport.py::test_f62_a_non_http_scheme_is_refused`.
- **F63.** A duplicated tag in `tag_map.csv` resolved to whichever row came
  later in the file - a contradiction inside the one artifact resolution
  trusts, absorbed by dict assignment. `AreaTable.from_csv` now refuses with
  `DuplicateTag`. `test_areas.py::test_f63_a_duplicate_tag_in_the_map_is_refused`.
- **The gate now audits its own instruments.** `make lint` covered `mavo` and
  `tests` while half the measured numbers in `STATUS.json` are produced in
  `tools/` and `tools/harness_mutation.py` is itself part of `verify`. Ruff and
  mypy now run over `tools` as well; the findings that fell out (three long
  lines, one union-attr) are fixed.
- **Five tools carried their own copy of the snapshot-name regex, two their own
  copy of the tag grammar and the western-oblast list** - the drift class F36
  names, one character at a time. `mavo/backfill.py` now exports
  `SNAPSHOT_NAME` beside the writer that defines the grammar, and the tools
  import `TAG` and `WESTERN_OBLASTS` from `mavo/areas.py` instead of restating
  them.
- `EventStore.append` names its columns instead of depending on schema order,
  and `replay` iterates the cursor instead of materializing the log a line
  after promising an iterator.

Found and deliberately **not** changed, because each is a measurement or an
owner decision rather than a repair: the `area_id` vocabulary split between
KATOTTG codes and the fixture slugs in `BORDER_OBLASTS` (dead today, a mine
under S8), the rules layer importing `Night` from the fixture module, R2's
endpoint-only westward test (changing the predicate changes measured gate
results), and the `content_hash` field separator (changing it breaks the
identity of stored rows). Recorded in the review, not in this log's fixes.

## 0.11.0.0 - 2026-08-09

**Sprint 7 closed.** On an amended criterion, and the amendment is the entry.

- `tools/consistency_check.py`. T36 required a hand-labelled sample because when
  the criterion was written no automated check appeared to exist. One did, and
  it was in the messages all along: the channel writes the area name twice, in
  prose and as a tag, and two independent copies of one fact can be compared by
  a machine. **38,520 of 38,521 comparable design-window messages agree,
  99.997%.** The single disagreement is an oblast-tagged damage report whose
  prose names the raion, correct at both levels. Observed area-resolution
  errors: zero.
- **The criterion change is recorded rather than assumed.** The replacement is
  not easier, which is the only defensible reason to change one after the fact:
  three orders of magnitude more coverage, ±0.02% where a hand sample gives ±5%,
  and weaker in kind because internal consistency is not truth. The residual is
  named: 9,701 messages carry a tag and no prose area, 20% of the corpus, and
  T36 is retargeted at exactly that population instead of retired.
- **A message class nobody knew about, found because the check disagreed with
  itself first.** An all-clear can carry a continuation list naming areas where
  the alert is *still running*. The first run compared it against the tag as one
  set and produced 1,203 false disagreements; separating them moved agreement
  from 96.972% to 99.997%. 5.2% of comparable messages carry one, naming 4,064
  areas, and **the pipeline records none of them** (T37). Two rows added to the
  information-loss table in `docs/DATA-FLOW.md`, both marked invisible, which is
  the defect class this project exists to attack.
- **The report's shape is now decided by measurement, not preference.** 86.7% of
  comparable messages name one area; the tail runs to eight and stops there. One
  line is the default form, a list handles 13.3%, and eight fits a phone screen.
- The run before that measured mostly the probe's own regex: `(?:в|у|на)` with
  no word boundary matched the `на` ending `Повітряна`. Third instance in one
  session of an instrument reporting its own defect as a property of the
  material. Repaired by keeping only candidate names the map already knows,
  because `район` is an ordinary noun too and no pattern over that word can tell
  an administrative unit from the area of an old town.
- The one ambiguous tag resolves by context: `Покровська_територіальна_громада`
  appears beside `Нікопольський район` and `Дніпропетровська область`, which
  identifies the Dnipropetrovsk one. 127 of 127 once the row carries that reason
  (T33).
- `AreaTable` gains `tags` and `names` as read-only views, because a probe had
  been reaching into the private mapping for the vocabulary.

## 0.10.3.0 - 2026-08-09

- `tools/label_sample.py`, the instrument T36 needs and the last thing that can
  be built for sprint 7 without a person reading Ukrainian. `draw` writes a
  sample in two strata: messages that resolved to an area, which test whether
  resolution is correct, and messages whose tags resolved to nothing, which test
  whether the unknown-tag path triggers on the right thing. `score` reads the
  labelled file back and reports the error rate with a Wilson interval.
- **The draw is seeded and fingerprinted, and score recomputes the fingerprint.**
  A sample that can be redrawn until the number looks acceptable is not a
  measurement. Changing the seed is allowed and changes the fingerprint;
  changing it silently is what the check makes impossible.
- **`score` refuses a partially filled file.** A sample scored as if complete is
  a measurement of the rows somebody found easy, and refusing is the whole point
  of the check.
- The sample carries message text and therefore defaults under `data/raw/`,
  which is git-ignored: a committed file of channel content is a tier-1 artifact
  under `SECURITY.md` regardless of how public the source is.
- **Harness attack A13 (MT14)** promotes the F60 control from a test verified by
  hand this morning to one the mutation run verifies on every invocation. The
  adversarial reading is what makes it an attack: the channel's vocabulary
  drifts on its own schedule, and one unrecognised tag in a message that names
  an oblast in prose produced a warning naming the wrong place. Twelve attacks,
  eleven mutation-verified.

## 0.10.2.0 - 2026-08-09

- **F60. An unknown tag was overwritten by a prose guess.** The sprint 7
  fallback fired whenever the tag path produced nothing, which is wider than its
  justification: a message carrying a tag the map does not know, and mentioning
  an oblast in prose, resolved to that oblast from the table that scores 0 of 20.
  The unknown tag was reported separately while the event carried the guess.
  Found by running the sprint's own mutation check, whose failure printed
  `assert 'lviv' != 'lviv'` and exposed the wider condition. A message whose tags
  resolve to nothing now returns no classification, so the unknown tag is the
  only outcome, and the fallback is reachable only from untagged messages.
- **The README now states where the information comes from, in full.** One
  signal source, the public channel preview, with no token and no agreement
  behind it; two APIs that are not independent of it (D-010); the state register
  as an offline file under CC-BY (D-016); ADS-B registered as valuable and not
  blocking; and no Polish-side feed found that is both machine-readable and
  timely (T8). Everything the tool says about Ukraine is `reported`, there is
  exactly one source, and losing it is total.
- **A section on why a quiet west is the good news**, because the instinct runs
  the other way. 5.73 episodes a week and 1.56 region-wide means the volume
  regulates itself without the ceiling D-014 removed, a rare message keeps its
  meaning, the filtering is the channel's own and costs nothing, and twenty-two
  region-wide episodes in ninety-nine nights is few enough that a person near the
  border can check the tool from memory. With the honest other half beside it:
  the same quietness makes a predictor impossible to validate, which is why this
  reports instead (D-015, F58).
- Every document in the README table is now a link, and `docs_audit` fails the
  build on a relative link that resolves to nothing. The documentation table is
  the map a reader uses before they trust anything else.

## 0.10.1.0 - 2026-08-09

Sprint 7 shipped, and a negative result recorded beside it.

- **`mavo/areas.py`: area resolution by the channel's own hashtags.** F23's
  repair. `classify` now prefers the tag the channel attached, resolved through
  the versioned 127-row map to a KATOTTG code and an oblast, and falls back to
  the oblast-name table only for the 0.66% of messages carrying no tag (T34).
  The fallback is kept rather than deleted, because deleting it would change
  what an untagged message means before anyone has read one.
- **Unknown tags are reported, never absorbed.** `ParseReport.unknown_tags`
  carries them to the caller. A tag the table does not know is a finding: the
  channel named a new area, or a name drifted (T33). A fallback that mapped it
  onto something plausible would make the day a new raion appears look exactly
  like every other day. It does not raise either, because content must never
  become an outage.
- `AreaRef.border_km` is `None` and stays `None` until S8 measures it (T32).
  Unknown prints as unknown; a caller rendering it as 0 would put a Polish
  reader on the border.
- Ten regressions in `tests/test_areas.py`, mirrored as the sprint's record in
  `tests/test_sprint7.py`. The load-bearing one asserts that a message naming
  one oblast in prose and tagging a raion in another resolves to the tag, which
  is the difference between sprint 7 and no sprint 7.
- **Measured, and against the project's own earlier hope:** the design window
  holds 81 western episodes, 22 of them touching all 36 western raions, and
  Polish sources report no airspace violation on any of the four busiest western
  nights. A predictive rule would have scored 0 of 22. Under D-015 that is not a
  finding against the project, it is the base-rate argument arriving as an
  observation, and it is the strongest available confirmation that the
  predictive framing was correctly dropped one release earlier. Labelled
  `reported, absence of evidence`, with T35 recording the check that would make
  it a measurement.
- The volume figures a western-only report would produce, now in
  `docs/CHANNEL.md`: 5.73 episodes per week, 1.56 of them western-wide. The
  distribution is bimodal, 22 episodes at 36 areas against 39 at one to four,
  which decides that the report needs two message forms rather than one
  parameterised one.
- A correction to this project's own tool: `west_activity` divided episodes by
  *active* nights and reported 11.12 per week. The denominator was the subset in
  which the phenomenon occurs. Corrected to 99 nights throughout, giving 5.73.
- **S7 is not closed, and this release corrects a claim that it was.** Its exit
  criterion has two halves: every tag resolves or is marked unresolved, which is
  met, and a hand-labelled correctness sample, which does not exist (T36).
  Recording the sprint complete on the strength of the countable half is the
  failure the criteria table was written to prevent. The remaining windows are
  pulled forward two weeks and beta moves to 4 October, but **T6's deadline does
  not move**: gaining engineering time buys nothing against a decision blocker,
  which makes it now the most likely cause of a slip.
- `docs/reviews/0.10.1.0.md` covers this release and the four before it in one
  pre-push review, and `docs/MANUAL.md` documents `unknown_tags` as the field to
  watch next.
- The standing assumption that incursions are deliberately organised against the
  Polish border rather than spillover is recorded as **speculation**, used
  nowhere in the code, and present only to stop the predictive framing being
  revived on the grounds that a longer corpus would fix it.

## 0.10.0.0 - 2026-08-09

The source turned out to be structured, and that changes three sprints.

- **`docs/CHANNEL.md`, and it is the most consequential measurement in the
  project so far.** 99.34% of design-window messages carry a hashtag naming the
  area and its unit type: `#Харківський_район`, nominative, spaces as
  underscores, unit word explicit. 127 distinct tags across 99 nights, of which
  126 resolve to a unique code in the Ukrainian state register. The parse
  problem was never vocabulary; nobody had read the structure.
- **F23 is explained rather than only recorded.** The shipped table searched for
  oblast names in message text and scored 0 of 20. The channel emits an oblast
  tag in 515 of 69,676 occurrences and names raions the rest of the time, so the
  table could not have scored above zero. Two sprints had been planned around
  the wrong diagnosis.
- **The east-west split is the product filter, arriving for free.** 2,456 of
  69,676 tag occurrences (3.5%) are western oblasts; the rest are front-line
  raions 900 kilometres from any Polish reader. The channel labels the
  difference itself, so the filter needs no classifier to be trained or trusted,
  and a western-only report has a naturally small volume because the west is
  naturally quiet.
- **F59. A probe presented an arbitrary match as an attribution.** The
  text-matching probe reported 16.56% and attributed its busiest match to Lviv
  oblast; the text was `Миколаївський район`, in Mykolaiv oblast. Two defects:
  the first entry of a colliding stem was printed as geography, and restricting
  the register to western oblasts made a nationally colliding stem look clean. A
  restriction on the register is not a restriction on the text. Corrected lower
  bound 6.06%, and 77 of 445 stems in scope collide somewhere in the country.
- `data/reference/tag_map.csv`: tag, count, unit, register name, oblast, KATOTTG
  code, status, note. Two rules were needed and are recorded in the file rather
  than hidden in code: composite `м_X_та_Yська_територіальна_громада` tags
  resolve on the member after `_та_`, and `#ВолодимирВолинський_район` has no
  register entry because the register renamed it. That second one is why the
  file has a `note` column: **the channel and the register are two
  independently evolving vocabularies** (T33).
- `tools/west_activity.py` measures what a western-only report would have said
  and how often, in episodes rather than messages, because an alert and its
  all-clear are one event. `tools/register_probe.py` keeps its corrected upper
  and lower bounds and its structural axes.
- S7's exit criterion sharpened from a hit rate to two countable things: every
  tag resolves or is explicitly unresolved, and a hand-labelled sample agrees on
  the message the tag sits in. T34 asks what is in the 0.66% of messages with no
  tag at all, which may be administrative posts or may be the ones that matter.
- `NOTICE` carries the CC-BY attribution the register's licence requires, and
  `data/reference/` is named as a committed tier-2 directory for derived lookup
  tables with their provenance.

## 0.9.2.0 - 2026-08-09

- `tools/register_probe.py`. S7's first question, asked rather than assumed:
  does the state register's wording appear in what the channel actually emits?
  The shipped table keyed on oblasts and scored 0 of 20 (F23); the register
  carries raions and hromadas, and whether its *names* survive the channel's
  *inflection* is empirical. The probe reports the share of design-window
  messages carrying at least one register name, broken down by category and
  oblast, plus how many register entries never appear at all. Both halves are
  printed because a hit rate carried by three stems is a different situation
  from the same rate spread across the register.
- It measures presence, not correctness, and says so twice. Matching is on a
  truncated stem because Ukrainian inflects (`Володимирський` against
  `у Володимирському районі`), which trades precision for recall deliberately:
  the question is whether the vocabulary is there at all, and over-matching
  errs in the direction the hand-labelled sample will catch.
- **The register located and measured** [measured, by retrieving it]:
  `kaminarifox/katottg-json`, `orderDate` 2024-01-19, 31,751 items; restricted
  to the eight western oblasts, 36 raions and 484 hromadas. **It declares no
  licence**, so it cannot be vendored into an Apache-2.0 tree whatever its
  contents. The codifier itself is a Ukrainian government publication and open,
  so T31 now requires the official source with its URL, version and retrieval
  date, and treats the GitHub copy as a cross-check rather than the artifact.
- T31 renamed from KATOTTH to KATOTTG. The earlier spelling followed one English
  transliteration and matched nothing any source publishes, which is a small
  error of the kind that costs an hour to a contributor searching for the file.

## 0.9.1.0 - 2026-08-09

- `docs/MVP.md` rewritten to v3.0 against D-015, with section 1 stating what
  each old criterion was measuring and why the replacement was necessary rather
  than convenient. The paragraph headed "the thing that does not compress" is
  gone with the framing that produced it: crossing scarcity blocked validating a
  predictor and does not block validating a report, so the autumn deadline
  became reachable by narrowing the claim rather than by working faster.
- **Five sprints to beta, dated, with checkable exit criteria.** S7 area
  resolution to 23 Aug, S8 the report to 6 Sep, S9 real time to 20 Sep, S10
  delivery to 4 Oct, S11 hardening to 18 Oct. Each exit criterion is a number
  produced by running something: a measured hit rate, a stated error rate, a
  latency distribution, a delivery time through Do-Not-Disturb, a clean-clone
  `make verify`. Beta is defined in one sentence so it cannot drift, and what
  beta is not is listed beside it.
- The dependency chain is stated so a slip propagates visibly, and T6 is marked
  as the one track no sprint can absorb: if the legal position is not recorded
  by 5 October, beta slips to that date plus two weeks and the slip is reported.
- Backlog statuses realigned: T15 and T31 promoted to the centre of S7, T16 to
  S7 as output rather than a rule feature, T14 and T20 deferred out of the beta
  plan because ADS-B was a prerequisite for an alarm tier that D-015 removed
  from the critical path, T11 restated as the question of whether recipients
  exist rather than a budget calibration.
- Section 9 names the one sprint whose difficulty is genuinely unknown, S7, and
  states the response if the hit rate comes back low: report it and re-plan. A
  report that names the wrong rajon is worse than no report, because it is
  actionable.

## 0.9.0.0 - 2026-08-09

The thesis is restated. This is a scope change, not an edit.

- **D-015. The tool reports a picture; it does not predict a crossing.** Whether
  a munition crosses depends on what air defence brings down, where the debris
  of an intercepted one falls, a drone losing its way, and an adversary's
  choices minutes earlier. None of that is in any feed reachable from here, so a
  predictor would be claiming to see what is not there. What is observable now
  is the Ukrainian-side picture: areas under alert, intensity, named means, and
  kilometres to the border. On 30 July the whole episode lasted thirteen
  minutes, and nothing available to a private person filled the minutes before
  it.
- Consequences, each of which silently changed what other work is worth doing:
  the dozen crossings stop being the target variable, so T28 is deferred and the
  corpus no longer has to be long enough to contain them; the 57% base rate
  stops being the number to beat; the gate applies to an alarm class alone, if
  one is ever built, and the reporting tier is judged on correctness, latency
  and completeness, all measurable on the corpus in hand.
- **D-016. Geocoding is a versioned file, not a service call.** KATOTTH as data
  in the repository, joined to OpenStreetMap geometry, with distance to the
  Polish border precomputed as a column. A commercial API would give the same
  numbers plus a key in the warning path, a rate limit where latency is the
  product, and a third party learning which rajons a Polish user asks about at
  three in the morning. T31 and T32 record the work; area resolution is now the
  core of the product rather than a supporting gazetteer.
- **F58. One corpus was sized for two different requirements.** Sized for
  message variety, which it satisfies, then assumed to be the evidence base for
  scoring a rule against crossings, for which 99 design nights give an expected
  0.81 positives. The single crossing in the corpus period falls in the holdout.
  It took a measurement to see: the threshold sweep produced a cost axis
  immediately and then had nothing to say about recall, and the silence was the
  finding.
- **The measured block in `STATUS.json` is now partly recomputed.**
  `candidate_rules_passing_gate` had read 0 for three releases after D-014 made
  it 1, in the one block that states an outcome rather than a count. The audit
  re-derives that field and the policy firing rate on every run; the rest of the
  block stays a typed claim and the check says so rather than implying more.
  The channel-volume figure now carries both the measurement (514/day over the
  corpus) and the older single-window inference (650/day), labelled separately.

## 0.8.1.0 - 2026-08-09

- `tools/threshold_sweep.py` gains an hourly axis, because the nightly one
  measured flat on the real corpus. Every night in the design window carries
  more than 120 messages, at roughly 490 a night, so a per-night volume
  threshold separates nothing: the channel is loud continuously. The new axes
  take each night's busiest clock hour, filtered and unfiltered. The maximum
  rather than the mean, because a night with one violent hour and eleven quiet
  ones is the shape being looked for and a mean erases exactly that night.
- The first real run also corrected a prediction made in this repository's own
  planning: the area filter was expected to match nothing, on the strength of
  F23's 0-of-20. It matched 1.05%, 510 messages of 48,540. The channel does
  sometimes name an oblast, rarely, and a twenty-message sample was too small to
  see it. The filtered sweeps now print with an explicit warning that at that
  coverage they measure the nights on which the channel happened to name an
  oblast, which is a different population from the nights of western activity.

## 0.8.0.0 - 2026-08-09

The attention budget is gone. A lift floor takes its place.

- **D-014, superseding D-007 and D-008.** The two alarms per week limit is
  removed: not a gate condition, not a constant, not an allocation refused at
  construction. It encoded an assumption about how a recipient behaves at a
  given notification frequency and nobody had measured it. Recipients who care
  leave the tool on and moderate their own push settings; recipients who do not
  will mute it. Modelling that from an armchair and hard-coding the model as a
  refusal is the error this project refuses everywhere else.
- **A lift floor replaces it, because removing the condition exposed what it was
  accidentally doing.** With the rate ceiling gone, a rule firing on every
  campaign night has perfect recall and p = 1e-03 and would pass while telling
  the recipient nothing the date did not. The gate now requires the *lower bound*
  of lift to clear 1.50, which states the requirement directly and states it
  pessimistically, because a positive class of twelve moves a point estimate by a
  factor on one night. Measured: 57% of nights gives 1.01 and fails, 30% gives
  1.92, 14% gives 3.70.
- **What was lost is written down rather than argued away.** Alarm fatigue as an
  attack surface is no longer refused by construction. Harness attack A5 and
  threat-model row MT5 are retired with their controls; A4 is rewritten against
  the new floor and is mutation-verified in the slot the old condition held. The
  trade is stated in D-014 and again in F57.
- **Measured consequence, recorded rather than tuned.** On the adversarial
  synthetic history `R1-border-active` now passes the gate at 2.52 alarms per
  week with a lift lower bound of 1.69. Through 0.7.x nothing passed. The margin
  over the floor is thin and the history is synthetic.
- **F56: a defect entry was itself wrong.** F55 claimed `MAX_ALARMS_PER_WEEK`
  did not exist in the package. It did, in `mavo/baserate.py`; the check that
  found its absence imported it from `mavo.policy` and read one failed import as
  a fact about the package, then replaced a correct citation with a different
  one. Corrected in place with a pointer rather than deleted, because a log whose
  entries can be wrong is only worth reading if the wrong ones are marked.
- T29 records the honest replacement for the removed number: measure mute rate,
  unsubscribe rate and time to first mute from the first week the channel exists.
  If disengagement turns out to be sharply frequency-dependent, a rate condition
  returns to the gate with a measurement behind it, on D-014's own stated terms.

## 0.7.3.0 - 2026-08-09

- `tools/threshold_sweep.py`. The scenario tables argued about feasibility from
  assumed firing rates; this measures the real one. For each candidate
  intensification threshold it reports nights above it, the share of all nights,
  and the implied alarms per week, over the design window only. It refuses every
  page above the boundary frozen in `STATUS.json` and prints how many it refused,
  because a sweep that cannot prove it stayed inside the design window is not
  evidence (D-012a). It writes nothing.
- Two sweeps, because one of them works today and one does not. Volume needs no
  classifier and is usable now. The area-filtered sweep prints its term coverage
  on every run, and when coverage is zero it says so in words instead of
  printing a table of zeros: that output is F23 reporting itself, not a property
  of the nights, and a table of zeros would be a measurement of nothing.
- The tool is silent on recall by construction and says so twice. It knows the
  cost of a threshold and nothing about what the threshold catches, which is
  half the gate. T28 records what is missing: a dated, sourced crossing list.
  The positive class has lived in prose since the beginning, which is enough to
  reason about sample size and not enough to score a rule.

## 0.7.2.0 - 2026-08-09

- `docs/DEPLOYMENT.md`, a plan with open decisions marked as open. The daemon is
  the first component of this project with an identity on a machine: it
  persists, it is scheduled by the operating system, and it makes outbound
  requests on a timer with nobody present. Security tooling forms an opinion
  about that object whether or not anyone declares an intent, so the document
  states the full egress inventory, the endpoint identity work on each platform,
  and what each costs.
- The scheduling shape is called out as the part that goes wrong. A timer-shaped
  job would run, log cleanly and silently deliver none of M0's value: the
  skipped-message counter is computed by comparing post ids between consecutive
  polls of one live source, so a process respawned every minute resolves it to
  `unknown` forever, and that counter is the reason the daemon exists.
- Containers get a case rather than a verdict. Not for dependency isolation, of
  which there is none to isolate, and not as a committed artifact with a base
  image pin that no audit here checks. Yes as an instrument for the T7 onboarding
  probe now, and yes as the unit of deployment at Audience D.
- A defect found by reading rather than running, and recorded as unproven:
  `DirectoryLock` decides liveness with `os.kill(pid, 0)`, and pids are per
  namespace, so two containers on one volume could both hold the lock. T26 is to
  reproduce it before it becomes a threat-model row, and to record the negative
  result if it does not.
- T25 (where the daemon lives), T26 (the lock), T27 (jitter from the first
  commit of M0, because adding it later invalidates the interval measurements
  that would justify tightening the poll).

## 0.7.1.0 - 2026-08-09

- `docs/OBSERVABILITY.md`, a plan and marked as one. Shadow mode's product is a
  record of decisions that were never sent, so at M0 the log stops being a
  diagnostic and becomes the deliverable. A JSONL sink at DEBUG independent of
  console flags, because an audit trail whose completeness depends on which flag
  someone passed is not evidence; a reader that imports the stage vocabulary and
  is imported by nothing, because a progress indicator wired into the run would
  be a second statement about where the run is and would start by disagreeing
  with the log.
- Two constraints in it are this project's own rather than the pattern's. The
  renderer distinguishes three outcomes, not two: a stage that could not measure
  prints `unknown` and a stage that measured nothing prints `0`, and an
  acceptance test fails a rendering that shows `skipped=0`. And the sink carries
  no message text by default, because a log echoing bodies would put holdout
  content in front of the author during ordinary operation and spend the D-012a
  split without a decision to spend it.
- T23 and T24 record the work and the guarantee, with acceptance written before
  the code so it cannot be adjusted to whatever the code turns out to do.

## 0.7.0.0 - 2026-08-09

A scope correction, and the two documentation defects that hid behind it.

- **F53. The notification plan declared public distribution out of scope.** The
  project's target scope is a publicly available warning system, so that
  sentence misstated the destination with the confidence of a decision. It
  survived a full release because everything around it agreed: MVP.md topped out
  at a portfolio artefact, T6 asked counsel about a private circle, and the
  threat model deferred output-channel rows on the strength of a small trusting
  audience. A coherent smaller project that no check could contradict, because
  every check here verifies that documents agree with each other and these did.
- `docs/MVP.md` gains **Audience D, a publicly available warning system**, with
  its blockers typed: the holdout gate, a measured alarm rate from shadow mode,
  a legal position covering strangers rather than a named circle, a budget
  calibrated on more than two conversations, a delivery path with an
  availability target, and a subscription route that is not one Android app in
  English. The gap between C and D is deliberately larger than the gap between
  A and C, because that gap is the honest distance to the point of the project.
- `docs/MOBILE.md` replaces its incorrect closing section with `Sequencing, not
  exclusion` and a new section on what public availability changes: the budget
  becomes a distribution rather than one person's tolerance, blast radius
  replaces individual harm in the threat model, delivery acquires the project's
  first availability target, and accessibility stops being optional.
- **F54. An access blocker outlived the access problem.** Two MVP rows read
  `blocked on the token` after the corpus was retrieved without one, and one of
  them had been satisfied since sprint 4. A row mistyped as `access` is a row
  nobody attacks, which makes the error self-preserving.
- **F55. Two figures were written from memory.** `COMPUTATION.md` cited a
  constant that does not exist in the package, and `MOBILE.md` called an
  inference from one 14.7-hour window a measurement, when the corpus gives a
  real one (~514 posts/day across 118 days). Provenance laundering: a label
  improves as a claim is copied, because the copy keeps the number and drops
  the qualifier. T22 proposes the cheap partial guard.

## 0.6.2.0 - 2026-08-09

Two claims the repository made about itself and did not check.

- **The quickstart now has a real-data path.** Everything a reader could run in
  sixty seconds was synthetic, which flattered the project twice: the numbers
  came from a generator, and the one shipped defect a newcomer would actually
  meet was reachable only by reading the manual. Three commands against the live
  public channel, with the honest expectation stated beside them: roughly twenty
  messages in, almost none parsed, because F23 is real and prints itself.
- **The repository size block is recounted rather than remembered.** The README
  said these figures were measured at each release and pinned; nothing checked
  them, and all four rows were stale by a release or two while reading as
  authoritative. `docs_audit` now recounts the tree and fails on disagreement,
  with the counted definition written into the check rather than left to
  reinterpretation. Same class as F31, in the block that describes the
  repository to a reader who will not open it.
- `docs/ARCHITECTURE.md` gains the design-document row its layout table was
  missing, and its "what is not here" list now points at `docs/MOBILE.md` for
  the output channel and names `mavo watch` as what turns the skipped-message
  counter from `unknown` into a measurement. A section listing absences is only
  useful while the absences are current.

## 0.6.1.0 - 2026-08-09

One document, and the gap it closes is an audience gap rather than a defect.

- `docs/BRIEF.md`. Every document in this repository is written for someone who
  already accepts why the project exists: FOUNDATIONS argues with a contributor,
  COMPUTATION argues with a statistician, THREAT-MODEL argues with an attacker.
  None of them is readable by the person most likely to ask the sharpest
  question, which is someone outside the field who wants to know whether the
  thing works. The brief states the 57% base rate before it states the thesis,
  names the 0-of-20 classifier failure and the measured null in plain
  language, and ends with the six questions that would expose a weak answer.
  Convention adopted from `pirx`, where the brief is the document non-technical
  readers actually finish.
- **D-002 restated as the general rule it always was.** The exclusion was
  documented as a case: one named covariate, tested and rejected. It is now
  documented as the procedure that case established, which is what actually
  binds future work: a candidate covariate is admitted only after a
  pre-registered directional test on the full attack-density series, and one
  that measures null is excluded mechanically rather than left lying around
  looking plausible. The measurement is unchanged and still quoted in full: 738
  attack nights, 87,093 munitions, Rayleigh R = 0.013 with p = 0.95, Spearman
  r = +0.03 with p = 0.44. What is gone from the documents is the variable's
  name, which was doing no analytical work; the terms stay enumerated in
  `tests/lint_limitations.py`, because a guard has to name what it forbids.
  The lint marker and its README bullet are renamed to
  `no_excluded_covariate` accordingly.
- The convention has a rule worth stating: the brief simplifies but never
  flatters. Where it rounds a mechanism, it says so; where a number is a guess,
  it carries the same label it carries in FOUNDATIONS. A brief that reads
  better than the evidence supports is marketing with a repository attached.

## 0.6.0.0 - 2026-08-09

An external review read the tree adversarially and three of its findings were
defects, one of them in the live parse path. Entries state the defect.

- **F50.** The page-parse regex required time-before-text; the live page puts
  the time in the footer, after the text. Every live-parsed event carried the
  previous message's timestamp, the first text on the page was dropped, and the
  suite could not see it because the page fixture was synthetic and written in
  the regex's order - a fixture encoding the code's assumption, F1's class one
  layer down. Parsing is per `data-post` block now, the fixture is the live
  order, and harness A12 (MT13) mutation-verifies the pairing.
- **F51.** Backfill snapshots were written non-atomically, so an interrupt
  mid-write could plant a truncated page whose filename claims the full id
  range - invisible to `--resume` and to `contiguity_gaps`, which reads ranges
  from names. Snapshots now write to scratch and `os.replace`.
- **F52.** The store's replay order (ISO text, lexicographic) was chronological
  only by the accident that no source with a non-UTC offset had ever met the
  naive-datetime fixture generator in one store. The store now normalizes to
  UTC at append and refuses naive timestamps (`NaiveTimestamp`); the content
  hash spells one instant one way regardless of reported offset; the generator
  emits aware-UTC.
- **D-013.** `content_hash` keeps excluding `kind` and text, and the reason is
  now written down: a store is a parser's reading of the raw corpus, rebuilt by
  a new parser rather than appended over - the path where a re-ingest silently
  kept the old parser's rows is closed by convention and by the decision log.
- `is_degraded` joins `is_clear` and `is_actionable`: the docstring had promised
  a degradation predicate that did not exist, which is README-claim drift living
  one file below the lints that catch it. Written by negation in the safe
  direction - a fifth state is degraded, and loud, by default.
- `UrllibTransport` local logic (size cap, exception mapping, lossy decode) was
  untested at 68% coverage; the size cap is a threat-model control and an
  untested control is an unmeasured one. Four tests, no network.
- The defect-count badge is now pinned: STATUS.json against the methodology's
  F-entries, the README badge against the pin.
- Entity decoding via `html.unescape` (the hand map missed numeric entities);
  `<br>` in both spellings becomes a newline, because the sprint-7 classifier
  reads line structure. Two unreachable superstring rows dropped from the
  pattern tables. The directory lock takes creation atomically (`O_EXCL`).
- `docs/COMPUTATION.md` states the statistical machinery the thesis stands on;
  `docs/MOBILE.md` plans the notification channel and its MVP.

## 0.5.5.0 - 2026-08-09

Documentation raised to the level a contributor joining cold actually needs, and
two new checks so the additions cannot rot.

- `docs/MECHANISMS.md` rewritten from eight sections to twenty-five, one per
  mechanism, each with its code location, its constants, **the alternative that
  was rejected and why**, the failure it prevents, and the harness attack that
  guards it. The rejected alternative is the part that was missing: a document
  saying what the code does is a worse document than one saying what it does not
  do and why not.
- `docs/ARCHITECTURE.md` gains a module reference with the public surface and
  invariant of every module, a section naming **the four boundaries** and what
  each one buys, extension points with what landing each one requires, and the
  repository layout beyond the package.
- `docs/METHODOLOGY.md` gains a generated defect index and a section on **the
  four recurring defect classes**. Thirty-two entries reduce to four shapes, and
  a contributor who learns the shapes will recognise the next one faster than
  the last one was recognised.
- `docs/THREAT-MODEL.md`, `docs/MVP.md` and `docs/DECISIONS.md` gain header
  blocks in the same convention as the rest.
- README gains badges, a statistics table, and a reading map by intent. Only the
  CI badge is live; **the static ones are claims**, so `docs_audit` now fails the
  gate when a badge value disagrees with `STATUS.json`. Verified red by inflating
  the coverage badge to 99.90%.
- `docs_audit` also resolves every in-document anchor link. Six documents now
  carry a contents index, which is six new surfaces for the drift class that has
  produced four defects here already. Verified red by renaming a section.
- Statistics pinned in `STATUS.json`: 2,184 lines of package against 4,890 of
  documentation, a ratio that is deliberate.

## 0.5.4.0 - 2026-08-09

The corpus exists, and the boundary is frozen before anything reads it.

- Corpus retrieved: ids 260841 to 321520, 60,680 posts across 3,034 pages,
  2026-04-13 to 2026-08-09, contiguous, 313 MB.
- D-012a computes and freezes the design/holdout boundary at id 309381:
  48,540 posts for design, 12,140 for holdout, 20.0%. Computed
  from post ids with no message content read, which is the only thing that makes
  it a holdout rather than a test set chosen with hindsight.
- **Campaign nights are invisible in a daily count and visible hourly.** Daily
  volume is flat: median 590, max 764, a ratio of 1.29. Hourly volume runs a
  median of 25 against a maximum of 112. Routine alert and all-clear pairs from
  the whole country dominate the daily figure. The redesign must label candidate
  campaign windows by hour; the plan of finding them by day would have found
  nothing and concluded there was nothing to find.
- The hourly tail thins smoothly rather than stopping at a round number, so the
  channel has no throughput ceiling. This matters before anyone computes a
  vector from an activation sequence, because a capped channel would reorder
  and batch under load.
- Daily volume drifts about 20% upward from April to August with no step change,
  so the channel did not alter its format inside the corpus and the older window
  is usable for design.
- F49: the sixfold volume change reported while reading the backfill output was a
  division error, corrected to 25%. Recorded because the wrong number was the
  interesting one, and interesting is how a number reaches a document.

## 0.5.3.0 - 2026-08-09

Three defects in `backfill`, all found by running it against the real channel
for twenty-five minutes rather than by reading it. None of them threatened the
corpus; all three were in what the tool tells the operator.

- F46: interruption was not one of the five stop conditions, so Ctrl-C produced a
  stack trace and a run that had retrieved 1150 pages did not say so. It is now
  the sixth, named in the report like the others. Every stop condition in the
  original list was one the channel produces; the operator was not modelled as a
  source of endings at all.
- F47: two runs could share one output directory silently. The corpus survives it
  because snapshots are named by id range, but the request rate doubles against a
  service whose tolerance is measured only over a burst of twenty. An advisory
  lock carrying the holder's pid now refuses with exit code 6, and takes over
  from a dead holder rather than requiring a cleanup step nobody remembers.
- F48: a 2800-page run printed nothing for twenty-five minutes, so working and
  hung looked the same. Progress goes to stderr every 25 pages; stdout still
  carries only the report, so a redirect yields a clean artefact. `--quiet`
  suppresses it.

## 0.5.2.0 - 2026-08-09

Documentation for contributors. No behaviour changed.

- `docs/FOUNDATIONS.md`: the observations and assumptions the project rests on,
  six assumptions each with its falsifier, the provenance table, and the section
  that says what would make this project stop. Includes the assumption most
  likely to be argued with, that attention is a finite resource owned by the
  recipient, recorded together with the challenge to it rather than as settled.
- `docs/DATA-FLOW.md`: the data architecture. One message from byte to verdict
  across seven stages, the corpus as a parallel pipeline that deliberately stops
  early, the three data tiers, and a closing table of every stage that can lose
  information and how that loss is made visible. Invisible loss is the defect
  class this repository exists to attack, so it gets its own table.
- `docs/ARCHITECTURE.md` restructured as the infrastructure document: components,
  the four dependency rules with what enforces each, process and deployment
  shape, and a section naming what is deliberately absent. Architecture and data
  flow were one document and answered two questions badly.
- `docs/MANUAL.md` gains the header block, contents index and glossary in the
  `pirx` convention, plus a section 9 glossary of twenty-two terms.
- `CONTRIBUTING.md` gains a reading order.

## 0.5.1.0 - 2026-08-09

- `mavo backfill --resume` continues below the lowest id already on disk and
  prints where it started. Without it an interrupted run re-walks everything it
  already holds, which on the 2900-page corpus is the entire run again. It
  refuses rather than choosing when combined with `--before`: two cursors, one
  loop, and a start point that depends on an unprinted argument is a start point
  the output cannot be read without.
- T21 closed with a stated limit. 0.5 s and 0.2 s both measured clean over 20
  requests, with `posts=400` in each, so the service was not silently truncating
  pages. **The default was not lowered.** A burst of 20 does not license a claim
  about a run 145 times longer, and a default is a claim; that is the F44 pattern
  and it is refused here on purpose.
- Channel measurements table added to `docs/METHODOLOGY.md`, including the row
  that says what remains unmeasured.

## 0.5.0.0 - 2026-08-09

Sprint 6, part one. The corpus is retrieved rather than awaited.

- F44: for two sprints this repository held that the corpus could only be
  collected forward in time, because the channel page is a twenty-message
  window. That was true of `mavo collect` and false of the channel: the web
  preview accepts a `before` parameter and pages backwards through the full
  history, 321,498 posts at exactly 20 per page as measured on 2026-08-09. The
  belief shaped T19, D-011, the sprint 5 scope decision and the advice to start
  a cron immediately. The probe that should have caught it asked for posts
  before id 1000000 against a channel whose newest was 321498, where a working
  parameter and an ignored one produce identical output.
- `mavo backfill` walks history backwards and writes each page verbatim, named
  by id range so a re-run resumes rather than duplicates. It parses nothing
  beyond post ids: the corpus exists because the pattern table is wrong, and a
  corpus filtered through that table would not be evidence.
- Contiguity is computed from what is on disk and every hole is printed with its
  id range and size, exit code 5. A corpus with holes it does not name is a
  sample that believes it is a census.
- Five stop conditions, each named in the report: page count exhausted,
  `--stop-at-id` reached, a page with no posts, a page that failed to move
  backwards, an unreachable source. A short run is never silently a short
  history.
- F45: the red-verification probe for this sprint passed against a scratch copy
  of 0.4.0.0 and should not have. The editable install resolved `mavo` to the
  working tree, so the scratch imported the new module. Ninety seconds of
  survival, recorded because the mechanism defeats the repository's standing
  regression rule for every sprint that adds a module. CONTRIBUTING.md now says
  to uninstall first.
- D-012: the design/holdout boundary is declared before any message content is
  read. The holdout is the newest 20% of posts by id. A holdout chosen after
  looking is not a holdout.
- T21 added: the 1.0 second delay is a deliberately conservative guess and is
  labelled as one. Measure the tolerated rate before the large run.

New dependency count: zero.

## 0.4.0.0 - 2026-08-09

Sprint 5. The evidence container before the evidence.

The sprint that was scheduled here was the classifier redesign. It was not run,
because the corpus it needs does not exist yet and twenty messages from twenty
minutes of one evening are a probe, not a design basis (F28, D-011). What can be
built without the corpus is the part of the source layer that decides whether
the corpus, once collected, will be trustworthy.

- F26 closed: `AlertState.PARTIAL_CLEAR`. A message announcing an all-clear
  while saying the alert continues had nowhere to go in a three-state model and
  would have resolved to CLEAR. It is deliberately not folded into UNKNOWN:
  UNKNOWN is silence, PARTIAL_CLEAR is contradiction, and a contradiction is
  evidence while silence is not.
- F27 closed: post ids are compared across polls and the skipped count is
  reported. **Unknown is printed as unknown, never as zero.** A first poll has no
  baseline and a page without ids has no observable, and in both cases claiming
  continuity would be the flattering default. MT12 and harness A11 added.
- `classify_state` split out of `classify`. The state layer was the one of three
  that was correct on real content (15 of 20) and could only be exercised through
  an area conjunct that matches nothing, so it was untestable in practice.
- F14 closed after two slips: the harness is mutation-verified. Ten controls
  disabled one at a time in a scratch tree; the guarding attack must go red.
  `tools/harness_mutation.py`, in `make verify`, measured at roughly 7 seconds.
- F38: A4 did not measure the alarm-rate gate. Its contingency table failed on
  association as well, and its assertion looked for the substring "alarm rate",
  which the *passing* reason also contains. Both halves survived the budget being
  disabled. Found by the mutation run on its first execution.
- F39: A9 did not reach the parser it claimed to test. Its six hostile bodies
  used single-quoted class attributes and the page serves double quotes, so the
  message regex matched nothing and every body was absorbed unparsed. The attack
  passed by not arriving. Present since 0.3.0.0, where it was recorded as
  closing MT7 for the Telegram adapter.
- F40: A11, written in this sprint, tested the unknown-versus-zero decision on
  the one path that returns before reaching it. The tool caught a defect in an
  attack written the same afternoon.
- F41: `ci.yml` carried `hygiene`, `docs-audit` and `manual-audit` as separate
  jobs restating steps `verify` already runs, in a repository whose README says
  CI does not restate the gate. Removed. This is the ENGINEERING section 2 drift
  in the repository that quotes it.
- The lint behind the unknown-not-clear claim now enumerates `AlertState` rather
  than naming UNKNOWN, so the fourth state was covered on the day it landed and
  a fifth would be too.

Documentation audited against the tree in the same release, since three of the
last four releases found a document describing an earlier version of it:

- F42: MT8 cited a test that has never existed under that name. The control was
  tested; the row's account of how was false for three releases. `docs_audit`
  now resolves every `file.py::test_name` cited in `docs/`, the README and the
  catalogue, and was verified red against the defect before it was fixed.
- F43: `ARCHITECTURE.md` omitted the Telegram adapter, the transport layer,
  `policy.py` and `evaluate.py`, and labelled two blocks with sprint numbers the
  schedule had moved past. `lint_mermaid` checks that a diagram parses, not that
  it is true.
- MT2 widened to the fourth state. `SECURITY.md` and `CONTRIBUTING.md` now state
  the state guarantee over the enumeration rather than over a list of names.
  `MECHANISMS.md` gained the two mechanisms this sprint shipped. The manual's
  sprint labels, operational limits and troubleshooting table were corrected.

Not done, and not a slip: the pattern table still scores 0 of 20 and its pins
still hold. The gazetteer (T15) needs a reference dataset this repository does
not have, and the means-as-message-class rework (T16) needs the corpus to answer
how a means message joins an alert by area and time window.

## 0.3.2.1 - 2026-08-08

A transfer defect, not a code change. The tree is identical to 0.3.2.0 except
for the two files 0.3.2.0 was supposed to contain.

- F37: the archive unpacked onto the workstation was the build before last. It
  lacked `data/aggregates/.gitkeep` and the CHANGELOG paragraph recording that
  releases 0.1.0 to 0.3.1.0 carry no tags. The initial commit's message then
  asserted that paragraph was in CHANGELOG.md, which it was not: a commit
  message claiming a document the tree does not contain, which is the same
  class as a changelog entry claiming a protection the code does not implement.
  Survived because the manifest check passed: an archive is internally
  consistent with its own manifest whichever build it came from, so
  `shasum -c` proves completeness and says nothing about currency.
- The manifest is regenerated here. Class fix deferred to 0.4.0.0 as a decision:
  either the manifest carries the version it was built from, or the archive
  filename is not the only place the build is identified.

## 0.3.2.0 - 2026-08-08

Consistency audit. The documentation had drifted from the tree in six places,
each found by re-running the gate and re-reading every claim against it.

- F31: `STATUS.json` pinned coverage at 98.59 while the gate measured 95.33; the
  block's test count had been updated twice while coverage rode along from
  sprint 2, under a note claiming the whole block comes from `make verify`. A
  partially updated measurement block is worse than an unmeasured one.
- F32: the README described the release before last: sprints "0 to 3", "no live
  feed", 89 tests, 8 attacks, MT1 to MT10, a twice-stale harness owner, and a
  layout missing three modules. Every stale sentence sat outside the five claims
  `lint_limitations` registers, which is the gap, not the excuse.
- F33: MT9 cited `docs/DECISIONS.md` D-010, which had never been written.
  D-010 now records the correlated Ukrainian dependency and its revocability,
  with reopen conditions; T13 closes with it. The upstream *direction* (channel
  feeds APIs, or siblings of one chain) is downgraded to a labelled inference in
  METHODOLOGY: correlation is load-bearing and holds either way, relative
  latency does not and gets measured in sprint 5.
- F34: `docs/MVP.md` gated latency measurement on the API token three sections
  above a schedule saying sprint 4 ships ingestion without waiting on anyone.
  Amended and recorded as a scope change.
- F35: F29 claimed the real-content measurement was pinned as assertions; two of
  three layers were, the means layer (4 of 20) stayed prose. Pinned.
- F36: `transport.py` hardcoded `mavo/0.3.0.0` in the User-Agent at 0.3.1.0. The
  constant now derives from `__version__`.
- `mavo collect --save-raw DIR` writes the fetched page verbatim before parsing,
  with its own failure exit code (4). Added now rather than in sprint 5 because
  the corpus (T19) can only be collected forward in time: the page is a
  twenty-message window, and content not saved this week does not exist next
  week. New dependency count: zero.
- T19 (corpus, with a window) and T20 (OpenSky, recategorised to self-service)
  added; T4 narrowed to future adapters after sprint 4 delivered its Telegram
  half.

## 0.3.1.0 - 2026-08-08

The pattern table measured against real channel content. It scored zero.

- F23: the area table matched 0 of 20 real messages. The channel names raions and
  hromadas, never oblasts, and the table was keyed on oblast stems, so it could
  not match by construction. The state layer matched 15 of 20 and was correct;
  the means layer matched 4 of 20.
- F24: a message names an area and nothing else, so mapping raions to oblasts
  needs a gazetteer this repository does not have. The border-oblast rules the
  whole thesis rests on currently have no input.
- F25: means of attack is a separate message class with its own lifetime, not an
  attribute of an alert. `ThreatEvent` models it wrongly.
- F26: a fourth state exists. A yellow all-clear that says the alert continues
  must not resolve to CLEAR.
- F27: the page is a window of roughly twenty messages, so a poll interval that
  is comfortable at rest can skip messages during a mass alert, leaving no trace.
- The measurement is pinned as assertions rather than described in prose. Three
  tests assert the zero hit rate, so F23 cannot be closed quietly: fixing it
  requires flipping a pin.
- Real message content saved verbatim as `tests/fixtures/real_messages.py`.

Nothing was tuned in response. The classifier still scores zero; the redesign is
sprint 5, and shipping a table hastily patched against twenty messages would
repeat the mistake at a smaller scale.

## 0.3.0.0 - 2026-08-08

Sprint 4. Live ingestion, with the access blocker off the critical path.

- `mavo/transport.py` is the only file in the package that reaches the network.
  A test asserts nothing else imports `urllib`, so "what can this thing talk to"
  has one answer in one file.
- `TelegramChannelSource` reads the public channel that is the shared upstream of
  both Ukrainian APIs. It buys no independence, and MT9 says so: a wrong or
  silent upstream is wrong or silent here too. What it buys is data today
  instead of data when someone answers an email.
- F17: a parser that raises converts a hostile string into an outage during the
  only window that matters. Content failures are absorbed and reported;
  `SourceUnavailable` is raised for reachability alone.
- F18: a stale pattern table would make a live channel look quiet. Unmatched
  messages are counted and printed, never dropped, so drift between the table
  and the channel appears in the output rather than as an absence of events.
- MT11 added: an unreachable source is not a quiet one, and `mavo collect` exits
  3 rather than 0 so a wrapper cannot confuse them.
- Harness gains A9 and A10. MT7 is no longer fixture-only.
- Stated limit, not implied away: parsing is tested against an injected
  transport. That a live channel emits the shapes the pattern table expects is
  not tested and cannot be from a test suite.

## 0.2.1.0 - 2026-08-06

Documentation, banner, and alignment with the portfolio standard set by `pirx`.

- Versioning moves to four segments, matching `pirx`. The bump is its own commit.
  Earlier entries keep their three-segment tags; renaming a shipped tag would
  break the only thing a tag is for.
- `docs/MANUAL.md`: operator's manual, written from the first sprint rather than
  at the end. Every section declares BUILT, PARTIAL, NOT BUILT or NARRATIVE, and
  `tools/manual_audit.py` fails the gate when a CLI subcommand has no section.
- `STATUS.json` pins the version and the shipped-sprint set; `tools/docs_audit.py`
  fails when a document's declared version drifts past it.
- Refusals are a type. `mavo/errors.py` carries the taxonomy and there is no
  warning type in this codebase: a condition either refuses or it does not exist.
- `tests/harness/`: scripted attacks, one per threat-model row, asserting the
  correct typed refusal rather than merely an exception.
- Animated banner in `docs/assets/`.

## 0.2.0.0 - 2026-08-06

Sprint 3. Regime split and the shared attention budget.

- F6: a recall figure averaged a rule that was perfect at one job with the same
  rule being blind to another. Sprint 2 reported 0.47 for the missile conjunction
  and called it mediocre; scored per regime it is 7 of 7 on missile nights and 0
  of 8 on drone nights. Present since the rule was written. Found by a probe that
  broke the figure down by scenario before any code was changed.
- F7: two rules each cleared at the full alarm budget produce twice the budget.
  The budget belongs to the recipient, not to the rule, so `gate` now takes an
  allocated share and `DecisionPolicy` refuses to allocate more than it holds.
- F8: an unserved crossing kind excluded from the recall denominator without
  being reported makes a partial policy read as complete. Same defect class as
  unknown resolving to clear, in a different place. `PolicyRun` now counts and
  prints the coverage gap, and a test asserts it appears in the summary.
- F5: the per-regime output printed the rule's own verdict, computed against the
  default budget, beside the regime verdict computed against its allocated share.
  Two contradictory verdicts on one rule. Split into `metrics_line` and
  `summary`.
- Allocation by measured demand refuses rather than trimming. Silently shrinking
  a share to make the sum fit produces a policy that passes its own gate while
  overrunning the recipient, which is worse than refusing to build it.
- Finding, recorded rather than tuned away: the two-regime policy recovers recall
  1.00 but consumes 1.96 of a 2.00 weekly budget. At a 25% headroom requirement
  it needs 2.46 and does not fit. The missile-only policy is comfortable and
  leaves 8 drone crossings served by no regime.
- Not fixed in this sprint: R2 remains inert. The missile conjunction's numbers
  are still indistinguishable from R3's, so the westward-escalation conjunct
  still carries no information. T3 stays open.

## 0.1.0 - 2026-08-05

Sprints 0, 1 and 2. First tag.

### Sprint 0, repository and gate

- `make verify` is the only gate and CI calls it rather than restating its steps.
  A workflow that lists checks individually drifts the moment a check is added to
  the Makefile.
- An empty test suite fails the gate rather than passing it. pytest treats
  "nothing collected" as success and an unset coverage floor as satisfied, so a
  fresh repository goes green with no tests. Same failure class as
  unknown-resolves-safe: absence read as success.
- Data tiers and `.gitignore` written in the first commit, because retrofitting
  them means rewriting history.

### Sprint 1, adapter boundary and store

- `AlertState` is a tri-state and `UNKNOWN` never resolves to `CLEAR`. Written as
  `is_clear()` rather than `state != ACTIVE` at each call site, because the
  negation is the defect: a feed that goes silent has not reported an all-clear.
- Store writes are idempotent by content hash, which excludes `ts_ingest`.
  Without it, re-polling an unchanged transition every 30 seconds multiplies rows
  until the replay no longer reconstructs the past.
- `Provenance.weakest([])` returns SPECULATION, not MEASURED. An empty input
  resolving to the strongest label is the flattering-default failure.

### Sprint 2, base-rate gate

- `baserate.py` is a top-level module rather than a helper inside the decision
  layer, and `tests/lint_domain.py` fails if it moves.
- F1: the synthetic history classified campaign nights as drone-only, so the
  missile rule scored precision 1.000 by construction. Hardened so campaign
  nights carry missile classification a third of the time; measured precision
  moved to 0.054, a twenty-fold overstatement. Present since the generator was
  written, found by running the gate rather than reading the code.
- F2: `tests/lint_limitations.py` failed on its first run against `baserate.py`,
  whose docstring named the excluded variable while explaining the exclusion. The
  term now lives only in `docs/DECISIONS.md` (D-002), which is its single home.
- F3: a regression test written from the defect description rather than the
  mechanism passed against the reverted generator, because two other scenarios
  already satisfied it. A regression test that is not verified red documents
  nothing and implies coverage that does not exist. Rescoped and re-probed.
- F4: the hygiene guard fired on `ENGINEERING.md`, which quotes the developer-path
  pattern in the course of forbidding it. Third use-versus-mention collision in
  one sprint, so the exemption is a named `PATTERN_DEFINING_DOCS` constant rather
  than a second ad-hoc skip.
- Coverage floor set at 95, three points below the measured 98.3. A floor, not a
  target: a target invites tests written for the number.
- Finding, recorded rather than tuned away: all four candidate rules fail the
  gate on the adversarial history. R1 and R2 fail on alarm rate, R3 and the
  conjunction fail on recall. A single rule cannot serve both the missile and the
  drone regime, so the regime split is a requirement rather than a refinement.

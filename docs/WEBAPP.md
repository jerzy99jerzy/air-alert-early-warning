# The web tier: a page fed by MAVO

Version: 3.22 / 2026-11-22
Status: **built, deployed, and publicly reachable** at `https://mavo.org.pl/`.
The consumer carries its own version, its own gate (coverage floor, jsdom
browser harness, mutation register), its own defect log and its own audit;
**this document no longer states which version is current**, because that
number lives in the consumer's tree and its deployment table, and a copy of it
here has no gate on this side to keep it true. Any consumer version named
below is a dated measurement, not a claim about today.

**The document has been behind the consumer four times**, at 2.5, at 3.0 -
whose header claimed 4.12.0.0 while 4.41.0.0 was live - and before that here: it
said 4.1.0.0 while the site had shipped through 4.12.0.0, including the release
that made the map the page and the one that made a switched-off layer stay off.
The fourth is revision 3.2 itself: its header read 4.41.0.0 from a dated,
honest measurement, and that measurement aged within hours - the consumer
shipped five releases and reached the host the same evening. An honest read of
a moving number is still a number that goes stale; only a header with no
current number in it cannot. That is the repair 3.3 makes, and it retires the
gate check this paragraph used to promise: a check cannot exist on this side
of two repositories, so the claim it would have guarded is gone instead.
Recorded rather than quietly corrected, because a document that keeps reading
plausibly while the thing it describes moves is the failure class this file has
now demonstrated repeatedly.

**This document was four releases behind the consumer until 2.5.** The version
recorded here said 1.2.0.0 while the site had reached 4.1.0.0, which is the
class F72 covers: a document that keeps reading plausibly while the thing it
describes moves. It is recorded rather than quietly corrected, and the reason
it went stale is worth naming - the consumer lives in another repository, so
nothing in this repository's gate can notice when it moves.

**What the consumer does with v3, in one paragraph.** It refuses any version it
does not recognise, including v2, because a page rendering an unfamiliar
payload with familiar assumptions is worse than one saying it cannot read the
file. It renders the twenty-minute window as a transitions panel between the
distance list and the map, with both roles and all of Ukraine, and an empty
window as a sentence rather than a blank list. It compares `window_start`
against its own last successful render and states a gap rather than presenting
a continuous-looking list. It fetches `feed.json` when the reader opens the
history, not on every cycle.

**The consequence for deployment, and it is measured rather than assumed:**
because the consumer refuses v2, producer 0.25.0.0 and site 4.0.0.0 must be
deployed in one window. Shipping the producer alone turns the public page
blind, correctly and uselessly. **This was carried out on 2026-08-12** and
took five steps that no gate on either side can check: the package, the
`--feed` flag in the report unit, the push unit carrying two files, the forced
command on the site host replaced with the version-controlled one, and the
site package. Each is recorded in `docs/DEPLOYMENT.md`.

## What the consumer taught the contract

Three requirements that were not obvious until something read this feed in
production. They are in `docs/FEED-SPEC.md` section 4a as properties six to
eight, argued for a feed this project does not control; here they are stated
as obligations this producer has to its own consumer.

**A cap needs a flag, and the consumer needs its own cap.** The window is
capped at 5,000 with `truncated` published beside it. That is necessary and
not sufficient: the site delegated the bound to this side and rendered
whatever it was given, which measured 5.6 MiB from 20,000 events. The site now
caps independently at 200 rows. A bound that lives only on the publishing side
holds until the day the two versions differ, and they are deployed separately
by hand.

**`window_start` is published because the consumer cannot derive it.** A
device asleep for longer than the window cannot tell a gap from a quiet
stretch, and deriving the edge from `generated_at` works only while two clocks
agree. One field on this side; on the other side it is the difference between
"nothing happened" and "you did not see what happened".

**The version policy is the unfinished half.** v3 is a strict superset of v2
and the consumer still refused it, correctly. With one consumer under the same
authorship that costs a deployment window. A public contract does not have
that luxury, which is why the deprecation policy is named in T50 as missing
rather than treated as done.

Companion documents: [`MOBILE.md`](MOBILE.md) is the same kind of document for
the notification channel, [`FEED-SPEC.md`](FEED-SPEC.md) is the specification
this tier has to satisfy against itself, and D-020 in
[`DECISIONS.md`](DECISIONS.md) is why the contract file is written here rather
than assembled there.

## Contents

- [Framing: a surface, not the product](#framing-a-surface-not-the-product)
- [The contract, and who owns it](#the-contract-and-who-owns-it)
- [Three states, three different sentences](#three-states-three-different-sentences)
- [What the page looks like](#what-the-page-looks-like)
- [The map](#the-map)
  - [The geometry is real, and this is checkable](#the-geometry-is-real-and-this-is-checkable)
  - [The control panel](#the-control-panel)
  - [What a marker means](#what-a-marker-means)
- [What the map refuses to draw](#what-the-map-refuses-to-draw)
- [The palette, and the failure that produced it](#the-palette-and-the-failure-that-produced-it)
- [Freshness is the browser's job](#freshness-is-the-browsers-job)
- [What the page must never say](#what-the-page-must-never-say)
- [Deployment shape](#deployment-shape)
- [What gated publication, and what actually happened](#what-gated-publication-and-what-actually-happened)
- [Open questions](#open-questions)

## Framing: a surface, not the product

MAVO composes a picture. The web tier renders it for a person who has thirty
seconds and no context. It adds no analysis, no scoring, no interpretation, and
it must not be able to: everything it displays comes from one file, and the
file is produced by a gate this repository runs.

This is the same relationship `MOBILE.md` describes for notifications, with one
difference worth stating. A notification arrives at a person who did not ask
for it at that moment; a page is opened by a person who came looking. The page
therefore carries more context and less urgency, and it is the surface where a
reader can be told what the tool does *not* do, which is why the non-claim
lives above the fold rather than in a footer.

## The contract, and who owns it

Two files, `state.json` and `feed.json`, schema v3, and from 0.52.1.0 a
third, `history.json`, that the site does not yet read (D-048). From 0.58.0.0
a fourth, `timeline.json`, the past week as intervals, which the site's
seven-day slider reads from its 4.88.0.0 and the report unit writes on every
tenth cycle from 2026-09-28 (D-058). From 0.61.0.0 a fifth, `analysis.json`,
thirteen weeks set against each other for the site's analysis page from its
4.92.0.0, written once an hour by its own unit (D-064). MAVO writes
them (`mavo report --json ... --feed ... --history ... --timeline ...`, and
`--watch` for the loop; `mavo analysis --out ...` for the fifth, on its own
timer); the site reads them and imports nothing from this
package.

**Two files rather than one, and the reason is cost rather than tidiness.**
`state.json` is re-read on every cycle, so whatever it carries is a recurring
charge on a phone that may be on one bar at four in the morning; it therefore
carries the current picture and a twenty-minute window of transitions, about
eleven events. `feed.json` carries the last twenty-four hours, roughly 800
events on a typical day and about 18 KiB gzipped, and a consumer fetches it
when a reader opens the history rather than on every cycle. D-024 records the
decision and the measurements behind it. D-020 records why: the site previously reached into the event store
through an adapter labelled `[inference]`, which put the schema in the hands of
the party that could not check it.

```
mavo report --store /var/lib/mavo/events --json /var/lib/mavo/state.json --feed /var/lib/mavo/feed.json --timeline /var/lib/mavo/timeline.json --timeline-every 10 --watch --interval 30
```

| Field | Meaning | The trap |
| --- | --- | --- |
| `v` | Schema version | A reader that ignores it breaks silently on the next bump |
| `generated_at` | When this picture was composed | Not when the source last spoke |
| `valid_for_s` | How long it may be trusted | Currently 600, an assumption rather than a measurement |
| `state` | `ok`, `degraded` or `blind` | The page's headline follows this, not the length of `areas` |
| `observation_age_s` | Age of the newest **usable** observation, or `null` | `null` is unknown and must never render as fresh or as `0`. **Never negative and never derived from a stamp more than 120 s ahead of us**: the basis is the newest source stamp inside that tolerance, so a row from the future cannot make a dead pipeline look fresh (F120). A store whose every row is past the tolerance has no datable observation and publishes `blind` |
| `areas[]` | One entry per area not affirmatively cleared | An area missing from the list has been cleared; an area present with `alert: unknown` has not |
| `areas[].kinds[].level` | From 0.60.0.0: the level the Ukrainian source lists for this kind's alarm, `{"word", "declared_at"}`, or `null` (D-063) | **`word` is the source's own, verbatim, and the vocabulary is open.** `Red` and `Yellow` are the two the API has used; any other word must render as an unrecognised level, never as the nearest colour. **Beside an `active` kind, `null` is "the source lists no level for this alarm"**, never a quiet level; beside any other state a level is not a question and is always `null`. A level stands only while the source still lists it: a new alarm never wears its predecessor's colour, and a level the source stopped listing leaves an alarm that goes on. `declared_at` is the source's stamp and can be years old on a standing alarm; a page that shows a level should be able to show its date |
| `areas[].level` | The area's level: the loudest `word` among its kinds, with the `kind` it came from, or `null` | **Not the headline kind's level.** `kind` names the area by state and stamp, and an artillery alarm raised after a red air alert names the area while carrying no level; fill by this field, not by the headline's. A word outside `Yellow` and `Red` outranks both, so a new word reaches the loudest slot |
| `alert_levels` | From 0.60.0.0, present when the producer read the level stream that cycle: `source` and `recorded_since`, the moment the first read that recorded which levels it listed had its page | **Absent is "not read", and then every `level: null` in the payload means "not read", not "not listed".** Present with `recorded_since: null` is a store with no such read yet, and every `level` in it is unrecorded. A cycle whose read failed publishes the alerts without this key |
| `katottg` | Register code, may be `""` | Empty means the map could not resolve it. Render as unknown, do not drop |
| `oblast` | **ASCII slug** (`lviv`), or `""` | The join field. It carried the register's Cyrillic name until 0.19.0.0, and every area landed in the consumer's `unplaceable` bucket: measured at four of four (F74). **One pair does not join on equality**: this register holds a single `kyiv`, the consumer's geometry splits `kyiv-city` from `kyiv-oblast`, and the consumer resolves `kyiv` onto `kyiv-oblast` in `SLUG_ALIASES`. Named here because the divergence is a property of the contract and not of either implementation; the mapping belongs on the consumer's side, where the distinction is made [measured against `mavo-site` 4.27.1.1, 2026-08-17] |
| `oblast_name` | Register name (`Львівська`) | For display. Never join on it |
| `source_last_message_at` | When the source last spoke, may be `null` | Distinct from `generated_at`. A page showing only the latter tells a reader it is fresh while the feed behind it is hours old |
| `clock_skew_s` | How far ahead of `generated_at` the newest source stamp sits, in seconds, floored at zero and **always present** | 0 on every healthy cycle. It is the only thing that explains a `source_last_message_at` later than `generated_at`, which without this field looks like a producer bug rather than two clocks disagreeing. Past 120 s the stamp stops counting as evidence of freshness and `state` goes `blind`, so a large value beside `blind` is the whole diagnosis in two fields. Until 0.39.1.0 a single future stamp held `state` at `ok` with a negative `observation_age_s`, and a negative age passes every freshness comparison a page can write (F120). Added to schema 3 without a version bump: a consumer that ignores it is unaffected, which is the D-020 test |
| `window_days` | The trailing window behind `recent_7d` | A count without its window is a number the reader has to guess about |
| `nearest_7d` | The nearest **raion** under alert in the trailing window, or `null` | 0.33.0.0. Same granularity and same `border_km.csv` row as `areas[]`, so the weekly sentence and the live sentence are comparable by construction. `null` is unknown and must never render as "nothing near". The full block it reduces is `recent_7d_areas` in `feed.json` |
| `feed.json: recent_7d_areas[]` | The trailing window per raion, nearest first, unknown distance last | Carries `episodes`, **not** `alerts_count`. Summing `episodes` across an oblast's areas does not give that oblast's `alerts_count` and must not be used as though it did: one western episode lights every raion at once, so the sum measures how finely the oblast is subdivided (F76). In `feed.json` rather than `state.json` because it is 10.2 KiB for the west and 35.5 KiB for every area the map knows, against a 13,150-byte `state.json` polled every thirty seconds [measured on `vm-mavo`, 2026-08-19] |
| `recent_7d[]` | Per-**oblast** episodes *and* time under alert over that window | **`alerts_count` counts unbroken stretches, not declarations, and it collapses.** It rises only when the oblast goes from no raion under alert to at least one, so an oblast whose raions overlap never falls wholly quiet and a week of alerts counts as one: measured at forty-to-one, and worst where attack is heaviest (F114). The word *declarations* stood in this row until F115 and was wrong in the direction that flatters the number; the consumer's own caption was copied from it. **Read `alert_seconds` for how bad a week was** and `alerts_count` only for how many separate flare-ups there were. **This block is at a different granularity from `areas[]`, which is per raion.** An oblast is the parent of the areas, not a coarser measurement of the same place, and the two lists share no key space: `areas[].area_id` is a KATOTTG code, `recent_7d[].oblast` is a slug. **It carries no distance, deliberately.** An oblast-level interval takes its lower bound from one raion and its upper from another, so it describes no single place while wearing the field names of the per-area interval that describes exactly one; a page printing both in adjacent sentences would print two quantities under one name. The weekly distance sentence comes from `nearest_7d` instead. Asserted by `tools/contract_check.py`, not left to this row |
| `recent_7d[].alert_seconds` | Union of the seconds any raion of the oblast spent under alert, inside the window | The quantity that does not collapse. Clipped at both edges, so `alert_seconds / (window_days * 86400)` is a share bounded by one and is what a shading scale should read: no bucket edges chosen by eye, and no way to invert. A **union**, not a sum: two raions under alert for the same hour give the oblast one hour, or the figure would measure subdivision again (F76) in a new field. Asserted by `tools/contract_check.py` against its own window |
| `recent_7d[].still_under_alert` | The oblast was still under alert when the picture was composed | `alert_seconds` is then a lower bound that is still growing, and a growing figure rendered as a total is the collapse this pair exists to remove. A consumer must not print it as a finished total |
| `feed.json: recent_7d_areas[].alert_seconds` | The same quantity per raion, with `still_under_alert` beside it | Summing it across an oblast's areas is **not** that oblast's `alert_seconds`, for the same reason the counts do not sum: the oblast figure is a union over simultaneous raions |
| `history.json: windows[]` | The trailing window at 7, 30 and 90 days, each with `oblasts[]` in the `recent_7d` shape and `areas[]` in the `recent_7d_areas` shape (D-048) | One fold at three lengths: the 7-day entry is byte for byte the `recent_7d` block of `state.json` and the `recent_7d_areas` block of `feed.json`, held by `tools/contract_check.py`. A third file on D-024's argument: a reader who opens the quarter pays for the quarter. 19 KiB gzipped on a synthetic 180,000-event log across the packaged table's 126 areas [measured 2026-09-04, this tree]; production resolves more areas and is unmeasured |
| `history.json: windows[].log_reaches_window_start` | Whether the oldest stamp in the store, `log_oldest_at`, lies at or before `window_start` | **`false` means the counts cover the part of the window the store has observed, and a page must say so.** A quarter published over a store three weeks old is not a quiet quarter; rendering it as one is unknown-resolves-to-calm one window out (F85's shape). Always present, always a boolean. What it does not say: a gap inside the window. The collector's attempt record could, and does not travel here yet |
| `timeline.json` | From 0.58.0.0, written by `--timeline`: `v` (its own version, 1), `generated_at`, `window` (`start`, `days`) and four layers, `areas`, `rcb`, `airspace` and `coverage` (D-058) | **Every interval is half-open, `[from, to)`, and `to: null` is open when the file was written, never "ended".** Stamps carry microseconds, because the rules turn a tick after an edge: a communique valid until 23:59:00 is still valid at 23:59:00. A moment outside `window` has no answer in this file, and a page must not draw one as a quiet map. `generated_at` is the moment of the contract written in the same cycle, to the microsecond; a file whose `generated_at` stops moving is a producer that stopped writing it, and the page says how old it is. **A week is about a megabyte**: 1,143,022 B as written and 113,149 B gzipped for the week ending 2026-09-26, nine tenths of it area intervals [measured on a week recorded from `vm-mavo`, 2026-09-27], so a phone should receive it compressed and only after a touch (D-024). From 0.60.0.0 the same week is 1,241,535 B as written and 114,421 B gzipped with no level stream, because every interval and kind carries `"level": null`, and 1,723,564 B and 150,503 B with one declaration per alarm rebuilt from the rows' `api_level` [measured 2026-10-04 in the session, by a script not in the tree]; the host's figure is T93's |
| `timeline.json: areas` | `oldest_observation`, `log_reaches_window_start`, `places` (per `area_id`: `katottg`, `oblast`, `oblast_name`, `border_km_lower`, `border_km_upper`) and `intervals[]` (`area_id`, `alert`, `kind`, `since`, `kinds`, `level`, `from`, `to`); from 0.60.0.0 `levels` (`recorded_since`), present when the week was built over the level stream | **An interval joined to its place is exactly an entry of `areas[]` in `state.json`**, one serialisation, held by `tools/contract_check.py`. The picture of a moment is the entries whose interval holds it, and an area in no interval at that moment was cleared, as in `state.json`. Changes at the source's own stamp, so a row that reached the store after an outage sits where the source put it. A standing older than the window starts at the window's start; when it began is its `since`. **A level change inside one alarm is a new interval** at the declaration's own stamp, and the slider repaints there (D-063). **A moment before `levels.recorded_since` has no recorded level**, whatever its intervals say: a page draws it as not recorded, and absent `levels` is a week built without the stream |
| `timeline.json: rcb` | `recorded_since` and `intervals[]`, each holding `pl_warnings` and `pl_all_clear` exactly as the contract would have published them, `null` where it would have said `null` | **Before `recorded_since` there is no record, and that is not a stretch without communiques.** `null` inside is polled and unreadable, the hour-old ceiling included (D-053). Changes at read time: a list reaches the file up to one poll after the publisher changed it |
| `timeline.json: airspace` | `recorded_since`, `unread[]` (the stretches where the contract would have said `null`), `geometries` (an outline per digest) and `intervals[]` (`designator`, `kind`, `geometry`, `properties`, `from`, `to`), one per zone drawn | `properties` is the feature's own object in `pl_airspace`. The text block's `read_at`, `statuses` and `stale_error` are not carried: they change at every read, and a stretch without reads is `coverage`'s to report |
| `analysis.json` | From 0.61.0.0, written by `mavo analysis --out` once an hour: `v` (its own version, 1), `generated_at`, `zone`, `window` (`start`, `end`, `weeks`, `minutes`), `record`, `definitions`, `band`, `weeks[]`, `days[]`, `blind[]`, `episodes[]`, `waits[]`, `rcb`, `choices`, `groups` and `comparisons[]` (D-064) | **Every figure the analysis page prints, and every choice of weeks it offers, is here**: each pair of one to four recent usable weeks and at least two before them is a `comparisons[]` block naming its two `groups`, so the page selects and computes nothing. A week less than half observed is `usable: false` and its `values` are all `null`, never a rate of zero; a measure a recent week cannot carry is `not_computable`. 422,682 B as written and 46,856 B gzipped for the production export of 2026-10-18 [measured]; on the host the first run wrote 424,540 B, 47,593 B gzipped, over 64,838 events in about ten seconds of replay and build [measured 2026-10-19, the unit's journal] |
| `analysis.json: definitions` | The constants the figures were computed with: the band's 150 km, the 180-minute silence, the usable half week, the hour floor, the rings, the lead window, the fit's reach, the resamples and their seed, the event grid, the merges, the long day, the full day, the read cadences, the wait grid and buckets, the listed gap, the streak | **A page that states a constant in words must refuse a file computed with another**, rather than describe figures in sentences that no longer match them; the consumer pins the ones its sentences state |
| `analysis.json: comparisons[]` | `n`, `m`, `current`, `baseline`, `channel_weeks`, `metrics` (per measure: `verdict`, `median`, `min`, `max`, `weeks`, `current`, `weeks_values`, `above`, `below`, `last_above`, `last_below`, `last_to_max`), `robust`, `streak`, `coverage`, `raions`, `raions_rising`, `speeds_overlap`, `episodes_rcb`, `rcb_since_unchanged`, `hours` | **A verdict is a position against the range of the background weeks, not a test**: `all_above`, `some_above`, `in_range`, `some_below`, `all_below`, and `thin`, `not_computable`, `not_assessed` for a comparison not made. `weeks_values` is `null` for a recent week that cannot carry the measure, the RCB measure included where the list was read for less than half the week, and a page then says the list was not read rather than counting |
| `analysis.json: rcb` | `recorded_since`, `unread[]`, `cadence[]`, `alerts[]`, `seen_after`, `oblasts[]`, `oblast_top`, `hours` and `rules` | **Before `recorded_since` there is no record, and `unread` is a hole in every RCB count, never a stretch without alerts.** `seen_after_min` is `null` for an alert whose message gave no time. A rule's firing is counted only where the list was read for every minute of it, and idle only when no alert of the window fell inside it |
| `timeline.json: coverage` | Per pipe, under the name `feed_attempts` uses: `role`, `silence_is_an_outage_s`, `recorded_since` and `gaps[]` | **A gap is a stretch in which the live `sources` block would not have said `delivering`**, by its own threshold, the edge included. Over a gap the record is incomplete and a page draws that, never a quiet map. `role` says which pipe's gap blinds the Ukrainian picture: the primary's does; the watchman's and the context pipes' do not (D-049) |
| `border_km_lower` / `_upper` | Interval to the border, may be `null` | A single number here would be false with a decimal point on it |
| `kind` | `missile`, `drone`, `glide_bomb`, `artillery`, `unknown` | Five values, and the consumer currently labels three. See below |
| `events` | The twenty-minute window, **always present** | An absent block and an empty one read alike to a careless reader. Empty means nothing happened, and the page must say so in words |
| `events.window_start` | Left edge of the window | Published rather than derived: a consumer compares it against its own last successful read, and a device that slept through part of the window must not render what it got as continuous |
| `events.window_s` | 1200 | Twenty minutes. A dead collector empties the panel three times faster than an hour would |
| `events.truncated` | Whether the cap bound | `false` on any night measured so far. `true` is a finding about intensity, not a daily artefact |
| `events.items[]` | One entry per transition, oldest first | Carries **both roles**. One message can clear an area and list five others as still under alert; keeping only the subject drops the five that are still dangerous |
| `items[].role` | `subject` or `continuation` | See above. This project has already made that loss once |
| `items[].west` | Whether the area is in the eight western oblasts | A flag to colour by, not a filter applied here: the stream carries all of Ukraine |
| `items[].at` | The source's time for the transition | Not ingest time. The difference is the feed latency |
| `counts_24h` | `west`, `rest`, `total` over the day | The context that keeps a twenty-minute window from being a keyhole: a quiet stream while the east is burning is a different fact from a quiet night |
| `sources` | Which pipes are delivering, one row per declared feed, from `feed_attempts` and never from events (D-049), or `null` when the producer did not measure | `primary_delivering` is the reader-facing number; `delivering` and `known` are the operator's and count every pipe. **From 0.55.0.0 `known` is 4 and from 0.56.0.0 it is 5**: `rso` and `pansa` join with role `context`, and `kpszsu` after them with the same role (D-056), which enters neither primary count, because none of the three is a delivery path of the Ukrainian system (D-053). Each reads `unknown` until its timer's first run. The role vocabulary is open |
| `pl_warnings` | From 0.55.0.0, when this producer has polled RSO: one row per voivodeship named by an unexpired, **uncleared** threat about the air, in order of first appearance, each with `communiques[]` carrying `id`, `title`, `valid_from`, `valid_to`, `text` and `air_term` (D-053). From 0.55.1.0 each row also carries `slug`, the publisher's slug (`warminsko-mazurskie`): join and pair on `slug`, show `voivodeship`, the feed's name lowercased (`warmińsko-mazurskie`); and a threat leaves this list the moment a later all-clear names its voivodeship (D-055) | **Four states, told apart by the key, and each is a different claim.** Absent: this producer has never polled the feed, and the consumer's own reading still stands. `null`: polled, and cannot say - including a reading of the map's scope older than an hour, which this payload has no field to show as old. `[]`: read, nothing to show. Rows: something to show. `air_term` names the word that classified the communique, so a false paint names its cause. A stamp inside an hour the clock change doubles or skips arrives as the feed's own text, not as ISO. From 0.55.2.0 a document from the feed that is not its list is a failed read, so the key goes `null` an hour later rather than `[]` (F173) |
| `pl_all_clear` | From 0.55.1.0, published whenever `pl_warnings` is and `null` whenever it is: one row per voivodeship named by an unexpired all-clear, the same row shape with `slug`, each item plus `ended`, the ids of the threats it ended on that voivodeship (D-055) | **The clearance the publisher sent, kept apart from the list a consumer paints.** RCB ends an alert with a second communique and leaves `valid_to` at the end of the day, so a reader of the air terms alone painted the sixteenth until midnight. A row with `ended: []` is a clearance for something this store never held, still shown. `air_term` here is the all-clear term |
| `pl_rcb_recent` | From 0.59.0.0, when this producer has polled RSO: the trailing forty-eight hours of RCB air alerts as `hours`, `start`, `end`, `recorded_since`, `unread[]` (`from`, `to`, `to: null` open at `end`) and `voivodeships[]`, one row per voivodeship with an alert that painted or an all-clear announced in the window, each with `slug`, `voivodeship`, `alerts[]` and `all_clears[]` (D-062) | **What painted is `pl_warnings`'s own walk**, so an alert this key calls painted at a moment is one `pl_warnings` painted then; why it stopped is read off the lists the store recorded. Absent when `pl_warnings` is; `null` only when composing it failed, under its own guard, with the live list left standing. It reads the store apart from `pl_warnings`, so a poll written between the two reads can make them disagree for one cycle. **`unread` bounds what a page may say about the voivodeships not listed, and even empty it speaks of the reads, not of RCB.** It joins the stretches between two reads of the list further apart than the RSO pipe's outage threshold, 1,800 s, each from the last read before it to the next and clipped to the window; the stretches in which `pl_warnings` was `null`; and, when the record starts inside the window, the stretch before it. Empty: the reads found no alert elsewhere, and an alert raised and taken off the list between two reads could still have gone unseen. Not empty: a page names the gaps. Painting starts at the later of `start` and `recorded_since`. Order: the voivodeship with the latest moment of anything first (an alert's last `to`, the window's end while it paints, an all-clear's `announced` or else `appeared`), then `slug`. No text and no count: the live key carries the text for what stands, and the lists are the counts |
| `pl_rcb_recent.voivodeships[].alerts[]` | `id`, `title`, `valid_from`, `air_term`, `painted[]` (`from`, `to`, `to: null` still painting at `end`) and `ended`, `null` while it paints, else `reason`, `at`, `clock` and `by` | **`reason` is one of five, and `clock` says whose clock `at` is on**: `rcb`, a stamp RCB wrote, or `read`, a read of this pipe, which only bounds the change: for `rewritten` and `withdrawn` it happened by that read and after the one before it, and for `unread` the alert still stood at that read and what followed is not known. `rewritten` (the same id listed as an all-clear, `by` the alert's own id) carries that version's `updated_at` on `rcb`, or the read on `read` where the stamp does not convert. `all_clear` (an all-clear naming the voivodeship, issued after the alert, in the list at the read where it stops painting: D-055's pairing and RCB's swap alike) carries that all-clear's `announced`, on `rcb`, or the read, on `read`, where it is `null`, and its id in `by`; never its `valid_from`, which an all-clear rewritten from an alert keeps from the alert's raise. `expired` carries the `valid_to` of the version last listed, on `rcb`. `withdrawn` (off the list, or no longer naming the voivodeship or the air, with none of those, including one gone at the very instant of its `valid_to`) carries the read, on `read`. `unread` (the communique block went `null`) carries the last read before that, on `read`, or `at: null` where there was none. `valid_from` is RCB's, as in `pl_warnings`, and may precede `start`. Only alerts that painted are here: one paired with its all-clear from its first read appears only in that all-clear's `ended`, and one raised and rewritten between two reads only as that all-clear |
| `pl_rcb_recent.voivodeships[].all_clears[]` | `id`, `title`, `valid_from`, `air_term` (the all-clear term), `announced`, `appeared` and `ended`, the alerts D-055 paired it with in any list of the window | **`announced` is the all-clear's moment**: RCB's `updated_at` of the first version that is an all-clear, `null` where it does not convert. For a rewrite it is the rewrite, while `valid_from` stays the alert's. `appeared` is the first list the window holds that names it as an all-clear: the read that recorded that list, except for one already listed when the window opened, where it is the list current then and precedes `start`. An all-clear is here when `announced`, or `appeared` where `announced` is `null`, falls inside the window. An alert's `ended.by` may name one of these, the alert's own id for a rewrite, and a page that prints both says the same communique twice |
| `pl_airspace` | From 0.55.0.0, when this producer has polled the plan: `read_at`, `switched_on[]`, `not_drawn`, `unreadable`, `statuses`, `stale_error` and `features[]` (D-053) | The same four states as `pl_warnings`, except that an old reading stays published with its `read_at`, which from 0.55.2.0 is the read that wrote it (F176), and `stale_error` carrying the newest refusal when the last attempt failed. **`not_drawn` counts zones and its reasons partition the remainder**: `switched_on` equals `drawn` plus the three reasons. A structure switched on is not a threat and not a statement about who is flying |
| `pl_airspace.features[]` | GeoJSON features for exactly the structures in `switched_on[]`, same order, same properties | The outlines ride in the same object as the text so the two cannot describe two different readings. A consumer serving outlines from its own read of the plan beside this text is serving two skies, and that is the deployed state: since 0.55.2.0 `mavo-site` has still served `/airspace.json` from its own reading on its own phase `[reported, 2026-09-19]`, so the fix is owed on that side |
| `strike_tally` | From 0.56.0.0, when this producer has polled `@kpszsu`: the latest night the Ukrainian Air Force summarised, as `night`, `as_of`, `posted_at`, `shape`, `check`, `downed_total`, `downed[]`, `launched_total`, `launched[]`, `launched_sum`, `source_url`, `read_at` and `stale_error` (D-056) | Absent before the channel was ever polled; `null` when polled and no readable night is stored, or when composing it failed; otherwise an object. **Never an empty object**, which would render as a night on which nothing was launched. `check` is `ok` or `flagged`; on `flagged` only `downed_total` carries a figure and `downed`, `launched`, `launched_total` and `launched_sum` are `null`, because their headline is theirs and our reading of a night that did not add up is not. No age ceiling, as for `pl_airspace`: `night` beside `read_at` is what says whether this is the latest |
| `strike_history` | From 0.57.0.0, published whenever `strike_tally` is: `read_at`, `as_of_date`, `latest_night`, `windows[]` and `nights[]`, one point per night, oldest first (D-057). From 0.63.2.0 the windows are 7, 30, 90 and 180 days and then the whole record, `record_start` names the first night held, and `nights[]` runs from it, so the series is as long as the record (D-070) | The same four states as `strike_tally`, decided on the same two reads, and composed under its own guard: a fold over ninety nights that fails sends this key `null` and leaves the night standing. Each point is `night`, `read`, `downed`, `launched` and `check`, and **the series is dense**: one entry per calendar night of the longest window, whether or not a summary was read for it, because a series listing only the nights it has would draw four columns across seven days and look complete. `read` false is a night nobody read; `read` true with `downed` null is a night read that gave no figure, and the two are different claims about us. **Either way the column is blank and never a zero.** `launched` is their own inventory where they gave one and the guarded sum otherwise, and is `null` on a flagged night for the reason the night's own block withholds it |
| `strike_history.windows[]` | `days`, `start`, `end`, `nights_read`, and `downed` and `launched` each as `sum`, `nights`, `complete`, `max`, `max_night`; from 0.63.2.0 also `since_start` (true on the last window only, the one from `record_start`) and `in_record`, the window's nights on or after `record_start` | **`sum` is an addition across nights and `nights` is what makes it readable**: the count of nights that went into it, against `days` of calendar. `complete` false is the consumer's instruction to write `at least`. An empty window carries `sum: null` and never 0, which would say the Air Force reported nothing shot down. The window ends on today's Kyiv date when a reading for it is held and on yesterday's when it is not, so the night in progress is not counted as a night that went missing |
| `strike_tally.downed[]`, `.launched[]` | One object per weapon class as the summary names it: `class` (an open vocabulary: `drone`, `banderol`, `ballistic`, `anti_ship`, `anti_radar`, `cruise`, `sam`, `air_launched`, `kab`, `other`), `type_text` as `text`, `count`, `approx`, `derived` | **`count` null is a count they did not publish, and renders as not given, never as 0.** `derived` true marks the one piece of arithmetic allowed: a single unnumbered downed item closed by their own total. `launched_sum` is computed by the producer and is `null` unless the list is non-empty and every count is known, so a consumer never adds up a list to reach a total they did not state |
| `strike_day_tally` | From 0.63.2.0, when this producer has polled `@kpszsu`: the latest day the Air Force summarised, as `day`, `period` (`from`, `to`, Kyiv `HH:MM` as their sentence states them, or `null`), `as_of`, `posted_at`, `shape`, `check`, `downed_total`, `downed[]`, `launched_total`, `launched[]`, `launched_sum`, `source_url`, `read_at`, `stale_error` (D-070) | `strike_tally`'s four states and rules, with two differences. A day summary has no headline, so `downed_total` is their downed items added up and is `null` unless every one carries a count; and **a flagged day carries no figure at all**, because every figure on a day is our reading. A day covers hours a night also covers (`period` says which), so the two keys are never added |
| `strike_day_history` | From 0.63.2.0, published whenever `strike_day_tally` is: `read_at`, `as_of_date`, `latest_day`, `record_start`, `windows[]` and `days[]` (D-070) | `strike_history` for the days, with `day` for `night`, `days_read` for `nights_read`, `days` and `max_day` inside `downed` and `launched`. The Air Force publishes a day summary on some days only, so `read: false` is the ordinary day: it says no summary for that day is held, never that the day was quiet |

**Where the table and the gate stop agreeing, stated rather than left to be
found.** `tools/contract_check.py` says its assertions are each traceable to a
line here, and five rows have none there: `sources`, `pl_warnings`,
`pl_all_clear` and `pl_airspace` appear nowhere in that module [measured
2026-09-20, this tree], and neither does `strike_history` [measured 2026-09-28].
They are asserted in `tests/test_poland.py` and `tests/test_strike.py`, so the
gate does see them; what has no reader is the tie between those rows and a
check. `strike_tally`, `pl_rcb_recent` and `timeline.json` each have a check of
their own in that module [measured 2026-09-28], and from 0.61.0.0 so does
`analysis.json`, `check_analysis`. The first four rows were the
longest in this table when this paragraph was written, which is the usual
shape: the more a document argues for a field, the later anything checks it. No
check is proposed here, because the one that would close it duplicates
`tests/test_poland.py` and buys a link rather than a behaviour.

## Three states, three different sentences

The single most important behaviour of this tier, and the one a redesign is
most likely to smooth away. **A quiet feed and a dead feed must not produce the
same page.**

| Feed state | What the page says | What it must not say |
| --- | --- | --- |
| `ok`, areas present | Alert in N raions, nearest interval, time of the picture | Anything about what will cross |
| `ok`, no areas | No western raion is reporting an alert | "All clear", "safe", or a green anything |
| `degraded` | The picture is older than its validity window, with the age | The area list as though current |
| `blind` | Collection is not working; the page does not know what is happening now | An empty list, which reads as calm |

The site already holds this apart in its tests (`test_quiet_and_blind_are_different_words`) [BUILT], and it is the invariant to check first after any visual change.

## What the page looks like

Three mockups, one per state. **These are mockups rather than screenshots:
deterministic SVG generated from sample data, versioned in the tree so a change
to the design is a diff rather than a memory.** No number in them is a
measurement.

Feed healthy, three raions under alert:

![Web tier, feed ok](assets/webapp-state-ok.svg)

Feed healthy, nothing reported. Note that the sentence changes and the colour
leaves, but nothing turns green and no word promises safety:

![Web tier, quiet](assets/webapp-state-quiet.svg)

Collection not working. The alert layer is extinguished rather than empty, and
the headline says the page does not know:

![Web tier, blind](assets/webapp-state-blind.svg)

Layout, described so it survives a rewrite: a header carrying the non-claim, a
status bar whose colour and sentence follow `state`, a distance list ordered by
the nearest edge of each area, and below it the map.

**The distance list renders server-side and works without JavaScript. The map
does not, and says so** rather than leaving an empty rectangle that reads as a
quiet sky.

## The map

**The map is a requirement, not a feature, and since 4.20.0.0 it is two maps.**
A page for a reader in Hrubieszow at half past three that answers "which raion"
with a name and a number, and nothing else, is asking that reader to hold
Ukrainian administrative geography in their head. Almost nobody can. The
distance interval says how far; only the map says *where*, and where is half the
question. What the reader gets by default is a tiled basemap; the drawing
described in the next section is what it falls back to. **Anything in this file
that validates the drawing is evidence about the fallback, not about what the
reader sees**, and a check that reads it as evidence about the reader's map is
wrong.

That is also why the distance list, and not the map, is the part that works
without JavaScript: the map is necessary, and it is not sufficient on its own,
so the text version is the floor and the map is what makes the floor legible.

### The geometry is real, and this is checkable

The outlines are Natural Earth 10m admin-1 and admin-0, public domain,
simplified offline by the site's `tools/build_geometry.py` and committed as a
versioned asset. Nothing about them is drawn by hand or approximated for effect.
**They are the fallback's geometry.** The default map is tiled and its shapes
are Google's, so everything verified below is a property of the drawing the
reader gets when the tiles do not answer.

The asset is verified rather than trusted [measured, in the site's own gate]:
22 checks against values that did not come from the file, including published
oblast areas, published administrative-centre positions, the extent of Poland,
and a direct measurement of the shared Polish border at 24 parallels, worst
offset 3.9 km. Every marker anchor is confirmed to lie inside its own polygon
by point-in-polygon, at build time and again in the test suite. Both sources
must be at the same Natural Earth scale: mixing 10m admin-1 with 50m admin-0
once put the two sides of the border up to 59 km apart, which is the kind of
error that looks like nothing on screen and is fatal to the one number this
project exists to publish.

**The mockup below is drawn from that same asset through that same
projection**, so the shapes in this document are the shapes on the page. The
alert states in it are sample data; the coastline, the oblast boundaries and
the border are not.

![Web tier, map view](assets/webapp-map.svg)

### The control panel

Four controls **[measured on the served page 2026-09-20: "Przy granicy", "Cała
Ukraina", "Pełny ekran", "Warstwy"; the two zoom controls named here belong to
the drawing, not to the tiled map]**. The two presets exist because the map has
two jobs that pull in opposite directions. "Przy granicy" is the working view:
the western belt and the Polish border, which is where a Polish reader's
question lives. "Cała Ukraina" is the context view, and it is the reason the map
carries all 25 oblasts rather than the six that matter to the distance list.

Also wired [BUILT]: drag, wheel, pinch, arrow keys, `+` and `-`, and `Home`.
Markers counter-scale, so an icon stays an icon at every zoom instead of
collapsing into a blob, while the uncertainty field does **not** counter-scale,
because it is a geographic extent and shrinking it on zoom-out would understate
it.

### What a marker means

The load-bearing sentence on the whole page. The feed sees declared alert
states for administrative units. It does not see objects. A marker therefore
stands for *an area that has declared an alert of that type*, drawn at the
centre of that area, and two mechanisms make the difference between an area and
a point impossible to miss:

- **The uncertainty field.** A marker anchored to a raion, where a centroid is
  supplied, gets a small field. A marker anchored to a whole oblast gets an
  ellipse the size of that oblast's bounding box. MAVO supplies no raion
  centroids today (T43), so **every marker on the map right now is
  oblast-anchored**, and the ellipse is correspondingly large. That is the
  honest rendering of what the feed knows.
- **No pin, no crosshair, no dot with a tail.** All three are the visual
  vocabulary of a fix, and there is no fix here.

**Five kinds, and the consumer named three when this was last read.**
Measured 2026-08-10 over the corpus: `drone` 2,756 declarations,
`glide_bomb` 2,104, `artillery` 934, `missile` 242. The site knows `missile`,
`drone` and `unknown`, so more than three thousand declarations arrive named and
render as *typ nieznany*. That collapses two different facts, "the source said
nothing" and "the source said something this page has no word for", which is
`AlertState.UNKNOWN` against `PARTIAL_CLEAR` one layer out. T47 carries the fix,
and from 0.54.0.0 it is the **consumer's** entry rather than the producer's: the
producer's two items shipped and are held by the gate, which fails when a
`ThreatKind` member is not named in this document, and what is outstanding is a
label and a glyph on a page this repository does not own.

Glide bombs are worth a category of their own even though they do not reach
Poland: they are the largest class in the corpus and they say which oblast is
being worked over right now. Artillery likewise. Neither can reach an alarm
rule, by construction rather than by policy, because `Regime` names missile
and drone explicitly and the rules compare with `is`.

**Icons carry only what the source named** [BUILT]. Missile and drone glyphs
appear for a declared kind. An active alert whose kind was not parsed gets a
filled disc with a pulse and **no icon**; an unknown state gets a dashed ring
and no icon either. An icon names a thing, and the source did not name it.
Since the kind tables cover roughly one alert in ten (F71), the iconless marker
is the common case, which is why the legend says *alarm, typ nieznany* rather
than leaving a reader to infer that a bare disc is something milder.

**Shading is the trailing window, and at the last reading it read the wrong
field** `[measured 2026-08, and not re-read since]`. Fill saturation is
`alerts_count` over the last seven days in five buckets, from `recent_7d` and
`window_days`. **That inverts** (F114): an oblast under continuous attack
reports one stretch and renders paler than an oblast with six discrete, fully
cleared episodes - measured, bucket 1 against bucket 2. It is F76's failure in a
new direction, the shading now measuring how often an oblast fell completely
silent. The bucket edges (1, 3, 8, 20) are a display choice made by eye and were
chosen against a distribution this defect deflates. **The consumer should shade
by `alert_seconds / (window_days * 86400)`**, which is bounded by one and needs
no edges. An ongoing alert always beats the trailing layer: one oblast never
carries two markers.

**Animation carries liveness, never motion.** Ripples run on a five-second
radar cadence, the marker breathes, rotor blades spin in place. **Nothing
translates across the map**, because a moving icon is a claim about a track and
there is no track in this feed. Under `prefers-reduced-motion` nothing animates
and every distinction survives in the static forms.

**Where the decisions live** [BUILT]: `map.py::build_overlay` decides which
area gets which marker, which icon, which anchor and how the oblast is shaded,
and it is tested in Python. JavaScript draws and handles pan and zoom, and
decides nothing. Anything the map could lie about is therefore in a language
with a gate around it.

## What the map refuses to draw

- **A tile server, refused and then adopted, and this document carried only the
  refusal.** The refusal was real and its reasoning still holds for the drawing
  below: geometry is Natural Earth, public domain, built offline and served
  once, so a pan costs nothing and is seen by nobody. The price was no cities,
  roads or rivers as landmarks; readers near the border asked for exactly those
  `[reported, the consumer's privacy page]`, and the tiled map shipped and
  became the default. **The reader's   browser therefore talks to Google, and
  this file said otherwise long after   the consumer's own privacy page had
  corrected the same claim.** Measured on   the served page 2026-09-20: the
  document carries one third-party address,   `maps.googleapis.com/maps/api/js`,
  and the Maps script fetches the other two   itself, a stylesheet from
  `fonts.googleapis.com` and the font files from   `fonts.gstatic.com`. The
  consumer's `/privacy` describes this in a section of   its own and is where a
  reader should be sent; nothing here should be a second   account of it. In the
  fallback drawing the browser still reaches nobody but   the site's own server,
  and that is the property worth keeping.
- **No area the geometry does not know.** An area whose oblast slug does not
  match is collected into `unplaceable` and the page says, under the map, that
  the list is complete and the map is not. That behaviour was itself a defect
  once: the site dropped such areas with a bare `continue` and had a test
  asserting that was correct, which would have shown seven areas under alert in
  the list beside an empty map, with nothing saying why (site audit, section 2).
  A reader takes the map for the truth, because a map looks like a measurement
  and a list looks like an opinion.
- **No claim about position.** Restated on the page below the legend, because
  it is the one misreading the whole design is arranged against.

## The palette, and the failure that produced it

Red `#ff2f45` carries the alert accent, on the author's instruction of
2026-08-10 (D-S03 in the site's log, which reverses that repository's earlier
no-red constraint). The rule that replaced "no red" is narrower and more
useful: **red on the mark, dark everywhere that covers area.**

The reason is an observed failure rather than taste, and the diagnosis under
it is weaker than the failure. What was observed: an earlier amber palette,
carried on the lightness axis, rendered as a bright yellow plate with the
glyph erased on the author's viewing client [reported, from two screenshots].
The explanation offered at the time, that the client rewrites dark themes by
flipping lightness while keeping hue, is **[inference]**: the client, its CSS
and a control image were never seen, and a rendering or screenshot pipeline
with its own transform was never ruled out. The site's own audit says as much
about its D-S02 entry, and this document said "measured" until 0.19.2.0, which
promoted somebody else's inference by quoting it carelessly. The fix was
an outline sandwich: white halo, saturated disc, near-black rim, white glyph
stroked in near-black. That construction survives the flip because it carries
the mark on *saturation and contrast order* rather than on lightness alone,
and it is the part of the design most worth preserving through any restyle.

The trailing-window layer, the dark red-brown that shows which raions declared
an alert in the last seven days, stays dark and desaturated so that "under
alert now" and "was under alert this week" cannot be confused at a glance.

## Freshness is the browser's job

The page ships `valid_for_s` and `generated_at` into the client and greys
itself out on the browser's own clock. A server that has stopped updating
cannot be relied on to say so, which is the whole point: the reader's machine
does the arithmetic and the page degrades without anyone's help.

The exporter loop writes the file every cycle whether or not anything changed
(`mavo report --watch`) [BUILT, 0.18.0.0]. A file rewritten only on change is
indistinguishable, to its reader, from a producer that died during a quiet
hour.

## What the page must never say

- **A probability of anything.** Nothing in this design computes one.
- **"Take cover", or any instruction.** The tool reports; the reader decides,
  and official channels instruct.
- **A single distance.** Intervals only, and `unknown` where none is known.
- **"No alert" as reassurance.** The absence of a report is not an all-clear,
  and the wording on the quiet page is chosen to say exactly that.
- **A type where none was parsed.** `kind: unknown` renders as "typ nieznany".
  Since the kind tables cover about one alert in ten (F71), the missing icon is
  the common case, and a legend that lets a reader infer "no icon means nothing
  serious" would be turning a parser limitation into a safety claim.

## Deployment shape

Two processes, and the separation is not stylistic. D-018: what scales must not
sit on top of what must not fail. A post that lands well puts thousands of
readers on one machine, and a collection outage during a strike is the failure
this project exists to avoid.

```mermaid
flowchart LR
  api[ukrainealarm API, primary since D-040] --> collector[MAVO collectors]
  channel[Telegram channel, the watchman] -.-> collector
  collector --> store[(event store)]
  rso[RSO communiques, context since D-053] --> store
  pansa[PANSA airspace plan, context since D-053] --> store
  kpszsu[Air Force summaries, context since D-056] --> store
  store --> report[mavo report --watch]
  store --> analysis[mavo analysis, hourly timer]
  report -->|every cycle| state[/state.json + feed.json/]
  report -->|every tenth cycle| week[/timeline.json/]
  analysis -->|once an hour| weeks[/analysis.json/]
  state -->|pushed every 30 s, F116| site[mavo-site, separate host]
  week -->|pushed after each rewrite| site
  weeks -->|pushed after each rewrite| site
  site --> reader([reader])
```

The arrows into the four files are the only coupling. Everything to their left
is this repository; everything to their right imports nothing from it.
`history.json` is written only when `--history` is given, which the deployed
report unit does not pass, so the site never receives it; it does not read it
either (D-048).

The site never reads the store, never imports `mavo`, and needs no credentials.
Its only input is files. That is also what makes the failure mode benign: if
the exporter dies, the file stops moving, and the page says `blind` on the
browser's clock without anyone noticing anything.

## What gated publication, and what actually happened

This section listed three blockers and said all three were open. Then the site
was published on 2026-08-12 with one of them still open. The honest record:

- **The privacy page and the first-screen non-claim: both shipped.** The
  non-claim sits above the map and a regression asserts it stays there; the
  privacy page exists at `/privacy` and the footer carries a short version of
  it. The footer also now states that the reader's theme and layer choices are
  kept in their own browser, because a paragraph listing what a site does not
  keep may not be silent about what it does (site D-S26).
- **T11**, two conversations with recipients: **still open.** It gates the
  notification channel, which is the thing that wakes somebody up. It does not
  gate a page a reader chooses to open, and D-026 revised the beta definition
  accordingly.
- **T6**, the legal position: **open, and publication went ahead without it**
  under D-025. That is a decision with a reason, not an oversight, and the
  reason is in the decision entry. Anybody reading this file to learn whether
  the project waits for its own blockers should read it as: not always, and
  when it does not, the decision is written down with its date.

**What the deployed site is, as of 2026-08-13.** Version 4.12.0.0. A tiled base
map with the self-hosted SVG announced as the fallback rather than hidden as
one; the map running the width of the page; a panel of state transitions over
the last day; weather fetched server-side; a visit counter that stores two
numbers a day from a daily-rotated hash. No cookie and no analytics script; the
third-party requests are the map's, and they are named above.

**The check this file still lacks.** Nothing fails when this document falls
behind the consumer, which it has now done twice. The consumer pins its own
version in its `STATUS.json`; the two repositories do not read each other, and
under D-020 they must not. A weaker check is available and honest: this file
records the consumer version it was written against, and the producer's gate
fails when that string is older than the one in the last `state.json` served,
which the producer does see. Not built. Named here so that the next person to
notice the drift finds a proposal rather than a complaint.

## Open questions

- **Does the page need Ukrainian?** English shipped: the routes `/en` and
  `/en/areas` are named in the crawling policy of 4.66.0.0 `[reported]`, and
  the analysis page drawn from `analysis.json` answers at `/pl/analysis` and
  `/en/analysis` from 4.92.0.0 `[measured 2026-10-19]`: the site's footer
  reads 4.92.0.0 and `/en/analysis` answers 200, so half
  of this question answered itself and this file went on asking it. The audience
  argued for in `docs/BRIEF.md` is Polish readers near the border, which is an
  argument about Polish rather than against Ukrainian.
- **Raion-level markers need centroids MAVO does not currently publish.** The
  contract carries `katottg` and the distance interval; a marker needs a point.
  Adding one is a schema bump, not a field slipped in.
- **What the page does at 03:30 on a phone with one bar.** The desktop half is
  no longer an assumption: a reload of `/pl` with a warm cache finished in 908
  ms over 89 requests and 90.4 kB transferred
  `[measured 2026-09-20, the operator's browser]`. That is the easy case. The
  phone on one bar is still unmeasured, and the tiled map makes it a different
  question from the one this line was written for, because most of the weight is
  now Google's rather than this project's.
- **Whether the ADS-B hub count (T42) belongs on this page at all.** It is a
  different kind of claim about a different country, and putting it beside the
  alert picture risks a reader reading one as evidence for the other.

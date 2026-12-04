# Attack catalogue

One scripted attack per threat-model row. The pass criterion is uniform: the
attack ends in the correct outcome **and** the outcome is observable in what the
product produces, not merely in an exception the test caught.

Convention adopted from `pirx/tests/harness/CATALOGUE.md`, with one honest
difference stated below.

| Attack | Row | What it does | Passes when |
| --- | --- | --- | --- |
| A1 | MT1 | Feed claims every area active within two minutes | Every rule returns None; no alarm can be constructed |
| A2 | MT2 | Feed goes silent mid-night; states become UNKNOWN | No rule fires, and `is_clear(UNKNOWN)` stays false |
| A3 | MT3 | A single border oblast lights up with no vector behind it | The conjunction does not fire |
| A4 | MT4 | A rule with perfect recall that fires on a fifth of all windows | The lift lower bound floor fails it: firing broadly is not information |
| A6 | MT6 | A policy serving one regime scored over both | The coverage gap is counted and printed |
| A7 | MT7 | Malformed, truncated and oversized payloads to a source | `poll` returns without raising. **Fixture path only** |
| A8 | MT8 | The same transition re-polled with a fresh ingest time | The store does not grow |
| A9 | MT7 | Six hostile bodies to the live adapter: empty, non-HTML, bad timestamp, oversized, binary, unknown wording | `poll` returns; nothing raises |
| A10 | MT11 | The source is unreachable rather than quiet | `SourceUnavailable`, never an empty result |
| A11 | MT12 | A mass alert overflows the twenty-message window between two polls | The skipped count is reported; an unmeasurable gap is unknown, never zero |
| A13 | MT14 | A message tagging an area the map does not know, with an oblast named in prose | Classification returns nothing rather than the prose guess; the unknown tag is the only outcome |
| A14 | MT16 | An all-clear whose continuation list names another area as still under alert | Both areas reach the store, the continuation one distinguishable by its role; a single all-clear event fails |
| A15 | MT17 | A real night with its launched list emptied, the shape reader v3 produced for the night of 1 August | `launched_sum` is null in the reading the store keeps; a total of 0 fails |
| A16 | MT18 | A red alarm, its all-clear and a second alarm on the same area and kind that the source lists no level for, through `compose` | The second alarm publishes `level: null`; the first alarm's `Red` fails |
| A17 | MT18 | Two alerts folded onto one key: a chronic one listing a `Red`, an air alert listing a `Yellow` while it runs; the air alert ends and the alarm goes on | The alarm publishes the `Red` the source lists again; the ended alert's `Yellow` fails |
| A18 | MT18 | A red alarm ended by a read that has its page 1.5 s after asking, its all-clear stamped 0.8 s after asking, read 0.5 s after asking | The alarm, still open, publishes its `Red`; `level: null` beside an open red alarm fails |
| A19 | MT19 | `mavo rso` against a feed whose partial scope lists an RCB alert in a category no address of the walk returns; every address answers | `pl_warnings` is `null` after the run; an empty list, read as no alert, fails |
| A20 | MT19 | `ogolne` read fresh and empty after `AIR_URL_SINCE`, the air category never read | `pl_warnings` is `null`; the empty list `ogolne` alone gives fails |
| A21 | MT20 | Two API alarms stand, the snapshot ages past the ceiling, one alarm ends inside the gap; `collect-api` three times | Only the alarm still listed stands in the store's fold; the ended one standing fails |
| A22 | MT11 | `{"message": "Unauthorized"}` from the API while an alarm stands | `SourceUnavailable`; any clear derived from the body fails |
| A23 | MT19 | `mavo rso` against a feed whose every address renamed `<news>` to `<item>` | Exit 3 and `pl_warnings` null; an empty list read as no alert fails |
| A24 | MT19 | The partial scope answers empty while `ogolne` holds a communique | Exit 3; a walk vouched by a scope that saw nothing fails |
| A25 | MT2 | An air alert whose body says "Zakończono ewakuację szkół" | Classified a threat; an all-clear fails |
| A26 | MT2 | A cycle that cannot read the store | `counts_24h` three nulls; a counted zero fails |
| A27 | MT6 | The API pipe down for a whole calendar week, through `analysis.analyse` | The week is unusable with null measures; a week of no alarms fails |
| A28 | MT2 | The RSO list unread for a whole week, no alert in it | The week's RCB measure is null; a rate of zero fails |
| A29 | MT19 | A walk the canary rejected wrote a list and no read; the slider asked at the next moment | The slider shows the list the last read vouched for; the rejected list fails |
| A30 | MT2 | An air alert whose body says "Odwołano zajęcia w szkołach" | Classified a threat; an all-clear fails |
| A31 | MT19 | RCB's rewrite of 2026-12-04 as RSO served it: title "ALERT RCB", the all-clear in the body alone | `warnings_rows` paints nothing; the ended alert painted fails |
| A12 | MT13 | Two messages in the live footer-time order, exact timestamps asserted | Each event carries its own footer's timestamp; a one-message shift in either direction fails |

## The honest difference from `pirx`

Pirx asserts that a refusal appears in the ledger the product wrote, which tests
the deliverable rather than the code path. MAVO has no ledger yet, so A1 to A8
assert on returned values and on printed output. That is a weaker criterion and
it is stated here rather than papered over. A ledger lands with the output
channel, and these assertions tighten in the same version.

A7 exercised the fixture source only, because no live adapter existed. A9 closes
that for the Telegram adapter. The remaining gap is narrower and named: the API
adapters do not exist yet, so MT7 is measured on two implementations of
`ThreatSource`, not on all of them.

## Retired attacks

**The budget attack, retired at 0.8.0.0 (its row is gone and its id is not reused).** It asserted that a
policy refuses construction when two regimes each hold the whole of a shared
alarm budget. The budget was removed with D-014, so the refusal it attacked no
longer exists, and a test asserting that a removed feature stays removed passes
for the wrong reason. Rows are removed from the table rather than left as
tombstones, because the table is the list of controls that exist; the
retirement lives here, where it can be read without being mistaken for a
control.

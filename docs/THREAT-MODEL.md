# THREAT-MODEL

```
Document:  docs/THREAT-MODEL.md, version 2.12 / 2026-12-04
Audience:  a contributor adding a control, and anyone trying to break this
Companion: MECHANISMS (how each control works), tests/harness/CATALOGUE.md (the
           scripted attack per row), METHODOLOGY (what was found by trying)
Note:      every row carries a control or a **named acceptance**, and every
           acceptance carries the trigger that would reopen it. An accepted risk
           with no trigger is an unaddressed one with better manners
```

## Contents

1. [Who benefits from the output being wrong](#who-benefits-from-the-output-being-wrong)
2. [Rows](#rows)
3. [Residual, stated rather than hidden](#residual-stated-rather-than-hidden)
4. [What the maintainer can do](#what-the-maintainer-can-do)


Adversaries against this tool, not against the world. Rows are numbered MT1
upward with no gaps, each carrying either a control or a named acceptance, and
the test that measures it. `tools/docs_audit.py` fails on a gap or a count that
disagrees with `STATUS.json`.

An accepted risk is not an unaddressed one. It has a trigger that would reopen
it, and where possible a harness attack that asserts the acceptance, so that
forgetting it costs a deliberate test change.

## Who benefits from the output being wrong

An actor conducting incursions benefits in both directions. A false negative
removes warning. A sustained false-positive rate removes attention, which is
cheaper to induce and lasts longer.

## Rows

| Row | Threat | Control or acceptance | Measured by |
| --- | --- | --- | --- |
| MT1 | A source reports implausibly broad simultaneous activation, manufacturing an alarm | Poison suppression: eight or more distinct areas inside 120 seconds suppresses every rule | `test_rules.py::test_poisoned_feed_is_suppressed_entirely`, harness A1 |
| MT2 | A source goes silent during a real event and silence reads as safety, or speaks ambiguously and the ambiguity reads as safety | `AlertState.UNKNOWN` and `AlertState.PARTIAL_CLEAR` are distinct states; `is_clear` is affirmative, never the negation of ACTIVE, and the lint enumerates the enum rather than naming states | `test_schema.py::test_unknown_is_not_the_safe_state`, `test_sprint5.py::test_f26_a_partial_all_clear_never_resolves_to_clear`, harness A2 |
| MT3 | A single fabricated alert in one border oblast raises an alarm | Alarm tier requires the conjunction; one area cannot raise one | `test_rules.py::test_border_only_does_not_fire_the_conjunction`, harness A3 |
| MT4 | A rule that fires broadly enough to be right eventually buys an alarm by never missing: perfect recall, significant association, and no information in the firing | The gate's lift floor. A rule must beat the base rate at the *lower* bound of its precision interval, so a calendar fails on the one statement it cannot make. Replaced the alarm-rate condition at 0.8.0.0 (D-014) | harness A4, `test_attacks.py::test_a4_perfect_recall_does_not_buy_past_the_lift_floor` |
| MT5 | Budget laundering: several rules each cleared at the full budget produce a multiple of it | **Row retired at 0.8.0.0 (D-014).** The control was a construction-time refusal in `DecisionPolicy` and it was removed with the budget. Recorded rather than deleted: the attack was real while the budget existed, and a threat model that quietly loses rows cannot be diffed against its own history |
| MT6 | A partial policy reads as complete because unserved crossings left the denominator | Coverage gaps are counted by kind, exposed as `has_coverage_gap`, and printed | `test_sprint3.py::test_f8_partial_policy_reports_its_gap`, harness A6 |
| MT7 | Hostile input converts into an outage: a malformed payload crashes the collector during the window that matters | Contract: `ThreatSource.poll` absorbs every content failure and reports it. Measured on the fixture, Telegram and API adapters. The last of those was the sentence's own falsification: it said the API adapters did not exist while `ukrainealarm_source.py` had been the primary source since D-040 | harness A7 and A9, `test_telegram.py::test_hostile_bodies_do_not_raise` |
| MT8 | Re-polling an unchanged feed multiplies rows until replay stops reconstructing the past | Idempotence by content hash, which excludes `ts_ingest` | `test_store.py::test_repoll_with_new_ingest_time_does_not_duplicate`, harness A8 |
| MT9 | Correlated upstream failure. Both feeds draw on the same upstream alerting chain, so two-source agreement is not independent confirmation. Sharpened on 2026-08-29, when the channel stopped publishing and the API kept going: the two share an upstream but not a delivery path, which is exactly the failure two feeds do protect against and the only one | **Accepted, named.** Two sources protect against transport failure only. Trigger to reopen: either service moving to its own acquisition, or the ADS-B channel landing as a genuinely independent observation | not testable in-tree; recorded in `docs/DECISIONS.md` D-010 |
| MT10 | Access revoked without cause. Both Ukrainian feeds grant access revocable at any time with no notice, and the ukrainealarm contract changes unilaterally by being reposted | **Accepted, named.** Mitigated by more than one source and by hashing the contract on each run (T12). Trigger to reopen: a Polish channel with a stated availability commitment | T12 acceptance test, not yet implemented |
| MT11 | An unreachable source is read as a quiet one, so an outage looks like an empty sky | `SourceUnavailable` is raised only for reachability; content failures never produce it. The two paths cannot be confused by a caller | harness A10, `test_telegram.py::test_an_unreachable_source_refuses_rather_than_returning_nothing` |
| MT12 | **Modelled, not observed.** Every production reading of the skipped counter is `0` or `unknown`, and no overflow has ever been measured `[measured 2026-09-10, from `docs/DEPLOYMENT.md`]`; the burst counts that look larger than a page are events, not messages, because one message names several areas (T37). The row stands on arithmetic rather than on an incident, which is the right reason to keep it and a fact the row did not carry until 0.54.6.0. The page is a window of roughly twenty messages. During a mass alert the channel emits more than that between two polls, and the skipped messages leave no trace, so an overflow reads as a quiet channel | Post ids are compared across polls and the skipped count is reported. Where it cannot be measured, on a first poll or a page without ids, it is reported as unknown rather than zero | harness A11, `test_sprint5.py::test_f27_a_skipped_window_is_counted` |
| MT13 | The live page carries each message's timestamp in its footer, after the text. A page-wide scan that assumes the opposite order pairs message N's time with message N+1's text: every `ts_source` one message late, silently, during exactly the mass alerts that matter (F50). Not an attacker's move but the same damage as one: a systematic falsification of the input the lead-time claim rests on | Messages are isolated by their `data-post` anchor and the timestamp is searched within the block only, so the pairing cannot cross a message boundary by construction. The page fixture is a captured live order, not a synthetic one written to the parser's assumption | harness A12, `test_telegram.py::test_f50_footer_time_pairs_with_its_own_message` |
| MT14 | The channel's vocabulary drifts on its own schedule. A tag the area map has never seen, in a message that also names an oblast in prose, produced a warning naming the wrong place: a guess from the table that scores 0 of 20, attached to an event, while the unknown tag was reported separately as though nothing had been decided (F60). A report naming the wrong place is worse than no report, because it is actionable | A message whose tags resolve to nothing returns no classification at all, so the unknown tag is the only outcome. The prose fallback is reachable only from messages carrying no tags | harness A13, `test_areas.py::test_f60_an_unknown_tag_does_not_fall_back_to_the_oblast_table` |

| MT15 | **Latent, and the precondition is stated because this repository does not currently meet it.** Two runs against one output directory double the request rate against a service whose tolerance was measured over a single burst of twenty. The lock preventing that was a pid written to a file and a liveness test on it, and a pid means nothing outside the namespace that issued it. **MAVO runs zero containers** (`docs/DEPLOYMENT.md` section 8), and within one namespace the old check worked: a live holder was found alive and the second run refused. The hole was reachable only across namespaces, so the exposure on the deployment that exists was nil, and the row is here because the control was false rather than because harm occurred. Reproduced 2026-09-10 as two processes in separate pid namespaces on one directory - the mechanism, not two containers on a mounted volume, which has still never been run (T26) | Exclusion is `flock` on a descriptor against the inode, so contention is the kernel's and no pid is consulted. The liveness heuristic is removed rather than left unused, and a test fails if `os.kill` returns to the module | `test_t26_directory_lock.py::test_a_dead_pid_in_the_file_does_not_release_a_held_lock`, and `::test_a_second_pid_namespace_cannot_take_the_lock` where `unshare` runs |
| MT16 | An all-clear speaks for the areas its own message says are still under alert. The channel writes the cleared area as a tag and the areas where the alert continues as prose after a marker, so a reader of tags alone emitted an all-clear and nothing else, the system going quiet about a place its source had just called dangerous. **Numbered at 0.56.0.0 (F186)**: the harness has guarded it since sprint 8 under the label MT15, which in this table was already the directory lock | The continuation areas become events of their own with `AreaRole.CONTINUATION`, carried through the store to `state.json` (T37, D-024) | harness A14 |
| MT17 | A night the reader failed to read renders as a launched total of zero. `all(...)` is true of an empty list, so "sum when every item carries a count" is satisfied by a night with no launched items at all, and the total that comes out is a figure the Air Force never published, under their name. Reader v3 stored the night of 1 August exactly so and reported it consistent (D-056, decision 9) | `launched_sum` is None for an empty list as well as for a list with an unknown count, computed once by the producer; a night whose checks failed publishes their headline alone, so no list of ours reaches a reader beside it | harness A15, `tests/test_strike.py` |
| MT18 | The level on the map is not the one the source lists, either way round. **A level the source no longer lists stays:** the level stream keys a declaration on its word and its moment and records its first sighting, so after an alarm ends its last declaration is still the newest row on the key, and a join on the key paints the next alarm with it; and when one of two alerts folded onto one key ends, the API lists the other's older record as current again, a record the table already holds, so the newest row stays the ended alert's. **A level the source still lists is withheld,** and the consumer prints that the source lists none: a read that speaks from the moment it asked ends the level of every alarm it ended before the alarm itself, whose all-clear is stamped when the page arrived; and a picture whose newest read is newer than its replay drops the level of an alarm that read ended (F198). The map fills by level from D-063, so either is a wrong colour on the primary surface | `mavo.levels`: a declaration stands beside an ACTIVE kind from its own stamp until a read asked after its newest listing has its page in hand (`alert_levels.last_read`, written by `collect-api` before the read is recorded), so no listing older than the read in effect keeps it; the read in effect is the newest asked among those whose page was in hand; a picture uses no read recorded after its replay began (`read_horizon`); one rule, asked by `compose` and by the timeline | harness A16, A17 and A18, `tests/test_d063_levels.py` |
| MT19 | A publisher's vocabulary grows and the reader's does not, so a country with alerts reads as a quiet one. **Observed (F203):** RSO opened the category `atak-z-powietrza` on 2026-10-21 and moved RCB's air-attack communiques into it; the walk read its five known addresses without one failure for two days, and the map, the slider and the forty-eight-hour register said RCB had raised nothing while it had raised alerts in both border voivodeships. No read failed, so no control keyed on failure could notice. **The other way round, observed (F209):** from 2026-10-16 RCB ended lubelskie alerts in a body sentence no term knew ("Odwołano zagrożenie atakiem z powietrza"), the title still "ALERT RCB", four times to 2026-12-04, and each time the map, the slider and the register painted an alert RCB had ended | Each walk reads the partial scope `wszystkie` as a canary (`rso.unwalked`); a communique it lists that no known category returned, or a comparison the run could not make, leaves no read row for any address of the run, and each address's list is taken at its own read, so no list of it is shown (D-065). The map scope is `ogolne` and `atak-z-powietrza` from `poland.AIR_URL_SINCE`, and a moment that needs an address nobody read is `null` and unread, never quiet. The canary is two-sided since 0.63.0.0 (F204): a record under a tag the parser does not know is counted unreadable rather than absent, and a scope that does not list what the walk read in the categories it covers vouches for nothing; the slider takes each address's list at its own read, as the live map does. **Residual:** a category the partial scope also leaves out, as it leaves out `stany-wod`, passes the canary unseen. An all-clear is read by terms that are the publisher's measured sentences, each admitted with a positive and a negative fixture (D-067, D-071). **Residual:** a wording no term knows still paints an ended alert until its `valid_to`, and nothing in the tree notices it | harness A19, A20, A23, A24, A29 and A31, `tests/test_f203_air_category.py`, `tests/test_f204_review.py`, `tests/test_f209_all_clear_in_the_body.py` |
| MT20 | An observation gap renders an alarm that ended inside it as standing, under `feed=ok`, until the same area's next alarm ends. **Observed by the review of 2026-10-08 and again on 0.62.0.0:** a stale snapshot withheld the diff, the next fresh one was taken against the shorter list, and nothing else ever ended an API alarm; `reconcile` closed channel ghosts only | After a `missing`, `corrupt` or `stale` snapshot, `collect-api` closes every API alarm the store holds open and its own read does not list, dated by that read and marked `absent after observation gap`; `reconcile` closes an API ghost a fresh snapshot omits when the row predates the snapshot (D-066) | harness A21, `tests/test_f204_review.py` |

## Residual, stated rather than hidden

A source that is subtly late rather than silent degrades lead time without
tripping anything. Not currently detected. T5 plans a rolling latency
distribution with an alert on drift.

The output channel does not exist yet, so its threats (a compromised publishing
path sending arbitrary warnings to a trusting audience) are not modelled here.
They land with the channel, in the same version, or the channel does not land.
`docs/MOBILE.md` drafts the rows they will become.

*Amended 0.7.0.0.* That deferral was written while the plan misstated the
project as private-circle only (F53). At the project's actual scope, a public
warning system, the same compromise is a mass-notification event whose harm is
not proportional to recipient count: a false airspace alarm arriving at once
across a region is an incident in its own right. The deferral stands, because
modelling a channel that does not exist produces rows nothing can test, but the
priority does not: these rows are a precondition of the public tier rather than
a follow-up to it, and `docs/MVP.md` Audience D states them as blockers.

## What the maintainer can do

A single maintainer cannot notice a structural claim going stale, which is why
`tests/lint_*.py` and `tools/*_audit.py` assert structure rather than trusting
review. The specific failure being guarded against is documentation describing a
protection the tree no longer implements.

# TODO

<!-- index:begin -->

### Where the backlog stands

**45 of 96 closed, 51 open.** Counted from the entries below by `tools/todo_index.py`, which the gate re-runs, so this table cannot drift from the list it summarises.

| State | Count | What it means |
| --- | --- | --- |
| `done` | 40 | Finished, with the release that closed it named in the entry |
| `moved` | 5 | Owned by another repository; the entry here is a pointer, not a copy |
| `ready` | 38 | Nothing external blocks it; it needs a session |
| `decision` | 8 | Waiting on a judgement rather than on work |
| `blocked-external` | 3 | Waiting on somebody outside this project |
| `deferred` | 2 | Deliberately parked, with the decision that parked it named |

### Priority tiers

Tiers are a claim about *order*, not about importance, and they move as the project moves. Declared per entry so this table is generated rather than maintained.

| Tier | Meaning |
| --- | --- |
| **1** | Blocks something already promised, or a measurement without which a shipped claim is unsupported |
| **2** | Real work that nothing is waiting on today |
| **3** | Worth doing, worth dropping if the project turns |

**Tier 1, 18 open:** [T6](#t6-legal-position-on-distributing-warnings-to-people-other-than-the-operator), [T39](#t39-tolerated-poll-rate-under-continuous-operation), [T11](#t11-ask-whether-anyone-actually-wants-this), [T34](#t34-what-is-in-the-066-of-messages-without-a-tag), [T36](#t36-the-hand-labelled-sample-retargeted), [T46](#t46-declarations-phrased-without-a-declaration-word), [T54](#t54-observe-the-staleness-machine-crossing-once-on-a-real-host), [T73](#t73-the-delivery-cadence-has-no-record-in-this-projects-own-sink), [T78](#t78-the-corpus-measurements-were-taken-against-the-wrong-text), [T81](#t81-an-alert-episode-has-no-expiry-and-a-kind-declaration-does), [T85](#t85-the-polish-pipes-on-the-host-read-rather-than-declared), [T86](#t86-how-rcb-ends-an-alert-measured-over-a-week-of-recorded-rows), [T89](#t89-the-strike-tally-on-the-host-read-rather-than-declared), [T92](#t92-the-two-days-of-rcb-alerts-on-the-host-read-rather-than-declared), [T93](#t93-the-level-on-the-host-read-rather-than-declared-and-the-reading-a-decision-defers-to), [T95](#t95-the-sixth-rso-category-and-the-canary-on-the-host-read-rather-than-declared), [T98](#t98-the-rso-cadence-the-repository-declares-is-still-900-s), [T99](#t99-the-running-week-on-the-analysis-page)

**Tier 2, 20 open:** [T7](#t7-onboarding-probe-from-a-clean-clone), [T8a](#t8a-is-there-any-ingestible-polish-source-measured-against-feed-spec), [T8b](#t8b-does-poland-enter-the-products-scope), [T12](#t12-detect-changes-to-the-ukrainealarm-offer-contract), [T29](#t29-measure-disengagement-instead-of-assuming-it), [T31](#t31-katottg-as-a-versioned-file), [T33](#t33-alias-table-between-the-channel-and-the-register), [T35](#t35-turn-the-negative-result-into-a-measurement), [T59](#t59-tags-the-channel-emits-that-the-register-map-does-not-hold), [T61](#t61-s7-against-t31-t33-and-t34-decide-then-record), [T43](#t43-raion-centroids-in-the-contract), [T48](#t48-apple-critical-alerts-entitlement), [T49](#t49-two-denominators-for-the-western-share-and-one-number-quoted-for-both), [T67](#t67-the-rso-reader-and-what-it-is-a-reader-of), [T71](#t71-the-collect-path-writes-to-journald-only-and-journald-is-not-a-sink), [T79](#t79-one-page-walking-loop-or-six-that-can-disagree), [T82](#t82-the-channels-silence-measured-as-a-distribution), [T87](#t87-the-primary-collector-and-the-delivery-unit-run-unconfined), [T96](#t96-feed-spec-on-the-publishers-sixth-category), [T97](#t97-a-wrong-figure-in-prose-fails-no-gate)

**Tier 3, 13 open:** [T1](#t1-request-the-alertsinua-api-token), [T3](#t3-resolve-r2-which-currently-adds-nothing), [T5](#t5-rolling-feed-latency-drift-detection), [T41](#t41-prototype-the-push-interface-and-compare-it-against-polling), [T10](#t10-find-a-history-source-deep-enough-to-calibrate-on), [T14](#t14-second-signal-type-for-the-drone-regime), [T28](#t28-the-crossing-event-list-dated-and-sourced), [T56](#t56-is-there-an-alert-feed-for-the-romanian-border-and-the-baltics), [T57](#t57-a-week-of-the-picture-statistics-a-reader-can-open), [T58](#t58-traffic-and-road-conditions-near-the-border-refused-as-posed), [T70](#t70-which-side-drops-the-packets), [T74](#t74-the-delivery-timer-describes-a-cadence-it-stopped-running), [T88](#t88-the-host-reading-as-a-mavo-subcommand)

### By sprint

Sprint numbering follows `docs/MVP.md`. Tasks with no sprint are either outside the beta path or not yet placed on it.

| Sprint | Open tasks |
| --- | --- |
| **S7** | [T31](#t31-katottg-as-a-versioned-file), [T33](#t33-alias-table-between-the-channel-and-the-register), [T34](#t34-what-is-in-the-066-of-messages-without-a-tag), [T61](#t61-s7-against-t31-t33-and-t34-decide-then-record) |
| **S10** | [T11](#t11-ask-whether-anyone-actually-wants-this) |
| **S11** | [T7](#t7-onboarding-probe-from-a-clean-clone), [T29](#t29-measure-disengagement-instead-of-assuming-it) |
| **S12** | [T36](#t36-the-hand-labelled-sample-retargeted) |
| **unassigned** | [T1](#t1-request-the-alertsinua-api-token), [T3](#t3-resolve-r2-which-currently-adds-nothing), [T5](#t5-rolling-feed-latency-drift-detection), [T6](#t6-legal-position-on-distributing-warnings-to-people-other-than-the-operator), [T39](#t39-tolerated-poll-rate-under-continuous-operation), [T41](#t41-prototype-the-push-interface-and-compare-it-against-polling), [T8a](#t8a-is-there-any-ingestible-polish-source-measured-against-feed-spec), [T8b](#t8b-does-poland-enter-the-products-scope), [T10](#t10-find-a-history-source-deep-enough-to-calibrate-on), [T12](#t12-detect-changes-to-the-ukrainealarm-offer-contract), [T14](#t14-second-signal-type-for-the-drone-regime), [T28](#t28-the-crossing-event-list-dated-and-sourced), [T35](#t35-turn-the-negative-result-into-a-measurement), [T59](#t59-tags-the-channel-emits-that-the-register-map-does-not-hold), [T43](#t43-raion-centroids-in-the-contract), [T46](#t46-declarations-phrased-without-a-declaration-word), [T48](#t48-apple-critical-alerts-entitlement), [T49](#t49-two-denominators-for-the-western-share-and-one-number-quoted-for-both), [T54](#t54-observe-the-staleness-machine-crossing-once-on-a-real-host), [T56](#t56-is-there-an-alert-feed-for-the-romanian-border-and-the-baltics), [T57](#t57-a-week-of-the-picture-statistics-a-reader-can-open), [T58](#t58-traffic-and-road-conditions-near-the-border-refused-as-posed), [T67](#t67-the-rso-reader-and-what-it-is-a-reader-of), [T70](#t70-which-side-drops-the-packets), [T71](#t71-the-collect-path-writes-to-journald-only-and-journald-is-not-a-sink), [T73](#t73-the-delivery-cadence-has-no-record-in-this-projects-own-sink), [T74](#t74-the-delivery-timer-describes-a-cadence-it-stopped-running), [T78](#t78-the-corpus-measurements-were-taken-against-the-wrong-text), [T79](#t79-one-page-walking-loop-or-six-that-can-disagree), [T81](#t81-an-alert-episode-has-no-expiry-and-a-kind-declaration-does), [T82](#t82-the-channels-silence-measured-as-a-distribution), [T85](#t85-the-polish-pipes-on-the-host-read-rather-than-declared), [T86](#t86-how-rcb-ends-an-alert-measured-over-a-week-of-recorded-rows), [T87](#t87-the-primary-collector-and-the-delivery-unit-run-unconfined), [T88](#t88-the-host-reading-as-a-mavo-subcommand), [T89](#t89-the-strike-tally-on-the-host-read-rather-than-declared), [T92](#t92-the-two-days-of-rcb-alerts-on-the-host-read-rather-than-declared), [T93](#t93-the-level-on-the-host-read-rather-than-declared-and-the-reading-a-decision-defers-to), [T95](#t95-the-sixth-rso-category-and-the-canary-on-the-host-read-rather-than-declared), [T96](#t96-feed-spec-on-the-publishers-sixth-category), [T97](#t97-a-wrong-figure-in-prose-fails-no-gate), [T98](#t98-the-rso-cadence-the-repository-declares-is-still-900-s), [T99](#t99-the-running-week-on-the-analysis-page) |

<!-- index:end -->

Every item carries a status, a tier, a blocker type where one exists, and an
acceptance test, so that "done" is not a matter of opinion and neither is
"next".

Status: `ready` | `blocked-external` | `decision` | `debt` | `deferred` | `done` | `moved`
Tier: `[tier 1]` | `[tier 2]` | `[tier 3]`, meaning below.

### Where the project is

*Rewritten at 0.50.0.0, and the version is in this sentence on purpose.* The
paragraph this replaces described 0.19.0.0 to 0.19.4.0 as "the last four
releases" and was still saying so at 0.32.4.0, thirteen minor versions later;
its successor was written at 0.37.0.0 and left standing for thirteen more.
The generated block above it cannot drift, by construction. This part can, it
did, and it is the part a reader reaches first. Anyone editing here restates
the version they wrote it at, so the next drift is visible rather than
inferred.

**Sprint S10, declared open.** `tools/todo_index.py` reads the first sentence
of this paragraph literally and compares it against the sprint rows in
`docs/MVP.md`, which is why that sentence survives rewrites the rest of the
paragraph does not. Nothing of S10 has been built: it is delivery, and there is
no delivery path.

**S9 closed at 0.54.0.0, on an amended criterion and recorded as amended, the
way S7 and S8 were.** The amendment is D-051 and it withdraws one clause rather
than declaring it met. Two of D-032's three clauses are met and measured: the
window ran to 2026-08-20 11:02:06 UTC and closed clean, zero restarts against
the two the amendment permitted, 7,850 attempts at a 33.0 s cadence, continuity
measured rather than assumed. The third - the latency distribution written into
`docs/CHANNEL.md` 8a - **is withdrawn from this sprint and not met**, and
section 8a stays empty rather than being filled to close a row. What that costs
is stated in D-051 and in `docs/MVP.md` section 7 beside S8's western asterisk:
every claim in this repository about how late the picture is remains an
unmeasured assumption, and closing the sprint does not change that by one
second.

**Why the row was not written, and only one of the three reasons was ever
real.** The entry said it was waiting on T66, `done` since 0.41.0.0, so that
blocker was discharged nine releases before anybody re-read the sentence it was
blocking - the F118 shape in reverse, where the good news is what goes
unnoticed. The real obstacle was structural: `tools/latency.py` read the event
store while living in a directory the wheel does not install, so the instrument
had never been runnable where its input lives. **That is repaired at 0.54.0.0**
(T84, D-038 applied to its class), and running it against a store immediately
found two defects that would have gone into the row: it read a table the schema
does not have (F154) and it pooled two feeds measuring different quantities
(F155). The third obstacle expired on its own: T40 needed a week of continuous
collection and the channel supplied fifteen days before falling silent, so the
window is closed history rather than something to wait for.

**The clause was withdrawn rather than met because the row would no longer
measure what the criterion meant by it.** Since 2026-08-30 the channel is the
watchman and `api.ukrainealarm.com` is the source (D-040). A distribution over
channel rows is a true statement about the channel and not about how late this
instrument's picture is, and the equivalent figure for the API has never been
taken. Writing the row is still worth doing and is one command now rather than
a wait; it is T40, off the sprint board and tier 1 where it belongs.

**S8 closed on 2026-08-17, on an amended criterion and recorded as amended**,
the way S7 did. The report composes, the command runs, the contract ships and
the distance column is verified three ways. **The hand-checked accuracy sample
was withdrawn from it**, not met: it is drawn from western areas under alert,
that population has not appeared, and no engineering week brings it forward.
It is T36, retyped `blocked-external` and moved to **S12**, the sprint that
decides whether this project is finished rather than merely built. The full
statement of what that costs every accuracy figure here is the western
asterisk in `docs/MVP.md` section 7, and anyone quoting a number from this
repository should read it first.

**Releases since S8 have been repairs and instruments, not sprint work**, and
counting them as progress towards beta would be the mistake the paragraph above
was written to prevent. 0.19.x was an audit and its consequences; 0.2x and 0.3x
added the event stream, the threat-kind measurement, the latency instrument
(T40, built and unread), the corpus census, the privacy gate and the tooling
that keeps this file honest. Useful, and orthogonal to the sprint plan.

**The host was current when this paragraph was written and is not now** -
0.36.0.1 installed 2026-08-21 was the reading then; `docs/DEPLOYMENT.md`
records 0.53.4.0 installed 2026-09-09 and four releases outstanding behind it.
The sentence is corrected rather than deleted because a narrative that quietly
re-dates itself is how F140 happened. The week it describes produced the
week since the sentence this one replaces was written produced the project's
densest run of field findings: F108 through F110 in the register, the 0.076%
pin withdrawn against a measured 9.9%, the packet-loss hypothesis closed at
power and the rate-limit one reopened (T39), and a retry in the transport that
has yet to be observed doing its job (T69). All of it is repairs and
instruments, none of it is sprint work, and the paragraph above about not
counting those as progress applies to this week most of all.

## T1. Request the alerts.in.ua API token
Status: `blocked-external` (access) [tier 3]
**This is the only item that does not shrink by writing code.** It gates the real
backtest, which gates every audience in `docs/MVP.md`. It should have been the
first action of sprint 0 and precedes any further editor work.
**Acceptance:** a token in the local keychain and one successful authenticated
call recorded with its latency.

## T2. Split the decision into missile and drone regimes
Status: `done` (sprint 3, 0.2.0) [tier 3]
Sprint 2 finding: no single rule holds both the alarm rate and drone-night
recall.
**Acceptance met:** `mavo policy` reports both regimes; the missile regime passes
all three conditions against its allocated share. The drone regime does not, and
is demoted under D-009 rather than accommodated.

## T3. Resolve R2, which currently adds nothing
Status: `ready` (still open after sprint 3) [tier 3]
The conjunction's numbers are identical to R3, so the third conjunct is inert.
**Acceptance:** either R2 is redefined and the conjunction's contingency table
differs from R3's, or R2 is removed and the README stops describing it.

## T4. Executable claim behind the never-raise parser guarantee
Status: `done` at 0.39.1.0 [tier 3]
Sprint 4 delivered the suite for the Telegram adapter (F17, harness A9); the
fixture source generates rather than parses, so hostile input does not apply to
it. What remains is the rule for adapters that do not exist yet.
**Acceptance:** every future `ThreatSource` that parses external input lands with
its hostile suite in the same release, and a lint or convention makes an adapter
without one visible. Malformed, truncated, oversized and hostile payloads; no
exception escapes; unparseable records counted rather than dropped.

**Closed at 0.39.1.0.** `tools/adapter_lint.py` is a gate step. It reports a
module under `mavo/sources/` that parses external bytes and has no test module
exercising hostile input. Keyed on *parsing*, not on `ThreatSource`: `rso.py`
implements no protocol and parses a third party's JSON, so a protocol-shaped
rule would have exempted the newest parser in the tree. Three adapters pass,
two modules are exempt with written reasons, and the check is verified red
against a planted adapter whose only test names a well-formed document.


## T5. Rolling feed-latency drift detection
Status: `ready` [tier 3]
Residual risk in the threat model: a subtly late source degrades lead time
without tripping anything.
**Acceptance:** a test where a source's latency doubles mid-history and the run
reports degradation.

## T6. Legal position on distributing warnings to people other than the operator
Status: `decision`, **due at the beginning of September**. Parallel track, and the only dated item left in the plan: it is answered by counsel or it is not, and no engineering time shortens it (`docs/MVP.md` section 7). [tier 1]
Does not shrink by writing code. Needs counsel, not a sprint.
**Acceptance:** a written position in `docs/DECISIONS.md` with a named basis.
*Restated 0.7.0.0.* The original title asked about a private circle, which is
the intermediate tier and not the destination. The question that actually gates
Audience D is distribution to recipients the operator does not know, and the
answer to the narrower question does not imply the broader one. Asking counsel
the smaller question would have produced a correct answer to the wrong
question, which is the more expensive kind of mistake here (F53).

## T7. Onboarding probe from a clean clone
Status: `ready`, **S11**. The visibility question that had been travelling with [tier 2]
this task is resolved separately in `docs/MVP.md` section 4 on 0.16.1.0:
repository visibility is not an Audience C criterion. What remains here is the
probe itself, which was always an engineering task.
**Acceptance:** a fresh clone into an empty directory, README followed from zero,
with the point of failure recorded. Not "it looks correct".


## T39. Tolerated poll rate under continuous operation
Status: `ready` [tier 1]. *Raised from tier 2 on 2026-08-11: the first
field measurement is not what this entry expected.* *Off S9 at 0.54.0.0: the
next step is a probe at production cadence over hours on the host, which is
operator time rather than engineering, and D-032 never named it as a clause
of the sprint's criterion.*

**Measured on the cloud host, 2026-08-11, 20:18 to 22:37 UTC** [measured, one
window, n=60 polls at a ~130 s interval]:

| Quantity | Value |
| --- | --- |
| Unreachable polls | 9 of 60, 15.0% |
| Over the wider 12-hour journal | 11 of 95, 11.6% (Wilson 6.6-19.6%) |
| Longest run of consecutive failures | 2 |
| Longest gap between successful reads | 7.0 min (median 2.3 min) |
| `valid_for_s` threshold for a degraded page | 600 s |

**The failures do not trip the staleness threshold, and the margin is three
minutes rather than the eight an independence assumption would predict.**
Consecutive failures happen; they were assumed away and should not have been.

**Three explanations tested, two closed:**

- *Rate limiting by the source.* **Closed by measurement.** Ten requests in
  fifty seconds all returned 200 with a median of 0.24 s, a rate twenty-six
  times more aggressive than production. A limiter that tolerates that would
  not be tripping at 130 s.
- *The IAP tunnel.* **Closed by construction.** `mavo-collect.service` reaches
  `t.me` directly over IPv6 and knows nothing about IAP, which is the
  administrative path. The tunnel does drop, observed twice on 2026-08-11, and
  that is a separate finding about the operator's own access rather than about
  collection.
- *Packet loss on the IPv6 path.* **Open.** The mechanism fits: successful
  polls take 0.24-0.45 s against a 10 s timeout, so a failure is a stall of an
  order of magnitude, and a lost SYN retried at 1, 2, 4 and 8 seconds lands
  past the ceiling. A 60-packet ping showed 0% loss and RTT 22 ms with 0.12 ms
  deviation, **but that probe had 45% power against a 1% loss rate**, so it
  neither confirms nor refutes. 600 packets gives 99.8%.

**Retracted from the first reading of this data:** the apparent rise from 6.7%
in the first half of the window to 30.8% in the last thirty minutes. Fisher
p = 0.145 on 2/30 against 7/30. Nine failures cannot carry a trend, and the
claim was made before the arithmetic.

**What to do next, in order, and deliberately not "change the interval":**

1. **Report the elapsed time on the refusal.** `[UNREACHABLE]` says nothing
   about how long it waited, so a stall that hit the 10 s ceiling and a
   refusal that bounced in 20 ms are indistinguishable in the journal. That is
   a probe whose outcomes do not separate its hypotheses, which is F44 in the
   diagnostics rather than in the schedule. Small change, and the next night's
   journal answers the question by itself.
2. **600-packet ping, and a TCP-level equivalent**, because ICMP can be
   policed differently from TCP and a clean ping is only circumstantial.
3. **A week of the instrumentation this entry already asks for**, at the
   current interval, before any ladder step. The baseline is the thing missing.
4. **Only then** consider a single in-poll retry or a longer timeout. Both
   would mask the symptom before its cause is known, and a masked symptom in
   the component that decides whether the sky is being watched is worse than a
   visible one.

**Addendum, 2026-08-21, and it reverses one closure above.** Step 1 shipped at
0.30.0.0 (T55). Step 2 ran today, both probes in one window so that a
difference between them could not be a difference between hours:

| Probe, 09:15-09:28 UTC | Result |
| --- | --- |
| 600 ICMP packets to the channel's address | **0% loss**, rtt 22.8 ±0.3 ms - at 99.8% power against a 1% rate |
| 600 TCP requests, one per second, same window | **64 failed, 10.7%** |
| The collector, 33 s cadence, same window | **0 refusals in 34 polls** |

Generic packet loss on the IPv6 path is **closed**, at the power this entry
asked for. What remains selects on protocol and on request rate: the probe at
1 s bled and the collector at 33 s did not, through the same window to the
same address. That is the shape of a limiter, and **the rate-limiting closure
above - ten requests in fifty seconds, all 200 - was wrong**: an n=10 probe
has no power against a limiter that meters a longer window, and it was read as
a closure anyway. Reopened. Which side imposes the limit is `[unknown]`; a
window-length estimate needs the same probe at production cadence, which is
hours rather than minutes and is the next step here.

**Step 4 was taken before steps 2 and 3, and this entry said not to.** The
retry shipped at 0.36.0.0 with the cause unknown, and the warning about
masking came true in a stronger form: F110 did not mask the symptom, it
erased the line that reported it. The order survives this entry as its
lesson, not as its sequence.

**Raised to tier 1** because this is no longer a politeness question about a
future daemon. A collector that misses roughly one poll in eight is the
instrument's own blindness, measured, in production, on the artefact that is
about to become publicly reachable.

*Original entry below.*

**Where this came from.** Re-collecting the corpus after F68 meant 3,000 requests
in one burst, which raised the question of what rate the source tolerates. It
went through at 1.0 s once and 1.5 s once [measured, n=2], and neither
observation says anything about the daemon's profile: a few hundred requests a
day, indefinitely, from one address. Carrying a burst result over to continuous
operation would be an inference with no measurement under it.

**The goal is not to find the limit.** It is to check that the requirement sits
below it. The requirement is two minutes, from the window arithmetic: 20 messages
a page, and at an assumed 120 messages/hour under a massed strike the page is a
10-minute window, so two minutes keeps a factor of five. There is no reason to
probe faster than the requirement; probing for a ceiling is looking for a block.

**Instrumentation before escalation.** Every request logs status, response size,
message count, id bounds and response time. A week of that is the baseline
without which degradation cannot be recognised.

**Ladder:** 5 minutes for 72 hours, then 2 minutes for 72 hours. No lower.

**Stop conditions, any of which ends the escalation and returns to 5 minutes for
a week:** a 429, 403 or 503; a page with fewer than 20 messages not explained by
genuine channel silence; a step change in response time; any gap in id
contiguity. The last one matters most, because the dangerous failure has no
error code: a block is visible, a truncated 200 looks like an ordinary page.

**Worth checking first, because it may remove the problem instead of measuring
it:** whether the preview serves `ETag` or `Last-Modified`. A conditional
request ending in 304 costs a fraction of a full response, which is the only
lever that improves freshness and politeness at once.

**The measurement is tied to the address it was taken from (D-018).** Both
successful backfill runs went out over a residential connection, and data-centre
ranges are treated differently by most anti-bot layers. Moving the collector to a
cloud host invalidates them: the ladder restarts from five minutes on the new
address rather than continuing.

**Acceptance:** a daily request budget recorded in `docs/MANUAL.md`, a request
counter in the run log, and the ladder's outcome recorded as a measurement with
its date **and the address class it was taken from** - including if the outcome
is "two minutes caused degradation", in which case the requirement and the
window arithmetic come back to the table rather than the interval quietly
moving.


## T40. How late is the channel, measured
Status: `done` at 0.54.3.0, row written from a reading on `vm-mavo` [tier 1]

**Both structural blockers are discharged at 0.54.0.0 and what remains is one
command on the host.** This entry said "waiting on T66"; T66 closed at
0.41.0.0, nine releases before anybody re-read the sentence it was blocking.
Underneath it was D-038 applied to one instance rather than to its class:
`tools/latency.py` read the event store from a directory the wheel does not
ship, so it could not run on the only machine that holds a store. T84 moved it
into the package. **The first run against a real store then found two defects
that would have gone straight into the row**: the instrument read a table
`mavo/store.py` has never created and skipped the kind stream in silence
(F154, measured: nine observations where there were eighteen), and it pooled
the channel era and the API era into one median (F155). Both are repaired
here. *Off S9 at 0.54.0.0 under D-051, which withdraws this clause from the
sprint rather than declaring it met.*

**Read 2026-09-10 and written into `docs/CHANNEL.md` 8a.** Over 26.53 days and
19,475 observations the channel's post-to-receipt lag has a median of **18.7 s**
and a p90 of **34.7 s** `[measured]`. The **median** upstream delay is
therefore **at most 18.7 s** `[measured]`, since our wait adds a non-negative
amount to every lag - a bound on the median and on nothing else, the tail
included; subtracting half an interval gives an estimate of **2.2 s**
`[wniosek]`, which is exact only if the upstream delay is constant and our wait
is uniform, and neither is measured (F161).

**What this does and does not settle.** Every latency argument about *the
channel* now has a measured term under it. The primary source since D-040 is
the API, and its latency is still unmeasured - the same paragraph of
`docs/CHANNEL.md` that carries this row says why - so a claim about how late
the picture is remains unsupported for the feed the picture actually comes
from. The first version of this entry said every latency argument now rests on
a measured term, which the document it points at contradicts two sections
down.

Three caveats travel with the row and are written beside it rather than here:
the maximum of 179,591.7 s is sixteen rows sharing one `ts_ingest` and is not a
latency (without them the max is 3,179.6 s and the median does not move); the
window opens before D-027, so the first day and a half was collected at ~141 s;
and there is no row for the API, because `ts_source` there is an alert's
declared start and a four-month-old standing alarm is inheritance rather than
detection, with nothing in the store separating the two.

**The command that produced it.** `mavo latency --store /var/lib/mavo/events
--interval-s 33 --source telegram`. That command exited
2 until 0.54.2.0, because `--source` reached the instrument's parser and not
the subcommand's (**F157**), so anyone who tried it between the two releases
was told `unrecognized arguments`. The store holds the channel era from
2026-08-11 to the silence of 2026-08-29, past the seven days the instrument
insists on, so this is closed history rather than a wait - but *continuous* is
not a claim this entry can make, since three stretches of an hour or more sit
in the store with nothing in them and only one is provably an outage.

**Caveat that must reach section 8a with the number.** The distribution's
window opens 2026-08-11 17:25 and D-027's thirty seconds is true only from
**2026-08-13 08:59:43**, the drop-in's own mtime; before it the timer fired
every ~141 s (measured: 153 starts in six hours against 655 after). The first
day and a half of the distribution was taken by an instrument polling four
times slower than the one described, so the median is a mixture of two
configurations. The direction is safe - a slower poll only inflates our share
of the wait, so the upstream bound stays a bound - but the figure is not what
its label says until the row says this.

**What is done.** `tools/latency.py` reads the store and reports the
distribution: median, p90, p99, max, the count, the window in days, negative
lags separately, and the poll interval beside them. It refuses a window shorter
than seven days without `--allow-short`, and it reports an upper bound on the
upstream rather than a channel latency, because the lag it measures contains
our own interval. Eleven regressions.

**What remains, and it is a host and a week, not an afternoon of typing.** Run
it against the live store once the collector has a week of continuous
operation, and paste the row into `docs/CHANNEL.md` section 8a with the
collection dates. The acceptance below is unchanged.

**Where this came from.** The observation that during a strike the unit that
matters is seconds, not minutes. That is correct, and it reframes the polling
question rather than answering it: poll-interval latency is only worth arguing
about relative to the latency already spent upstream, which nobody has measured.
`docs/METHODOLOGY.md` lists the channel's latency relative to the APIs as
unknown, and the 30 July episode ran **six minutes** from detection at 03:40 to
loss of radar contact at 03:46 `[reported]` without anyone knowing where in
those six minutes the channel speaks. The figure was thirteen in this entry
until 2026-08-10 and was unsourced; six is less room, which makes the
measurement more worth doing rather than less.

**What to measure.** For every message: the post's own timestamp against the
moment it was received. A week gives a distribution rather than an anecdote.
This is cheap, needs no new interface, and can run beside the existing reader.

**Why it gates the rest.** If the upstream costs two minutes, then fighting for
our sixty seconds is optimising a small term beside a large one, and the
honest report says so. If the upstream is seconds, the transport choice in T41
becomes the dominant term and is worth a sprint.

**Acceptance:** median, p90 and max of post-timestamp to receipt, over at least
a week, recorded in `docs/CHANNEL.md` with the collection dates and the
interval used.


## T41. Prototype the push interface, and compare it against polling
Status: `ready`, after T40 [tier 3]

**Where this came from.** Same place as T40. Polling is the wrong instrument for
seconds however fast it runs: at a two-minute interval the mechanism itself adds
60 s on average and 120 s at worst, and the only way to shrink that is more
requests at a surface that was never meant for them.

**What changes with MTProto.** A listening client should receive a post within
seconds of publication over one long-lived connection [inference from the
protocol's design, unmeasured on this channel - measuring it is this task's
acceptance, not its premise]: no interval, no request budget, no question about
tolerated rate. T39 stops being a measurement and becomes moot. Whether a
listener is *the earliest* publicly reachable point depends on the channel
actually being the upstream of both APIs, which D-010 deliberately does not
claim - it records the three surfaces as correlated and labels the upstream
topology an inference (METHODOLOGY, provenance table). What holds either way:
no publicly reachable point is known to be earlier, and this prototype cannot
settle that ranking, only its own receipt times.

**What it costs, stated up front.** MTProto needs an account and an `api_id`, so
an identity linked to the operator enters the threat model and a secret enters
`docs/DEPLOYMENT.md`, where there is none today. The failure mode changes shape
too: a dropped connection is not an absence of events but blindness, and it must
render as UNKNOWN behind a local timeout rather than as quiet.

**Acceptance:** a listener running beside the existing reader over the same
window, with both streams stored; a comparison of receipt times per post id; and
a decision recorded either way about whether polling stays as the fallback path.
The comparison is the deliverable, not the listener.


## T8a. Is there any ingestible Polish source, measured against FEED-SPEC
Status: `ready` (own action, no permission needed) [tier 2]

**This replaces T8, and why it was replaced is F95.** The old entry justified
itself with "sprint 6 assumes a Polish feed exists to switch to". Sprint 6
closed long ago; `shipped_sprints` reaches 9. The task outlived its reason and
kept the reason, and its acceptance clause still asked "what that does to
sprint 6", which is a question with no addressee. It also carried
`blocked-external (access)`, which was wrong: nothing here needs anyone's
permission, and labelling an unstarted measurement as externally blocked is how
it stayed unstarted for six sprints.

**What is actually being asked.** Not "does a Polish channel exist" - RCB
messages and sirens exist and reach millions. The question is whether any
Polish source can be *consumed*, and `docs/FEED-SPEC.md` section 3 already
defines what that means. The old acceptance said "one working read", which does
not say a read of what, with what geography, at what latency. That looseness is
why a positive result would have been unfalsifiable.

**Measured against the five properties, one row each, verdict per source.**
The candidates, with what the project currently believes and its provenance:

| Source | Believed | Provenance |
| --- | --- | --- |
| RCB alert (SMS) | free text to a phone, no stream | `[reported]`, FEED-SPEC section 2 |
| RCB's public web and social postings | unexamined | **nothing** - this is the gap |
| RSO list pages, XML and JSON | public, no token; category and issuer absent from the record; the scope named "all" incomplete | `[measured 2026-08-22]`, FEED-SPEC section 2 and 4a (fifteen, seventeen) |
| RSO CAP resource | behind a token, per the publisher's integration page; nothing else read | `[measured]` on the token, FEED-SPEC section 2; the resource itself unread |
| NOTAM | machine readable | `[assumption, unmeasured]` - the old T8 asserted this flatly and nothing measured it |

**The rows with no provenance at all are the work.** NOTAM was asserted
machine-readable in a one-line task nobody revisited; RCB's public postings
were never looked at, which is the odd part, because scraping a public web
preview is exactly the technique that produced this project's entire Ukrainian
corpus. The RSO row sat at `[assumption, unmeasured]` here for thirteen days
after the stream was measured and written up in FEED-SPEC, which is F142's
shape in the backlog: the repair reached the specification and not the task
the specification argues from. Re-read at 0.51.1.1.

**What a read under a token would make possible.** The first acceptance
bullet below - one real read, committed as a fixture - would become a read of
CAP, and the second is answerable in the same read: `geocode` either carries
a TERYT code or it does not. Neither read is made. The task stays open on
that, and the CAP half is `blocked-external` on the token while the
list-page half is not.

**Acceptance, and it closes in either direction.** For each candidate, a row in
a written finding stating its verdict on each of FEED-SPEC's five properties -
public and unauthenticated, areas by register code, transitions in both
directions with timestamps, versioned schema, heartbeat - with the evidence
that produced the verdict. Plus, for any source that scores at all:

- **one real read**, committed as a fixture, with the raw response kept
- **an area resolved to a TERYT code**, or an explicit statement that only
  prose is available and what a name matcher would cost, which is F23's
  failure mode arriving on the Polish side
- **latency against something independent**, using T40's method: the source's
  own timestamp against the moment of receipt, over a week, reported as a
  distribution rather than a best case. A single sample is an anecdote
- **the absence of a heartbeat stated explicitly** where there is none, because
  a source that goes quiet indistinguishably from a quiet sky is the failure
  this project refuses everywhere

**A negative result closes this task and is worth as much as a positive one.**
"No Polish source satisfies more than one of the five, and here is the evidence
per source" is a publishable finding, it is the empirical backing FEED-SPEC
currently argues without, and it is the strongest possible answer to anyone
who says the specification is asking for something already available.

**What this task must not do.** It must not decide whether Poland enters the
product. That is T8b, it depends on T6, and mixing the two is what let the
original entry sit in tier 3 looking like a research errand.

## T8b. Does Poland enter the product's scope
Status: `decision`, blocked by T8a and T6 [tier 2]

Separated from T8a on 2026-08-11 because one entry was carrying a measurement
and a product decision, and the measurement was hostage to the decision nobody
was making.

**The decision.** Whether MAVO reports the Polish side as well as the Ukrainian
one. Today it does not: D-015 fixes the thesis on reporting the picture across
the border, `docs/MVP.md` places no Polish areas in any sprint, and the site's
geometry asset carries 25 Ukrainian oblasts and no Polish voivodeship.

**What makes this a decision rather than a backlog item.**

- **It changes what the product is to a reader.** A page showing western
  Ukrainian oblasts and a distance to the border is a situational instrument
  for someone in Poland. A page showing Polish alerts is a warning service for
  the country the reader is standing in, and the bar it will be held to is not
  the same bar.
- **T6 stops being a formality.** Republishing state-issued Polish alerts under
  a private brand is the exact case where "this is not a state service" has to
  be more than a line in a header. Nothing here should ship before T6 has an
  answer, and T6 has no date.
- **It doubles the source surface** for a project whose single greatest stated
  weakness is depending on one source.

**Acceptance:** an entry in `docs/DECISIONS.md` stating whether Poland is in
scope, with the reopen condition, and - if yes - the corresponding sprint
entries in `docs/MVP.md` and a geometry decision for the site. If no, the same
entry records why, so the question stops being reopened by enthusiasm.

**Not blocked on anything external.** Both blockers are the project's own.

## T9. Keep the coverage floor a ratchet
Status: `done` at 0.39.1.0 [tier 3]
The floor is set at 95, three points below the 98.3 measured in sprint 2. It
rises when a sprint genuinely raises coverage and never as a target, because a
target invites tests written for the number.
**Acceptance:** any commit that raises measured coverage by more than five points
raises the floor in the same commit.

**Closed at 0.39.1.0.** The acceptance was a rule, and a rule with nobody to
enforce it is a preference, so it is enforced instead of restated.
`check_the_coverage_floor_stays_a_ratchet` in `tools/docs_audit.py` fails when
`coverage_percent` runs more than five points above `coverage_floor_percent`.
Only that direction: a floor *above* the measurement is `--cov-fail-under`'s
business and catching it here would turn a ratchet into a target, which the
entry warned against and a regression now asserts. Today: 96.43 against 95.


## T10. Find a history source deep enough to calibrate on
Status: `blocked-external` (access) [tier 3]
Neither Ukrainian API carries multi-year history: alerts.in.ua exposes
`month_ago`, ukrainealarm returns the last 25 alerts per region. The real-data
backtest assumed several years and roughly a dozen positive events.
**Acceptance:** either a source covering the full period, or a written decision
in `docs/DECISIONS.md` accepting calibration on one month with the resulting
confidence intervals stated.

## T11. Ask whether anyone actually wants this
Status: `ready`, **before S10**. No longer a budget calibration (D-014); it is now the question of whether recipients exist at all, which Audience B is gated on. [tier 1], **S10**
No recipient has been identified. `docs/MVP.md` names a small trusted group and
nobody in it has been asked. Until then the alarm threshold is calibrated against
a hypothetical tolerance.
**Acceptance:** two conversations, recorded: would they want this, and at what
firing rate would they stop reading it. The second answer replaces the assumed
two per week.

## T12. Detect changes to the ukrainealarm offer contract
Status: `ready` [tier 2]
The contract changes unilaterally by being reposted, with no notification
obligation. The only defence is our own check.
**Acceptance:** the collector hashes `contract.pdf` on each run and logs a change.

**Not `tools/contract_check.py`, and the collision is one word.** That tool is
in the gate and exercises the `state.json` schema this repository owns under
D-020. This task is about the ukrainealarm *offer*, a PDF on somebody else's
server. Different artefact, different upstream, different failure. Written down
because an entry that can be closed against the wrong evidence will be, once.

## T13. Record the revocability of both Ukrainian feeds
Status: `done` (0.3.2.0) [tier 3]
**Acceptance met:** MT9 and MT10 in `docs/THREAT-MODEL.md`, D-010 in
`docs/DECISIONS.md` with the conditions that would reopen the dependency
question. Found open during the 0.3.2.0 audit because MT9 cited D-010 before it
existed (F33).

## T14. Second signal type for the drone regime
Status: `deferred` (D-015). Was a prerequisite for a drone alarm tier. Under a reporting thesis ADS-B is enrichment: valuable, not blocking, and outside the five sprints to beta. [tier 3]
Promoted from enrichment to prerequisite by the sprint 3 finding. Alert state
alone cannot discriminate within drone nights, so the drone tier stays silent
until another channel exists.
**Acceptance:** ADS-B activity over eastern Poland ingested as a `ThreatSource`,
and a drone-regime rule that clears its allocated share on the adversarial
history without lowering the recall floor.

## T15. Raion and hromada gazetteer
Status: **largely met at 0.10.0.0**, by a route nobody planned. The channel tags 99.34% of messages with the area and unit type, so the gazetteer is a 127-row lookup rather than a vocabulary to search (`docs/CHANNEL.md`). What remains is correctness on the message the tag sits in, which is S7's hand-labelled sample. Original text: [tier 3]
Status: `ready`, **S7, core**. Promoted from support to product by D-015: a report that cannot name the rajon is a relay. Superseded in method by T31, which supplies the register this task consumes.
F24. The channel names raions and hromadas; nothing in a message identifies the
oblast. Without a mapping, the border-oblast rules that the entire thesis rests
on have no input.
**Acceptance:** every area name appearing in a week of channel content resolves
to an oblast, or is reported as unresolved. Unresolved is never silently skipped.

## T16. Means of attack as its own message class
Status: `done` (sprint 9, 0.14.0.0) [tier 3]
F25. `kind` is modelled as an attribute of an alert; the channel emits it as a
separate message tied to a hromada, with its own lifetime.
**Acceptance met:** a threat-type message produces its own `KindEvent`, stored in
its own table, and `mavo/kinds.py` joins it to alerts by oblast and time window.
The regime rules are unchanged: the join happens before them, so they still read
`event.kind` and know nothing about how it got there.

*Why this was the blocker and not a tidy-up.* Measured on the twenty real
messages held as fixtures: 15 carry an alert state, 4 carry a kind marker, and
**none carry both**. Every live alert therefore had `kind = UNKNOWN`, every
regime rule tests for MISSILE or DRONE, and the regime split this project's
central finding rests on could not fire outside the fixture generator. The same
class as F65, one field over. Logged as F67.

*Open behind it, and it is a measurement rather than code:* the join is only
worth its complexity if enough alerts receive a regime. `tools/kind_coverage.py`
answers that from the corpus, which is not in the tree. Until it is run, the
six-hour `DEFAULT_KIND_TTL` is an assumption carrying a label, and whether the
regime split describes the world or only the generator is still the open
question `docs/METHODOLOGY.md` marks as speculation.


## T17. The fourth state: a partial all-clear
Status: `done` (sprint 5, 0.4.0.0) [tier 3]
**Acceptance met:** `AlertState.PARTIAL_CLEAR` exists, `classify_state` returns
it for a message carrying both an all-clear and a continuation marker, and
`test_sprint5.py` asserts it never resolves to CLEAR or to actionable. The lint
behind the README claim enumerates the enum, so a fifth state is covered on the
day it is added.
Original text:
F26. "Відбій тривоги... тривога ще триває у:" is an all-clear that says the alert
continues. `AlertState` has no member for it.
**Acceptance:** a partial all-clear is a distinct state, and a test asserts it
never resolves to CLEAR.

## T18. Detect a skipped message window
Status: `done`, **and it was recorded done for eighteen releases against an
acceptance production never reached** [tier 1]

**Re-closed at 0.42.0.0.** The 0.4.0.0 acceptance was met by
`TelegramChannelSource._last_id`, which lives on the source object.
`mavo-collect.service` is a `oneshot`, so no two polls have ever met in one
process on the host and `skipped` read `unknown` on every poll the machine has
made since deployment (**F123**). The tier was 3, on a task guarding the one
failure with no error code: the twenty-message window overrunning during a mass
alert, which is the single condition under which this whole product matters.

**What closes it now.** `feed_attempts` carries the page bounds, D-036 having
settled that the collector's record lives in the store, and `mavo collect`
seeds the cursor from `newest_page_id` before the fetch.
`test_two_collect_invocations_measure_the_window_between_them` runs `main()`
twice against two stubs and one store, and asserts the second poll reports
`skipped=5` where the first reported `unknown`. Verified red against a collect
path that does not seed.

**The cursor is the highest id observed, not the last row's**, so a refusal
between two reads does not lose the window and a short page cannot move it
backwards. Both have their own regression, and the second exists because a
retreating cursor is worse than an unknown one: it re-counts a window it has
already reported and looks like a measurement.

**Still not measurable from the store alone for the pages that predate this**,
and `tools/attempts.py` says so rather than assuming: pairs whose bounds are
missing on either side are counted as uncomparable and printed beside the
total.

*Original entry below.*
**Acceptance met:** consecutive polls compare post ids and report the skipped
count; where it cannot be measured, on a first poll or a page without ids, it is
reported as unknown rather than zero. MT12 and harness A11.
Original text:
F27. The page serves roughly the last twenty messages. During a mass alert the
channel emits more than that in a short period, and a skipped message leaves no
trace.
**Acceptance:** consecutive polls compare message ids; a gap is reported rather
than inferred from silence.

## T19. Build the real-message corpus
Status: `done` (0.5.5.0 retrieval, recorded at 0.6.0.0) [tier 3]
**Acceptance met:** post ids 260841 to 321520, 60,680 posts over 3,034 pages
spanning 118 days, contiguous with no gaps, exit code 0; id range, span and the
design/holdout boundary (D-012a) recorded in `STATUS.json`, boundary computed
before any message content was read. This entry was still `ready` while
`STATUS.json` already carried the corpus block - the file that holds rules
lagged the file that holds facts by one release, which is the drift class
docs-audit exists for, in the one file it does not read.
Original text:
Status: `ready`, **no longer time-boxed**
`mavo backfill` reaches history rather than waiting for it (0.5.0.0). The window
constraint that shaped D-011 and the sprint 5 scope decision did not exist (F44).
**Acceptance:** a contiguous corpus covering at least the last 90 days, exit code
0 from `mavo backfill`, its id range and time span recorded in `STATUS.json`, and
the design/holdout boundary computed and written down per D-012 before any
message content is read.

## T21. Measure the tolerated request rate
Status: `done` (0.5.1.0), with a named limit [tier 3]
**Acceptance met:** measured at 0.5 s and 0.2 s over 20 requests each, both clean
with no silent page truncation, recorded in `docs/METHODOLOGY.md` with
provenance. The default was **not** changed: a burst of 20 does not license a
claim about a run of 2900. What remains unmeasured is stated in the same table
rather than left as an implication.
Original text:
`--delay 1.0` is a guess made deliberately conservative because the cost of being
wrong is losing access to the only corpus this project has. A guess is not a
measurement and is labelled as neither in the code.
**Acceptance:** a short run at increasing rates with the response status
recorded, the tolerated rate written into `docs/METHODOLOGY.md` with its
provenance, and the default changed only if the measurement supports it.

## T20. OpenSky Network registration
Status: **done, 0.16.1.0.** Account created 2026-08-10, API client activated, [tier 3]
credentials stored outside the tree.

**Acceptance met [measured, 2026-08-10]:** OAuth2 client-credentials token in
276 ms, one authenticated `/states/all` read over the western box (latitude 48
to 52, longitude 22 to 27) in 275 ms, returning 10 state vectors.
`X-Rate-Limit-Remaining` moved from 4000 to 3999, so the box costs **one credit
per call** on the Standard allowance: a ceiling of one call every 21.6 s, and a
30 to 45 s poll with margin for retries. That figure is now a measurement
rather than a reading of the published credit tiers.

**The assumption this task carried was false, and the correction matters more
than the task.** T20 was recorded as gating T14 and therefore any drone-tier
alarm (D-009). ADS-B cannot see the drone tier. Shahed-type munitions and
missiles carry no transponder; ADS-B shows only what chooses to be seen, and
Ukrainian civil airspace is closed. The claim "OpenSky is a prerequisite for
the drone tier" was `[assumption, unmeasured]` from the day it was written and
is **false**. The drone tier has no source in this feed and never had one.
Recorded here rather than quietly rewritten, because a backlog that edits its
own false premises out of existence stops being evidence about how the work is
done.

**What the feed can carry instead**, in descending order of how well it is
supported: an aggregate count of transmitting military aircraft (D-019,
reported and never scored); a correlation between ISR or tanker presence over
south-eastern Poland and alert nights on the Ukrainian side [hypothesis,
unmeasured, no lift computed]; and the absence of civilian traffic as a lagging
confirmation. None of the three is a drone-tier signal.

**Follow-on, open:** sampler run over at least three nights, one with a
western-Ukraine alert, per D-019's preconditions. The 10 August snapshot showed
all 10 vectors west of longitude 23.5, that is on the Polish side, with nothing
over the Ukrainian half of the box - one snapshot, and therefore an observation
rather than a base rate.


## T22. Fail the build when a document cites an identifier the package lacks
Status: `done` at 0.54.1.0 [tier 2]
F55: `docs/COMPUTATION.md` cited a constant that does not exist, in the document
whose subject is that figures come from measurement. The audits check cited test
names and pinned counts; nothing checked the rest of the backticked identifiers.

**Acceptance met.** `check_cited_identifiers_exist` in `tools/docs_audit.py`
reads three shapes out of `docs/*.md` and the README - a call written `name()`,
a module-qualified `mavo.x.y`, and a constant in capitals carrying an
underscore - and resolves each against every name bound anywhere under `mavo/`,
`tools/` and `tests/`, read from the syntax tree. Verified red on scratch copies
citing a fabricated call, a fabricated constant and a fabricated module path.

**The narrowness is the design, and the figures below were measured at
0.54.2.0 after the first draft of this paragraph asserted two of them from
memory (F158).** A pattern wide enough to cover every backticked token would
have to swallow shell, paths, JSON keys, unit names and SQL, and would produce
an allow-list longer than the check. Across **20** documents - 19 under `docs/`
plus the README - the first working draft of the check flagged **nine** names.
Three were defects in the checker and were repaired instead of listed: two
Python builtins, and one name bound by an `import ... as` alias, which binds a
name without defining one. The remaining **six** are in `CITED_BUT_NOT_OURS`,
each with its reason, and a test fails on an
entry whose reason is missing or perfunctory - an allow-list is where a check
goes to die, so the list is policed by the same gate as the tree.

**One of the six is F55's own constant.** `MAX_ALARMS_PER_WEEK` is cited by
`docs/COMPUTATION.md` and by the defect entry as a name that was removed. A
register of defects that could not name what is gone would be a register of
the present only, which is the opposite of its job.


## T23. Attach the observability sink, which existed and was not connected
Status: `done` (0.32.7.0) [tier 1]

The sink and the reader shipped at 0.23.0.0; five of the seven criteria in
`docs/OBSERVABILITY.md` section 9 were met and living in `tests/test_obs.py`.
What was missing was a caller.

**Measured 2026-08-17 (F103):** `mavo.obs.from_environment` had no caller
anywhere in the package, `mavo/report.py` used `RunLog` only as the type of an
optional parameter nothing passed, and the production unit set
`MAVO_LOG_FILE=/var/lib/mavo/run.jsonl` against a file that had never existed.

**The repair was one argument**, and the belief that it needed a new unit was
itself wrong (**F104**): `mavo report --watch --json` is the loop, it runs as
`mavo-report.service`, and `publish()` had accepted a `log` for nine releases.

**What the tests found, which the wiring alone would not have.** The only
`log.line` in the loop was `publish.interval`, written before sleeping, so a
cycle that did not sleep - the last of every run, and every run ending on a
write failure - left no trace. **The record of the loop was a record of its
pauses.** A `publish.cycle` line now carries feed state, `as_of`, western
count and event count, and `skipped` is absent rather than zero because this
loop reads a store and has no window to have missed.

**Acceptance met:**
1. A live path constructs the sink, announced on stdout as `run-log=<path>` so
   a variable that did not take is visible in one line rather than three days
   later.
2. **A test that fails when nothing writes.** Its first version asserted only
   that the file was non-empty and passed against a tree with the wiring
   removed, because `RunLog.__init__` writes its own retention line: a test of
   the constructor wearing the name of a test of the loop. It asserts on
   `publish.cycle` records now, and both it and the per-cycle count are
   verified red against the unwired tree.
3. The two remaining criteria in `docs/OBSERVABILITY.md` section 9 need the
   notifier (S10) and a live view respectively, and stay named there rather
   than rounded up.
4. `MAVO_LOG_FILE` moves from `mavo-collect.service` to `mavo-report.service`
   on the host, which is a deployment step recorded in `docs/DEPLOYMENT.md`,
   not a change in this repository.

## T24. Keep the run log out of the holdout
Status: `done` (0.23.0.0, recorded 0.32.7.0) [tier 2]

The design and holdout split was frozen before any message content was read
(D-012a). A run log echoing message bodies spends that split without anyone
deciding to spend it.

**Acceptance met, and it was met four months of releases before this entry was
updated.** `tests/test_obs.py::test_the_sink_carries_no_message_text_by_default`
runs a hostile fixture whose every message body carries a recognisable token and
asserts the token appears nowhere in the sink, with `bodies_not_logged` present
so the redaction is visible rather than silent.
`test_enabling_bodies_leaves_a_mark_in_the_record_it_weakened` holds the other
half: the debug switch writes `sink.bodies_enabled` into the record it weakens,
so a later reader can tell that the file may contain holdout content. Both carry
named mutations.

**Closed on reading the suite rather than on new work**, which is the same
pattern as T27 and belongs to the same finding: the backlog understated
completion and nothing ever prompts anyone to look for good news. See the drift
section in `docs/METHODOLOGY.md`.

## T25. Decide where the daemon lives
Status: `done` (D-031, 0.32.7.0) [tier 2]

**Answered by deploying it on 2026-08-11 and recorded on 2026-08-17.** The
collector runs on `vm-mavo` in `europe-central2-a` as a `oneshot` unit under a
systemd timer, not as a daemon. `docs/MOBILE.md`'s always-on host is a Linux VM
and the supervision mechanism is systemd's.

**Acceptance met:** D-031 names the host and the mechanism and states its
reopen condition. It also records the consequence T25 could not have known:
there is no process holding state between polls, so **M0 is a new unit rather
than a flag on this one**, which changes how T23 must be read.

**Six days as a `decision` after the decision was made.** An unrecorded
decision cannot be reopened, because nobody can say what it was.

## T26. Reproduce the pid-namespace hole in DirectoryLock, then fix it
Status: `done` at 0.54.4.0, reproduced then fixed [tier 3]
`DirectoryLock._alive` calls `os.kill(pid, 0)`. Pids are per namespace, so two
containers on one data volume can both hold the lock while each believes it owns
it, disabling the control that keeps the request rate against the upstream from
doubling. Reasoned from the code, not observed (`docs/DEPLOYMENT.md` section 9).
**Acceptance:** two containers on one mounted volume, both attempting the lock,
with the outcome recorded either way. If it reproduces: a host identifier beside
the pid or `flock` on a descriptor, a regression verified red against the
current implementation, and a threat-model row. If it does not reproduce, the
negative result is recorded in `docs/METHODOLOGY.md` and this entry closes.

**It reproduced.** Holder at pid 483 in the host namespace, challenger under
`unshare --pid --fork` on the same directory, `os.kill` finding nothing,
challenger taking the lock `[measured 2026-09-10]`. All three acceptance items
follow: exclusion is now `flock` on a descriptor against the inode, MT15 is the
threat-model row it earned by being observed rather than reasoned about, and
`tests/test_t26_directory_lock.py` carries five regressions - **F160**.

**The load-bearing regression needs no containers.** The defect was never
really about namespaces: it was that liveness of a self-reported number was the
whole exclusion. `test_a_dead_pid_in_the_file_does_not_release_a_held_lock`
holds a live lock, overwrites the file with a dead pid, and requires the
refusal to stand - red against every implementation before this one, and
portable to a laptop where `unshare` does not exist. The literal namespace
reproduction is kept beside it and skips where it cannot run, which is why it
is not the one the gate leans on.

## T27. Jitter the poll interval from the first commit of M0
Status: `done` (deployed 2026-08-11, recorded 0.32.7.0) [tier 2]

`RandomizedDelaySec=5` is in `/etc/systemd/system/mavo-collect.timer.d/interval.conf`
alongside `OnUnitActiveSec=30` and `AccuracySec=1s`, and has been since the
collector was first enabled.

**Closed six days late, and the lateness is the point.** The entry read `ready`
while the thing it asks for was running in production, because the work arrived
through a deployment rather than a release and nothing here connects the two.
See **F102** and the drift section in `docs/METHODOLOGY.md`.

**Acceptance met, measured:** the interval distribution over 24 hours is
n=2619, p50 33.00 s, max 36.06 s against a theoretical ceiling of 36 s. Jitter
is present in the spread and bounded by the configuration.

## T28. The crossing event list, dated and sourced
Status: `deferred` (D-015). Was blocking while crossings were the target [tier 3]
variable; the tool reports rather than predicts, so a scored recall against a
crossing list is no longer on the critical path. The list stays worth building
for retrospective validation of any future alarm class, and it stops holding
anything up.
`tools/threshold_sweep.py` measures what a threshold costs in alarms per week
and is silent on what it catches, because nothing in this repository knows which
nights carried a border crossing. The event list has lived in prose ("roughly a
dozen over four years") since the beginning, which is enough to reason about
sample size and not enough to score a rule.
**Acceptance:** a committed file, one row per crossing, each with a date, a
regime, and a named public source, plus an explicit statement of the coverage it
claims and the period it covers. Rows whose regime is uncertain are marked
uncertain rather than assigned, because a positive class of twelve cannot absorb
a guess. Until this exists, no threshold sweep can produce a recall and no gate
verdict on real data is possible.


## T29. Measure disengagement instead of assuming it
Status: `ready`, **S11** [tier 2]
D-014 removed the alarm budget because the number behind it was assumed. The
honest replacement is not a better guess but a measurement: mute rate,
unsubscribe rate, and time to first mute, recorded as first-class metrics beside
recall and lead time from the first week the channel exists.
**Acceptance:** the run log carries per-recipient delivery and disengagement
events, and a report states the rate at which recipients stop listening against
the frequency at which they were notified. If the rate turns out to be sharply
frequency-dependent, a rate condition returns to the gate with a measured
number attached, and D-014 is reopened on its own stated terms.


## T31. KATOTTG as a versioned file
Status: `ready`, **S7**. *Renamed 0.9.2.0: the register is КАТОТТГ, KATOTTG. The [tier 2]
earlier spelling KATOTTH followed one English transliteration and did not match
what any source publishes.*

**Candidate located and measured** [measured, 2026-08-09, by retrieving it]:
`kaminarifox/katottg-json` carries the codifier as JSON, `orderDate` 2024-01-19,
31,751 items, with categories O oblast, P raion, H hromada, M city, C village
and others. Restricted to the eight western oblasts it yields 36 raions and 484
hromadas. Names are the bare adjectival forms the channel would inflect:
`Володимирський`, `Ковельський`, `Затурцівська`.

**Blocking issue, and it is not technical: the repository declares no licence.**
No licence means all rights reserved, so it cannot be vendored into an
Apache-2.0 tree, whatever its contents. The underlying codifier is a Ukrainian
government publication and open, so the fix is to take it from the official
publication and use this repository only to cross-check the parse.
**Acceptance:** the register in the tree with its official source URL, version
and retrieval date recorded, a licence statement that survives reading, a loader
with no runtime dependency, and the hit rate from `tools/register_probe.py`
recorded as a number.
D-016. The Ukrainian state administrative register, successor to KOATUU, gives
hromada, rajon and oblast with stable codes, which is the mapping F23 showed to
be missing: the shipped table keyed on oblasts while the channel emits the
smaller units.
**Acceptance:** the register in the repository as data with its source, version
and retrieval date recorded, a loader with no runtime dependency, and a measured
hit rate of the register's names against the design window, reported as a number
rather than an impression. A hit rate below what the channel actually emits is a
finding about the register and is recorded as one.

## T32. Distance from each area to the Polish border, precomputed
Status: `done with a stated deviation` (0.13.0.0) [tier 3]
D-016. Distance is the field that turns an alert into a report a person can use,
and it must be a stored column rather than a runtime call: no API key in the
warning path, no rate limit where latency is the product, and no third party
learning which rajons a Polish user asks about at three in the morning.

*Delivered 0.13.0.0.* `data/reference/border_km.csv`, 127 of 127 areas, generated
by `tools/border_distance.py` from the KATOTTG-to-OSM register join published by
`ua-geo` and a vendored extract of the Polish outline. Method, both source
checksums and the geometry version are in the file header. Four hand-verified
spot checks run in the generator and again in the suite.

**The deviation:** the criterion asked for one scalar and this is an interval.
The scalar is unavailable and would be wrong where it matters most: a centre
point puts Самбірський район 14.2 km from a border it actually touches. The
interval bounds the true nearest-edge distance using a disc of equal area, and
`AreaRef.border_interval` renders `0-46 km`. Permitted under the rule that a
criterion may move only when the replacement is harder than the original.

**What would close it properly:** polygons keyed by KATOTTG. Neither
geoBoundaries (git-lfs, objects served off-domain) nor Overpass is reachable
from the environment this was built in. With polygons, the same tool computes a
true minimum by swapping the point for a vertex list, and the interval collapses
to the scalar the criterion asked for.


## T33. Alias table between the channel and the register
Status: `ready`, **S7** [tier 2]
The channel tags `#ВолодимирВолинський_район`; the register lists
`Володимирський` after a renaming. Found by accident while joining, which means
nothing has systematically compared the two vocabularies and there may be more.
The general shape of the problem: the register and the channel evolve
independently, and either can change a name first (`docs/CHANNEL.md`).
*Update 0.11.0.0:* the one ambiguous tag is resolved. `Покровська_територіальна_громада`
matched four hromadas by name; in the corpus it appears beside
`Нікопольський район` and `Дніпропетровська область`, which identifies the
Pokrovska hromada of Dnipropetrovsk oblast. Context settles what a name cannot,
and the map can go to 127 of 127 once the row is written with that reason.

**Acceptance:** every one of the 127 tags either resolves directly or carries an
alias with the reason recorded, plus a check that fails when a tag appears in the
corpus that the map does not know. A new tag is a finding, not a fallback.

## T34. What is in the 0.66% of messages without a tag
Status: `ready`, **S7** [tier 1]
321 of 48,540 design-window messages carry no `#Name_unit` tag and nothing says
what they are. They may be administrative posts, or they may be exactly the
messages that matter.
**Acceptance:** a hand-read sample of them, classified, with the finding
recorded either way. If any are alerting messages, the tag parse needs a
documented fallback and the 99.34% figure needs a caveat beside it wherever it
appears.


## T35. Turn the negative result into a measurement
Status: `ready` [tier 2]
The design window's four western-wide alert nights show no reported Polish
airspace violation, but the source is press coverage, and a single drone downed
without debris may never reach national media. Absence of evidence, not evidence
of absence, and the log says so.
**Acceptance:** the operational command's own published posts for 2026-04-29,
2026-05-28, 2026-05-29 and 2026-06-20 read and recorded, with the finding
entered either way. A confirmed quiet night on all four is a measurement; a
missed incursion on any of them is a more interesting one.


## T36. The hand-labelled sample, retargeted
Status: `blocked-external` (the population has not appeared), **S12** [tier 1]

*Retyped and moved at 0.32.9.0.* This was carried as an engineering blocker on
S8 and it is not one. `docs/MVP.md` types its blockers and says access and
decision blockers do not shrink when code is written; **this one shrinks for
nobody.** The sample the product needs is drawn from western areas under
alert, roughly 3.5% of what the channel carries, and it cannot be drawn from a
population that has not appeared. The instrument is built and waiting. See the
western asterisk in `docs/MVP.md` section 7.

The sprint closed on an exhaustive
consistency check instead (`docs/METHODOLOGY.md`, sprint 7 closed): 38,520 of
38,521 comparable messages agree between tag and prose, 99.997%. What that check
cannot see is the 9,701 messages carrying a tag and no prose area, 20% of the
corpus, and the hand sample is now the only instrument for those.
**Acceptance:** at least 50 messages drawn from the tags-without-prose
population alone, read by hand, with the error rate and its interval recorded.
Sampling from the population where an exhaustive check already exists would
measure the same thing twice and worse.
Original text:
Sprint 7 measured that the channel tags 99.34% of messages and that 126 of 127
tags resolve to a register code. Neither says the tag on a message describes the
area that message is about. No automated probe can assert that, which is why the
criterion was written as a hand-labelled sample before the sprint began.
**The instrument exists** (`tools/label_sample.py`, 0.10.3.0): `draw` writes a
seeded, fingerprinted sample in two strata, `score` reads it back and reports the
error rate with a Wilson interval and refuses a partially filled file. What
remains is the reading, which is a person and cannot be delegated to a probe.

**Sharpened again at 0.21.3.0, and the instrument would not have met the
acceptance before this.** `draw` sampled proportionally from everything that
resolved. The west is 3.5% of tag occurrences, so a fifty-row draw contained
**one or two western messages** on average, and the acceptance asks for a
figure about the areas near the border. A sample can be the right size, drawn
with a recorded seed and a fingerprint, and still answer a question nobody
asked.

`draw` now uses three strata: `western`, `front_line`, `unknown_tag`. Half of
the resolved rows are western by construction, and when the corpus holds fewer
western messages than asked for, it says so rather than quietly returning a
short stratum.

**The consequence is stated in both directions, because oversampling buys one
thing and costs another.** The resulting rate is about the areas this product
reports on, which is what S8 asks. It is **not** an error rate for the
channel's traffic, and `score` prints no combined figure: pooling an
oversampled stratum with a proportional one produces an average over weights
the sampler chose, which is neither number.

A file drawn before this change is refused by `score` rather than read, because
its `resolved` stratum is a mixture nobody chose.

**Verified end to end on a synthetic corpus** (draw, fill, score) before being
handed over, so the first real run is a measurement rather than a debugging
session.

**Sharpened at 0.20.0.0, after the instrument grew and a first sample was
taken.** `tools/label_sample.py` now draws three verdict columns, `area_ok`,
`kind_ok` and `distance_ok`, because S8 asks whether the report is right in
area, means and distance, and `score` reports a **whole-row** rate beside the
three: a reader sees one line, so a row is wrong if any of the three is.

A first sample exists and does not count: the twenty real messages in the tree,
0 errors on all three dimensions, Wilson [0%, 16.1%]. All twenty are eastern,
from twenty-six minutes of one afternoon. The intervals it judged are 700 to
1,000 km wide, where an error of tens of kilometres is invisible; the intervals
that matter reach zero at the border and none was tested.

**Acceptance, restated so it cannot be met by accident:** fifty rows from the
design window with western areas represented, all three columns filled one row
at a time, scored with the whole-row rate and its Wilson interval, and the
figure written into `docs/METHODOLOGY.md` beside the sample's fingerprint. A
redraw is allowed and visible; a redraw until the number improves is not a
measurement.

**Acceptance:** at least 50 design-window messages read by hand, each with the
resolved area recorded as correct or not, and the error rate stated as a number
with its interval, its seed and its fingerprint, recorded in
`docs/METHODOLOGY.md`.
An error rate above a few percent is a finding about the channel, not about the
map, and it is recorded either way. Until this exists S7 stays open and
`STATUS.json` does not claim otherwise in prose.


## T37. The pipeline discards areas it was told about
Status: `done` (sprint 8, and the entry stayed open until 0.54.0.0) [tier 2]
*Moved from S8 at 0.32.9.0, when S8 closed. It is a store and schema repair
rather than a report one, and holding a closed sprint open for it would have
misreported both.*
Two losses, both currently invisible, found by the sprint 7 consistency check.
A message naming several areas yields one event, because `ThreatEvent` carries
one area: 13.3% of comparable messages name two to eight. And an all-clear can
carry a continuation list, areas where the alert is *still running*: 5.2% of
comparable messages, 4,064 area mentions in the design window, none of them
recorded anywhere.
The second is the worse one. A report whose stated product is completeness is
dropping the half of the message that says *still dangerous there*.
**Acceptance met, and it was met in sprint 8.** `classify_message` returns one
mention per named area; `AreaRole.CONTINUATION` carries the continuation case
as its own event, distinguishable by a field a consumer can match on rather
than by a note in `raw_fields`; the role crosses the `state.json` contract
under D-024; `test_t37_a_continuation_list_produces_more_than_one_event`
asserts the criterion end to end through `poll`, and MT15 kills the mutation
that removes the behaviour.

**The third item - the two rows in `docs/DATA-FLOW.md` - was outstanding for at
least seventy-four releases and is closed at 0.54.0.0.** The bound is measured
from the 0.25.0.0 changelog entry, which speaks of this loss in the past tense;
no release entry records the behaviour landing at all, and the code comments
saying 0.12.0.0 and sprint 8 are comments rather than release records (F156,
F158). The ledger of what this
pipeline drops went on calling both losses *currently invisible* after both had
been closed, and this entry stayed `ready` beside it, so two hand-maintained
artefacts agreed with each other and both disagreed with the code. F156, and
the fourth instance of F118: nothing prompts anybody to look for good news.


## T42. Operating intensity of the Jasionka hub, measured from ADS-B
Status: `moved` to `mavo-adsb`, which holds the sampler, the store and the
retention. What is left here is the question, not the work [tier 2].

**Progress, 2026-08-14.** Acceptance item 1 is under way rather than done. The
sampler is deployed on `vm-mavo` as its own unit, user and store, polling once
every 60 seconds and retaining 8 days; D-028 records the cadence, the box, and
why raw state vectors are stored rather than derived landings. It is
deliberately outside this tree (`docs/DEPLOYMENT.md` section 2). Items 2, 3 and
4 are untouched and cannot start before the sampler has run its three nights,
one of them with a western-Ukraine alert.

**Not yet measured, and the arithmetic in D-028 rests on it:** whether
`x-rate-limit-remaining` is returned on this endpoint, and therefore what a
call actually costs. Until a response has been read, the credit budget is
[inference].

**What this is.** Rzeszow-Jasionka is the logistics hub through which support
for Ukraine moves. During a war, how hard that hub is working is part of the
situational picture a reader near the border is entitled to see, and it is
observable from public ADS-B: aircraft that broadcast their own position are
counted, and nothing else is. Reported alongside the alert picture, never
weighed into any assessment (D-019).

**Why it is worth measuring rather than assuming.** Nobody involved has a base
rate for it. How many military aircraft transmit over that box on an ordinary
night, how the count varies by hour, and whether it moves at all against alert
nights on the Ukrainian side are four separate unknowns, and the field cannot
be published before the first two are answered. The 10 August snapshot returned
ten vectors, all of them west of longitude 23.5 and two of them military on the
ground at Jasionka [measured, n=1], which is an observation and not a base rate.

**Semantics, load-bearing and not negotiable.** The count is a lower bound on
*transmitting* aircraft. A high number means something. A low number means
nothing: transponder silence plausibly correlates with exactly the situations a
reader would most want to know about [inference from operational practice,
unmeasured]. Any rendering that lets zero read as calm rebuilds this project's
founding defect in a new place, so the framing travels in the field itself.

**Acceptance:**
1. Sampler run over at least three nights, one of them with a western-Ukraine
   alert, raw snapshots retained outside the tree.
2. Base rate and hourly variance of the transmitting-military count, stated
   with n and the window, plus the frequency of a null response from the API.
3. A decision recorded either way on whether the count is published: it ships
   with its lower-bound framing, or it is dropped for carrying no signal.
   D-019 already names the threshold under which dropping is the answer.
4. If it ships, a `state.json` schema version bump, because adding a field
   silently is what `docs/FEED-SPEC.md` section 3 tells other people not to do.

**Out of scope, stated so it does not creep in.** No aircraft identities, no
positions, no callsigns on any public surface. No tracking of individual
airframes over time. No inference about what any specific flight is carrying.
The published artefact is one integer and its framing.

**The secondary hypothesis, kept separate.** Whether ISR or tanker presence
over south-eastern Poland correlates with alert nights on the Ukrainian side is
a different question with a different acceptance, and it has no lift computed
[hypothesis, unmeasured]. Recorded here so it is not quietly folded into the
count above, which would be one measurement carrying two claims.


## T59. Tags the channel emits that the register map does not hold
Status: `ready`, follows T16. [tier 2]

`data/reference/tag_map.csv` holds 127 rows derived from the **design window**:
48,540 messages over 99 nights. The corpus runs 61,041 messages over 118 days.
Tags first appearing outside the window are absent from the map by
construction, and `AreaTable.resolve_all` returns them in its second element,
which its own docstring calls load-bearing because a caller ignoring it has
turned a new area into silence.

**Why this is not T34.** T34 is the 321 design-window messages carrying no tag
at all. This is messages carrying a tag the map cannot resolve. Different
population, different cause, different repair. `docs/METHODOLOGY.md` filed the
artillery near-misses under T34 for five sprints, which is why this looked
covered; the correction is in that document at 0.32.0.0.

**Why it matters beyond area coverage.** `Загроза артобстрілу` over
`Покровська територіальна громада` carries a declaration marker *and* a kind
and is lost on the tag alone. Every message of that shape is a kind
declaration the join never sees, and the join currently reaches 17% of alerts.

**Acceptance:**
1. `tools/unmapped_tags.py` run over the corpus, output recorded in
   `docs/METHODOLOGY.md` with its date and message count. Shipped at 0.32.0.0;
   the run has not been made.
2. The distinction the tool prints, read rather than totalled: a pile dominated
   by singletons is typos and one-off constructions; a pile with a heavy head
   is areas the map does not hold. These call for different repairs.
3. A decision recorded either way on whether the map extends past the design
   window. **It is not a mechanical change.** A map built from the window is an
   evidence artefact and a current map is an operational one; extending it
   means 99.34% and "127 distinct labels" stop describing the same object and
   need a caveat wherever they appear, including `docs/FEED-SPEC.md`,
   `docs/CHANNEL.md`, both briefs, `STATUS.json` and `tools/brief_check.py`.
   Versioning the map with the design-window variant frozen resolves it
   cleanly and is work, not a line.
4. If the map is extended, the measured coverage figure is re-run and the old
   one is kept beside it. A coverage number that moved because its denominator
   changed is not an improvement and must not be reported as one.

**Out of scope.** Resolving anything against KATOTTG, or estimating what
coverage would become. Both need item 1's numbers first, and item 1 may say the
work is not worth taking.

## T60. Production runs older code than `main`, and nothing here says so
Status: `done` (0.32.7.0), and **the premise was false before it was closed** [tier 1]

The entry said `vm-mavo` was last installed before 0.28.1.0 and therefore ran
pre-F98 code. Read on 2026-08-17: the host carries 0.32.2.0, installed
**2026-08-14 18:13:09 UTC**, and `connect_within` is present in the installed
`mavo/transport.py`. F98 has been deployed since three days after the entry was
written, and no document here said so. That staleness is **F102**.

**Acceptance, all three, against measurement rather than assertion:**

1. *Post-F98 code on the host, verified by a symbol rather than a version
   string.* `'connect_within' in mavo/transport.py` is `True`, read through
   `/opt/mavo/venv/bin/python`, which is the interpreter `ExecStart` names. The
   first attempt at this read used the system `python3` and returned
   `ModuleNotFoundError`, which is a correct answer to the wrong question.
2. *A line in `docs/DEPLOYMENT.md` stating what is installed, with its date,
   distinct from what this repository describes.* Written, and now carrying
   `Host state measured:` with a gate check that refuses a date more than
   fourteen days behind the release.
3. *D-027's interval distribution re-read after the change.* n=2619 over 24
   hours: min 30.06, p50 33.00, p90 35.00, p99 35.01, max 36.06, against a
   configuration ceiling of 36. D-027's one-hour figure is confirmed at
   twenty-four times the scale.

**A deploy was not needed and this is measured, not assumed.** The host is
three releases behind `main` and none of 0.32.3.1, 0.32.4.0, 0.32.5.0 or
0.32.6.0 changes an executable line.

**The reopen condition stands and is now cheap to check:** any release that is
tagged and not deployed leaves this open by definition. The repair is the dated
line, which the gate holds.

## T61. S7 against T31, T33 and T34: decide, then record
Status: `decision`, **S7** [tier 2]
*Token corrected at F113.* The line declared `ready` and then said in the same
sentence that this is a decision rather than work. `tools/todo_index.py` read
the sentence and counted it `decision`, which was the right answer reached from
the wrong half of the line; the guard added with F113 reports the two halves
disagreeing rather than picking one. Nothing about the count moves: the entry
was already being counted this way.

`docs/MVP.md` closes S7 on an amended criterion. T31, T33 and T34 still carry
S7 and are open. `tools/todo_index.py` names this in
`TOLERATED_OPEN_IN_A_CLOSED_SPRINT` with a reason and a check that removes the
entry when the disagreement stops being real, so the state is visible and
cannot rot. What it is not is decided.

**The two answers, both defensible.** Either the S7 row in `docs/MVP.md` is
amended again to say the sprint closed without these three, which is what
happened; or the three are reassigned to a later sprint, which is what the
backlog implies. The first is honest about history and leaves three tasks
belonging to nothing. The second is tidier and rewrites what the sprint was.

**Acceptance:** whichever is chosen, a `docs/DECISIONS.md` entry with a reopen
condition, and the tolerance entry removed by the check that watches it. **A
third outcome - leaving it tolerated indefinitely - is the one this task
exists to prevent**, because a named tolerance that never resolves is an
exemption with better manners.

## T43. Raion centroids in the contract
Status: `ready`, follows F74. Small, and it changes what the map can say. [tier 2]

Every marker on the consumer's map is currently anchored to a whole oblast,
with an uncertainty ellipse the size of that oblast's bounding box, because
the contract carries no coordinates. Two raions under alert in one oblast
render as one marker. That is honest, and it throws away resolution this
project already has: areas resolve to KATOTTG codes, and `border_km.csv` was
computed from registered centre points, so the coordinates exist upstream of
a column that does not carry them.

**Acceptance:** a `lat`/`lon` pair per area in `data/reference/`, provenance
recorded with the source and its licence the way `border_km.csv` records the
register pin; both published in the contract when known and **absent rather
than approximated** when not; a schema bump; and a check that every published
coordinate falls inside the area it claims, verified the way the consumer
verifies its own anchors by point-in-polygon.

**What this does not license.** A finer marker is not a finer claim. The feed
still reports administrative states, not objects, and a raion-anchored marker
is "somewhere in this raion", which is why the uncertainty field must shrink
with the anchor rather than disappear.


## T44. The consumer has no `kyiv`, and seven raions draw no marker
Status: `done` (0.32.5.0, against measured evidence on both sides) [tier 2]

MAVO's register carries one `kyiv`. The consumer's geometry splits `kyiv-city`
from `kyiv-oblast`, a real administrative distinction this project does not
make. Measured against `mavo-site` 1.2.0.0 on 2026-08-10: no `kyiv` in the
geometry and no mapping anywhere in the package, so the seven Kyiv-oblast
raions in `data/reference/tag_map.csv` landed in `unplaceable` and drew
nothing.

**Where the fix belonged.** The consumer, because it is the consumer's
geometry that makes the distinction. A producer that starts emitting
`kyiv-oblast` has learned its consumer's vocabulary and taken back the
decoupling D-020 bought.

**Acceptance met, both halves, and the halves were met eleven releases apart.**
`mavo-site` carries `SLUG_ALIASES = {"kyiv": "kyiv-oblast"}` in
`src/mavosite/contract.py`, resolved in `canonical_slug`, held by a test named
`test_the_kyiv_alias_is_the_only_divergence` in that repository's contract
suite [measured against 4.27.1.1 on 2026-08-17]. The slug pair is named in
`docs/WEBAPP.md` in this release.

**Why it is here at all, and why the closure is written this way.** The entry
recording F74 originally asserted that the consumer already did this, in the
present tense, without anybody having looked. This task replaced that sentence.
The replacement then went stale for eleven of the consumer's releases while
stating **It does not** in bold, which is **F81**. A task that exists because a
claim was made without measurement does not get closed by another one. The
staleness is logged as **F100**.

## T45. Measure the kind tables again, against the same corpus
Status: **done, 2026-08-10.** Result recorded in `docs/METHODOLOGY.md` under [tier 3]
"Threat-kind coverage after the F71 repair". Coverage 0.128 to 0.196,
`join_coverage` 0.104 to 0.170, MISSILE 25 to 242, unparsed down 56%. The
near-miss review produced three findings and one avoided inversion, all in
that section. The acceptance below stands as the record of what was asked.

The repair in 0.19.3.0 is derived from four message forms quoted in F71 plus
one found while testing it. That is evidence the parser now accepts forms it
demonstrably refused, and evidence for nothing else. **How much of the corpus
it recovers is unmeasured**, and the entries carry `[assumption, unmeasured]`
until this runs.

**Acceptance:** `tools/kind_coverage.py --raw data/raw --sample 30` on the same
corpus that produced the baseline, reported beside these figures:

| Quantity | Baseline, 2026-08-10 |
| --- | --- |
| Declarations | 2,392 |
| Lifts | 993 |
| Still unparsed | 4,447 |
| MISSILE / DRONE / GLIDE_BOMB | 25 / 1,492 / 1,868 |
| Coverage at 1 h TTL | 0.128 |
| `join_coverage` at 1 h TTL | 0.104 |
| UNKNOWN after the join | 36,697 of 42,910 |

Plus two things the numbers alone will not say:

1. **The near-miss pile, reviewed by hand.** A coverage figure that rises
   because a marker became over-broad looks identical to one that rises
   because a marker became correct. `небезпека` measured zero hits and is a
   candidate for removal; `загроза` is short and its false-hit rate is the
   thing this review exists to find.
2. **Whether artillery is now a large share of declarations.** If it is, the
   reporting tier gains a category the alarm rules deliberately never see, and
   `docs/WEBAPP.md` needs a legend entry rather than a silent fifth glyph.

**What would count as failure.** Coverage rising while the hand-reviewed
sample shows the new hits are wrong. In that case the entries are reverted
rather than tuned, because a table tuned against a number it also produces is
the fitting-to-noise failure this project was founded on refusing.


## T46. Declarations phrased without a declaration word
Status: `ready`, **partial at 0.27.0.0.** The second pattern is caught by a
narrower marker than the entry proposed; the first is not started, and the
prevalence of both is still unmeasured. [tier 1]

**Shipped:** `напрямок` joins `KIND_DECLARE_MARKERS`. It catches
`КАБ напрямок Краматорськ`, which the production host counted as unparsed on
every poll for a day - two messages in every twenty-message window, roughly
seven hundred times, before anybody read the journal.

**Why not the broader claim.** This entry proposes treating a munition's name
as a declaration in its own right and warns that doing so would classify
summaries and after-action reports. `напрямок` is a word about a thing in
flight now rather than a word that appears in a retrospective count, so it is
narrower and the broad version stays refused.

**The ordering was re-checked rather than assumed**, as this entry demands:
`lifting` is evaluated first and the declare test runs only under
`not lifting`, verified by reading and by a regression that puts the new
marker inside a lift.

**Still open:** `атак` for `Атака ударних БПЛА над містом`, whose inversion
risk this entry describes and which needs the lift table re-measured first.
And the measurement for what shipped: a `kind_coverage` run before and after
on the corpus, near-misses by hand, which is T45's acceptance applied to one
more marker. Until then the entry carries [assumption, unmeasured] and says
what would replace it.

*Original entry below.*

Two patterns remain in the near-miss pile after 0.19.4.0, both measured:

1. `Атака ударних БПЛА над містом` - a declaration whose verb is `атака` in a
   form the table does not carry. Catching it means adding `атак` to
   `KIND_DECLARE_MARKERS`.
2. `КАБи 9677 на КРАМАТОРСЬК`, `каб напрямок Краматорськ` - the
   Donetsk-facing traffic announces a means with **no declaration word at
   all**. Catching it means treating the name of a munition as a declaration
   in its own right, which is a different kind of claim: it would classify any
   message mentioning a munition, including summaries and after-action
   reports.

**Read this before touching the declare table.** Adding `атак` was measured
against the corpus as an inversion risk: `Відбій атаки дронів-камікадзе`
carries `атак`, and under the pre-0.19.4.0 lift table carried no lift phrase,
so every lift of that shape would have been read as a fresh declaration. That
is why the lift table was widened first. **The lift table is widened before
the declare table, never after**, and any future extension of the declare side
re-checks that ordering rather than assuming it holds.

**Acceptance:** a third `kind_coverage` run with the 0.19.4.0 table as
baseline, the near-miss pile read by hand again, and specifically: the count
of messages classified as DECLARED whose text also contains `відбій`, which
must be zero. Item 2 is a separate decision and should not be folded into the
same run: two changes, one measurement, no attribution.


## T47. Two threat kinds the consumer cannot name
Status: `moved` to `mavo-site` at 0.54.0.0 [tier 1]
*Moved from S8 at 0.32.9.0, when S8 closed, and off S9 at 0.54.0.0 when S9
closed. Items 1 and 3 shipped here and are held by the gate; item 2 is a label
and a glyph on a page this repository does not own, and carrying it in the
producer's backlog kept a consumer task in a producer's tier 1 where nothing
could act on it - the state `moved` exists for exactly this.*

**Item 1 was met before this entry was read, and the entry did not know.**
`check_every_kind_is_documented` is in `tools/contract_check.py`, is called
from its `main`, and fails when a `ThreatKind` member is not named in
`docs/WEBAPP.md`. It has been in the gate and green. This is an instance of
**F118** - a task closed before it was closed - and it is the third in the
register, after T62 and T72. Nothing prompts anybody to look for good news.

**Item 3 shipped at 0.41.0.0.**
`test_a_glide_bomb_or_artillery_night_reaches_no_alarm_rule` builds the
hardest case rather than an easy one: active alerts in a border oblast, a
westward vector across three oblasts inside the escalation window, nothing
suppressed as implausible breadth - everything an alarm needs except the kind.
Verified red against a `r3_border_missile` with its kind test removed.
`test_the_alarm_tier_serves_exactly_two_regimes` holds the direction the first
test cannot: a third `Regime` member fails the suite on the day it is added
rather than being absorbed by an enumeration of what exists today.

**Item 2 is the consumer's and stays open**, which is why this entry does not
close. A label and a glyph for `glide_bomb` and `artillery`, or a legend
stating that they render as unknown on purpose. Neither is work this
repository can do, and the producer's half of the contract is now enforced
from here.

MAVO classifies four kinds. The consumer knows three strings and maps
everything else onto one label:

| Kind | Declarations, 2026-08-10 | What the page shows |
| --- | --- | --- |
| `drone` | 2,756 | alarm dronowy, with a glyph |
| `glide_bomb` | 2,104 | **typ nieznany**, no glyph |
| `missile` | 242 | alarm rakietowy, with a glyph |
| `artillery` | 934 | **typ nieznany**, no glyph |

So three thousand declarations, more than the missile and drone counts
together, arrive named and render as unnamed. That is not a lie, and it is the
same collapse this project refuses everywhere else: "the source said nothing"
and "the source said something this reader has no word for" are different
facts, and one label for both loses the difference. It is `AlertState.UNKNOWN`
against `PARTIAL_CLEAR`, one layer out.

**Glide bombs specifically are worth a category even though they do not reach
Poland.** They are the largest single class in the corpus, they mark which
oblast is being worked over right now, and a reader watching the western belt
learns something real from seeing that Zaporizhzhia is under KAB rather than
under drones. The alarm tier never sees them (D-015, and the regimes name
missile and drone explicitly); the reporting tier should.

**Acceptance:**
1. `docs/WEBAPP.md` carries the full list of `kind` values as part of the
   contract, and `tools/contract_check.py` fails when a member of
   `ThreatKind` is missing from it. That check is in this repository because
   the producer is where the enum lives.
2. The consumer gains a label and a glyph for each, or states in its legend
   that it renders them as unknown deliberately. Either is honest; silence is
   not.
3. No new regime. A glide-bomb or artillery declaration must remain unable to
   reach an alarm rule, and a test asserts it.

**What would reopen the third point.** Evidence that a glide bomb has ever
crossed or landed near the Polish border, which would make it a warning
question rather than a reporting one. Nothing in the corpus suggests it.


## T48. Apple critical-alerts entitlement
Status: `ready` (own action), **not started** [tier 2]

On iOS, a notification that bypasses Do Not Disturb and the ringer switch needs
the critical-alerts entitlement. Apple grants it per application, on
application. A civil-safety warning app is squarely the category the
entitlement exists for, but the decision and its timing belong to Apple
`[reported; the process is Apple-documented, the approval odds are not]`.

**Why this is tier 2 and self-service rather than blocked, corrected on
2026-08-10.** The first version of this entry called it `blocked-external` and
tier 3, on the reasoning that there is nothing to apply with because no app
exists. That reasoning was wrong.

What Apple's request requires, stated as the requirement rather than as a
status: a developer account with a Team ID, a registered bundle identifier, and
a written description of the use case. **The application does not require a
published app, or a written one.** Everything on that list is obtainable
without waiting on anybody, which is what makes this self-service rather than
externally blocked.

**And the use-case description is the part this project is unusually well
placed for.** The entitlement is granted on the strength of what the app is
for. A public repository with a test suite, a defect log, a written statement
of what the tool refuses to claim, and a working report is a stronger case
than an unbuilt idea, which is what most applications are. The material that
would go in the description already exists in `docs/BRIEF.md`.

**Why it is not tier 1.** Applying costs an afternoon and answers a question
whose answer changes the architecture, so waiting has a cost. But two things
are still true and both belong in the application: nobody receives anything
yet, and T6 has produced no written legal position. Describing a service with
no recipients is not dishonest, and it is a weaker application than the same
one made after T11.

**The reason to do it early anyway.** The lead time is entirely outside this
project's control and the answer changes the design rather than the schedule.
A refusal makes the voice-call bridge the iOS alarm path outright. Finding
that out after building around the entitlement is the expensive order.

### Progress, to be filled in as it moves

| Stage | State | Date | Note |
| --- | --- | --- | --- |
| Constraint documented | **done** | 2026-08-10 | `docs/MOBILE.md`, "The iOS constraint, named" |
| Use-case description drafted | not started | | Source material is `docs/BRIEF.md` |
| Application submitted | not started | | |
| Apple response | | | **A pending application is not progress. This row is the only one that closes the question** |

**On the "call bridge", and this needs correcting rather than planning.**
`docs/MOBILE.md` contains one clause, in parentheses, saying that until the
entitlement exists an iOS recipient's alarm path is a voice call. An earlier
version of this entry gave that clause a row in the table above and a
recommendation to exercise it early. **That was an overreach**: a passing
remark in one document was promoted to a component with a plan, which is the
drift this repository is supposed to catch.

Examined properly, the idea conflicts with three things written elsewhere:

- **Phone numbers are personal data.** This project refused Google map tiles so
  a reader's viewport never reaches a third party (D-016) and keeps client
  addresses out of the access log. Storing recipients' numbers and handing them
  to a carrier on every alarm is a different category from anything it has
  declined so far.
- **A telephony provider is an external dependency with a contract and a bill**,
  in a project whose hard rule is stdlib-only with no runtime dependencies. A
  push server can be self-hosted; a carrier cannot.
- **Automatically telephoning people at night is a larger change of class than
  a push notification**, in a system that has just decided (D-015 revision 1)
  that moving from reporting to warning needs T6 and T11 answered first.

**Nothing about the bridge is decided, and this entry does not decide it.** If
the entitlement is refused, the options are: no alarm class on iOS at all, a
non-guaranteed push that says plainly that it may be silenced, or a voice path
with the privacy and dependency costs above accepted in writing. That is a
decision for `DECISIONS.md`, taken when there is a reason to take it, not a
row in a progress table.

**Acceptance for this task, narrowed accordingly:** the entitlement granted and
one alarm delivered through Do Not Disturb on a real handset, or the refusal
recorded here with its date. **What happens after a refusal is out of scope
until it happens.**

**What would remove this task entirely.** A decision that iOS is out of scope
(`docs/MOBILE.md` already keeps it off the M1 and M2 critical path), or
recipients who all use Android, which is knowable only after T11.

## T50. An event stream in the contract, schema v3
Status: **partial at 0.25.0.0, and the remaining half is named rather than
rounded off.** Shipped and held by regressions: schema v3, the twenty-minute
window inside `state.json`, `feed.json` over twenty-four hours, both roles, all
of Ukraine, the cap and its flag, `window_start`, `counts_24h`, and
`tools/contract_check.py` reading all of it. **Not done:** the deprecation
policy for v2, and the size measurement under a mass alert rather than under a
quiet night. Both are below. [tier 1]

**The consequence of the half that is missing, and it is operational.** The v3
payload is a strict superset of v2 - every field a v2 consumer requires is
still there - but `mavo-site` 3.0.0.0 refuses any version it does not know, by
design, because a page rendering an unfamiliar payload with familiar
assumptions is worse than one that says it cannot read the file. So **0.25.0.0
must not reach production before the site release that reads v3**. Deploying
it alone turns the public page blind, correctly and unhelpfully. The two
releases go out in one window, producer first by minutes rather than by days.

**Measured since, and it changes the entry from a warning to a fact.** The
consumer shipped its v3 reader at `mavo-site` 4.0.0.0 on 2026-08-12 and
refuses v2 explicitly, which was verified by running it. The deployment window
is therefore not a precaution against something that might happen; it is a
property of two programs that exist. Producer first, by minutes, and the page
is blind in between.

**What a deprecation policy would have to say**, when it is written: how long
the producer keeps writing a v2-shaped file beside the v3 one, and what ends
that period. This project has one consumer and controls it, which is why the
absence is survivable today and why it stops being survivable the moment
anyone else reads the contract - FEED-SPEC section 3 property four is exactly
this obligation, written for somebody else's feed.

*Original entry below.*

`state.json` v2 carries the **current picture** - `areas` - and **seven-day
counts** - `recent_7d`. It carries no history. A live feed of transitions is
history, so the consumer cannot build one from what the producer publishes,
and no amount of work on the site changes that: the contract is owned by the
producer (D-020).

**What has to be decided rather than implemented, and it is the whole task.**
How long a window the contract carries. The file is fetched every two minutes
by every reader, so every event in it is paid for on every poll by everyone.
An hour of transitions is a panel that is usually empty; a week is a file that
grows without bound during a mass alert, which is exactly when the reader is on
one bar of signal. **Neither end of that trade is obviously right and the entry
must not pretend otherwise.**

**A second thing the volume makes real.** MAVO sees on the order of a dozen
transitions a day across 23 oblasts. A feed panel modelled on a dashboard that
shows hundreds of rows a month will look broken most of the night. That is
information rather than a fault - the sky is usually quiet - but a panel that
reads as "nothing is working" when it means "nothing is happening" repeats this
project's oldest failure in a new place, and the design has to refuse it
explicitly.

**Acceptance:** schema v3 carrying transitions with a timestamp, an area, a
kind and a state change; a stated window with the reasoning for its length; a
deprecation policy for v2 with a period, not an intention; `tools/contract_check.py`
extended to both versions; and a measurement of the file size under a mass
alert rather than under a quiet night, because the quiet night is not the case
that breaks it.

## T51. Geographic layers, fetched only when asked for
Status: `moved` to the consumer, 0.32.5.0 [tier 2]

Site work: the layers, the byte budget and the lazy loading all live in
`mavo-site`. The full entry travels to that repository's `docs/ROADMAP.md`; no
copy stays here. **A mirrored entry is F81's shape** - two descriptions of one
thing, one of them updated and the other going quiet - and the repository that
would do the work is the one that should carry the text.

What stays here is the one line this repository is answerable for: the producer
publishes no geometry and no layer, and D-016 governs any layer fetched from a
third party.

## T52. Polish, English and Ukrainian
Status: `moved` to the consumer, 0.32.5.0 [tier 2]

Site work: every string, the switch and the non-claim in the header are the
consumer's. The full entry, including the demographic argument for Ukrainian
being the largest audience this project can have, travels to `mavo-site`'s
`docs/ROADMAP.md`.

What stays here: this repository emits register names and slugs, not reader
text, and `tests/lint_domain.py` is what keeps it that way.

## T53. Full-width map, fullscreen, theme switch
Status: `moved` to the consumer, 0.32.5.0 [tier 3]

Site work, entirely: layout, the Fullscreen API and an override over
`prefers-color-scheme`. The acceptance that matters - the reduced-motion
refusal and the staleness rendering surviving all three, verified by the
browser harness rather than by looking at it - is a consumer gate clause and
cannot be checked from here. Travels to `mavo-site`'s `docs/ROADMAP.md`.

## T49. Two denominators for the western share, and one number quoted for both
Status: `ready` (own action), **not started** [tier 2]

The T36 draw on 2026-08-11 measured the design-window population directly:
**1,006 western messages against 41,848 front-line, so 2.35% of resolved
messages** `[measured]`. The figure this repository quotes elsewhere is 3.5%,
which comes from `docs/CHANNEL.md` and is a share of **tag occurrences**, not
of messages `[measured, different denominator]`.

Both are correct about what they count. They are not interchangeable, and the
direction of the gap is explained rather than mysterious: a western alert
routinely names several raions in one message - the draw contains one naming
seven - so the same event contributes one message and seven tag occurrences,
which lifts the occurrence share above the message share.

**Why this is a task rather than a correction.** Each sentence quoting 3.5% has
to be read to see which quantity it meant. `mavo/areas.py` says "96.5% of tag
occurrences", which is exact. Other places say "3.5% western" with no
denominator at all, and those are the ones at risk: a reader takes the nearest
available meaning, and for a sentence about traffic that is messages.
Rewriting them to 2.35% without reading them would replace one unlabelled
number with another.

**Acceptance.** Every occurrence of 3.5% or 96.5% either names its denominator
in the sentence or is replaced by the message-share figure with its own. A
`lint_domain` rule refusing a bare "3.5%" near the word "western" is the
mechanism that would keep it, and whether that rule is worth its false
positives is part of the task rather than assumed.

**Not urgent, and the reason is worth stating.** No measurement divides by
either figure; both appear in prose describing the shape of the traffic. The
cost is a reader's misunderstanding, not a wrong result. That is exactly the
class F80 came from, which is why it is logged rather than left in a session.

## T54. Observe the staleness machine crossing, once, on a real host
Status: `ready` [tier 1], **before the public link**

The page moves fresh to stale to blind on the browser's own clock, because a
server that has stopped cannot tell anyone it has stopped. **Nobody has ever
watched it happen.** The drill was started on 2026-08-11 at 18:13 and abandoned
after two minutes against a 600-second threshold; on 2026-08-12 an IAP failure
brought `observation_age_s` to 594.3 and the collector came back six seconds
short of demonstrating it by accident.

**Why this is tier 1 rather than housekeeping.** T39 measured the collector
missing roughly one poll in eight, with runs of two and a longest gap of seven
minutes. At that rate the degraded state is not hypothetical: it will be
reached, and the first person to see it should not be a stranger who was sent
the link.

**Method.** Stop three units on the producer host - `mavo-collect.timer`,
`mavo-report.service`, `mavo-push.timer` - and leave them stopped for thirty
minutes with the page open. The three matter: stopping only the collector
leaves the report loop rewriting `state.json` with a fresh `generated_at` over
an unchanging store, which is a different failure and would show the wrong
thing.

**Acceptance:** an entry in the site's `docs/DRILL-LOG.md` with the times, the
`observation_age_s` at each transition, and **what was actually seen** rather
than what was supposed to happen. Including, if it comes to that, that a
transition did not occur - which would be a defect found by the only method
that can find it.


**2026-08-29, a window offered itself and was declined, on the record.** The
channel fell silent for 9 h 33 m and the pipeline sat in `degraded` - a free
staleness exercise, at first glance. Declined because the consumer's
fresh-to-stale transition had passed hours before anyone was watching:
stopping the push mid-silence would have *extended* a state, and this drill is
about *transitions* read by a human as they happen. Deferral recorded here so
it is a decision with a reason, not the drift it would otherwise be
indistinguishable from.
## T55. The refusal does not say how long it waited
Status: **done at 0.26.0.0.** The refusal carries the elapsed seconds and the
exception class, measured in the transport with a monotonic clock and bounded
again in the command so a transport that does not time itself still produces a
duration. Four mutations verified red, including a constant elapsed figure,
which the data distinguishes because the regression asserts on two different
durations rather than on the presence of a number. [tier 1]

**What it unblocks, and what it does not.** T39's open hypothesis is packet
loss on the IPv6 path, whose signature is a stall of an order of magnitude
against a ten-second ceiling. One night of journal now separates that from a
fast rejection or a name-resolution failure by reading rather than by
argument. It does not answer the question by itself: the reading has to
happen, and that is a measurement on the host rather than work in this
repository.

*Original entry below.*

`[UNREACHABLE] <urlopen error timed out>` carries no elapsed time, so a stall
that hit the 10-second ceiling and a refusal that bounced in twenty
milliseconds are indistinguishable in the journal. Those are different
failures with different causes - a hung connection against a rejection or a
name-resolution error - and the journal cannot tell them apart.

**This is F44 in the diagnostics rather than in the schedule.** A probe whose
outcomes do not separate its hypotheses is not a probe, and eleven refusals
were logged before anyone noticed that the line answers no question.

**Acceptance:** the refusal line carries the elapsed seconds and the exception
class, a regression whose data distinguishes a fast failure from a slow one,
and a named mutation verified red. Then one night of journal, and T39's open
hypothesis is settled by reading rather than by argument.

**Deliberately not in scope:** a retry, a longer timeout, or a different poll
interval. Each would mask the symptom before its cause is known, and the
component in question is the one that decides whether the sky is being
watched.

## T56. Is there an alert feed for the Romanian border and the Baltics
Status: `ready` (own action, nobody's permission needed) [tier 3]

The Ukrainian channel this project reads is one country's civil defence
publishing in one place. **Whether anything comparable exists for the
Romanian border or for the Baltic states is unmeasured**, and the question is
worth an afternoon before it is worth an architecture.

**Why it is tier 3 rather than higher.** The product's thesis is distance to
the Polish border, and Romania and the Baltics are not on it. What they would
buy is a second observation of the same war from another angle, which is a
research question rather than a product one until the first is answered.

**What to look for, in the FEED-SPEC vocabulary** (section 3, the five
properties): a public endpoint, a stable schema, a stated update rate, a
version policy, and a failure that is distinguishable from silence. A
Telegram channel of a national service counts if it is public and
machine-readable in the same sense the Ukrainian one turned out to be.

**Named candidates to check rather than assume**: Romania's RO-ALERT and DSU
publications, and the Baltic states' national alerting arrangements, each of
which may be push-only to phones and therefore not readable at all. **A
negative result closes this task and is worth as much as a positive one**, in
which case it is recorded in `docs/FEED-SPEC.md` beside the Polish finding
rather than left as an open possibility somebody rediscovers.

**Acceptance:** each candidate measured against the five properties with the
date and the method, and the outcome written down either way.

## T57. A week of the picture: statistics a reader can open
Status: `ready`, needs T42 for its second half [tier 3]

A panel showing the last seven days: alerts per day, the split between west
and the rest, the distribution of threat kinds, and how much of the week the
collector was actually watching. That last number is the one nobody else
would publish and the one that makes the rest honest.

**The Jasionka half needs data this project does not yet have.** T42 is the
ADS-B measurement of the hub's operating intensity, and it follows T20's
OpenSky registration. A density chart of landings by hour, from military
transponder traffic, is a good rendering of it and D-019 already settled what
may be published: the aggregate, never the positions.

**A trap to avoid, and it is the reason this entry is not larger.** A
statistics panel is where a reporting instrument starts to look like an
analysis product. Counts of alerts are counts of *announcements*, not of
attacks, and a reader shown a bar chart will read attack intensity into it
unless every axis says otherwise. The panel is worth building only with the
collector's own uptime beside it.

**Acceptance:** counts computed from the contract rather than recomputed on
the consumer side, the collector's observed uptime for the same window shown
beside them, and each axis labelled with what it counts. The Jasionka chart
ships separately and only after T42.

## T58. Traffic and road conditions near the border: refused as posed
Status: `decision` recorded, no work planned [tier 3]

Requested 2026-08-12: road disruptions in the border area from Google Maps.
**Refused in that form**, and the reason is recorded so the request is not
rediscovered as an oversight.

The useful shape of that data is a live overlay, and a live overlay is either
the reader's browser talking to Google, which is exactly what the site's
D-S16 keeps refusing, or a server proxying a product whose terms do not allow
it to be redrawn on somebody else's map. Neither is a licensing detail that
could be worked around; both are the arrangement itself.

**What is available instead**, and it is a data question rather than a
privacy one: roads and railways drawn from vendored public-domain geometry,
which is T51 and carries a measured budget. Static roads answer "where would
somebody drive" and do not answer "is it blocked now", and the second question
is the one that was asked. So T51 is not a substitute, and this entry says so
rather than quietly delivering the cheaper thing.

**What would reopen it.** A public, non-tracking source of Polish road
incidents in the border voivodeships, which is the same shape of question as
T8a and would be measured the same way.

## T62. The identifier checks cannot see a suffixed identifier
Status: `done` at 0.39.1.0, closed on evidence [tier 2]

`ENTRY` in `tools/todo_index.py` is `^## (T\d+)\. (.+?)$`, so `T8a` and `T8b`
are not entries as far as this repository's tooling is concerned. Both are
open and both carry tier 2. The consequences are four, and none of them is
cosmetic:

1. The generated index does not list them, so the two counts at the top of
   this file describe fifty-eight of sixty headings.
2. `check_identifiers_are_unique`, added at 0.32.3.0 against exactly this
   class, would pass a file holding two `## T8a.` entries.
3. The tier check cannot report them as untiered, so the guarantee that an
   open task has been ordered does not cover them.
4. `check_sprint_agreement` does not see them either, so a suffixed task
   assigned to a closed sprint is invisible to the check written for that.

The same shape sits one document away: `docs/docs_audit.py` counts decisions
with `^## (D-\d+)` into a set, so `D-012a` collapses into `D-012` and the pin
holds over a file with one more heading than entries; and its citation
resolver is `\bD-\d{3}\b`, which cannot match a suffixed number at all, so a
dangling citation of `D-012a` would never be reported.

**Acceptance.** Both parsers admit an optional letter suffix, the index is
regenerated, and `decisions_recorded` is re-derived. Verified the way D-030's
check was: red against a planted suffixed collision before the widening,
green after. The counts this release quotes change with it, which is why the
work is separated from the release that found it rather than folded into it.

**Closed at 0.39.1.0, and it was closed before it was closed.** Every clause of
the acceptance already held in the tree: `ENTRY` is `^## (T\\d+[a-z]?)\\.`,
`decision_entries` is `^## (D-\\d+[a-z]?)`, `cited_decisions` is
`\\bD-\\d{3}[a-z]?\\b`, `T8a` and `T8b` are in the generated index and `D-012a`
counts separately `[measured, from the tree]`. The entry sat `ready` through six
releases over work that was finished. Logged as **F118**, with T72's stale file
list as its second instance.


## T63. Tags are annotated and unsigned, and a document said otherwise
Status: `done` at 0.39.1.0 [tier 3]

Measured 2026-08-17 across `v0.3.2.0`, `v0.20.0.0`, `v0.30.0.0`, `v0.32.0.0`
and `v0.32.4.0`: all five are annotated and carry no PGP signature. No key
exists on the operator's machine; `gpg --list-secret-keys` is empty and
`user.signingkey` is unset. The release procedure attempted `git tag -s` at
0.32.5.0 on the belief that signing was already the practice here, and failed
loudly, which is the only reason the belief was checked at all. **The belief
came from a document about this repository, not from the repository**, which
is F100's class turned inward.

**This is a decision and not work.** Signing is cheap to start and expensive
to start badly: a signed tag in the middle of an unsigned series is a question
a reader has to research rather than an assurance they can act on. The
authorship record this project already has, Software Heritage and
OpenTimestamps, is independent of it and is not weakened by tags being
unsigned.

**Acceptance:** an entry in `docs/DECISIONS.md` that either records signing as
deliberately out of scope with a reopen condition, or names the first version
from which tags are signed and states explicitly that every earlier tag is
not. Either answer closes this. What does not close it is a signed tag with no
entry.

**Closed at 0.39.1.0 by D-035**, which records signing as out of scope with
three reopen conditions. One thing in the entry above did **not** carry into the
decision: the claim that Software Heritage and OpenTimestamps already provide an
authorship record. Nothing in this tree establishes that either exists, so a
decision resting on it would be F100's shape again. D-035 rests only on the
measured state of the tags, and the unverified claim becomes its own reopen
condition.


## T64. A claim about a systemd unit quotes the unit
Status: `done` at 0.39.1.0 [tier 2]

Three defects in one session share one mechanism: a conclusion about a file
that was not opened, drawn from a file that was (F102, F104, F106). The third
reached a tag and scheduled a deploy step that turned out to be unnecessary.

**What is checkable and what is not.** Nothing in this tree can read
`/etc/systemd/system`. What a check can do is refuse an *unsourced* claim, the
way `check_the_host_claim_is_no_older_than_the_release` refuses an undated one:
a sentence in `docs/DEPLOYMENT.md` naming a unit file, a directive or an
environment variable must sit within a block quoting `systemctl cat` or
`systemctl show` output, or it is a finding.

**Acceptance:** the check exists, is in `verify`, and is verified red against
the 0.32.7.0 text, which asserted `MAVO_LOG_FILE` was on one unit and not the
other with nothing quoted. An allow-list is permitted for prose that discusses
units in general rather than asserting their contents, and every entry on it
carries a reason.

**Why not in 0.32.8.0.** A lint written in the same hour as the defect it
targets encodes the instance rather than the class, which is F100's note. This
one has three instances to generalise from, which is an argument for writing it
soon rather than for writing it immediately.

**Closed at 0.39.1.0.** `check_unit_claims_quote_the_unit` in
`tools/docs_audit.py`, verified red against the 0.32.7.0 text the acceptance
names. Scope rather than an allow-list of sentences: a directive fires only
inside a section that also names one of our units or `/etc/systemd`, because
`Restart=always` in a paragraph explaining systemd is a fact about systemd.

**It found one thing on its first run and it was its own class.** The cadence
section asserted the contents of `mavo-collect.timer.d/interval.conf` with
nothing quoted. The assertion was **true** - the reading matched it to the
character - which is the point: this check refuses an unsourced claim, not a
wrong one. Repaired by quoting `systemctl cat` for both timers and their
drop-ins, which also ends the state where four files deciding how often the
instrument runs existed nowhere in the tree.


## T65. Decide what a successful poll with no state change should render as
Status: `done` at 0.39.1.0 [tier 1]

Ten minutes without a change of alert state produces `feed=degraded` while the
collector polls successfully every 33 seconds. A measured quiet is rendered as
a broken instrument. Tier 1 because it is on the page a reader is looking at.

**Input required before deciding**, and this is the blocker rather than the
work: the duty cycle of `ok` against `degraded` over the S9 window, per cycle,
with between-day variance, read from `publish.cycle` records in
`/var/lib/mavo/run.jsonl`. Eight minutes on 2026-08-17 gave 13 against 5, which
is an anecdote and is labelled as one in F107.

**The options, none obviously right and each with a cost:**

1. **A fourth feed state.** "Polled, nothing changed" as distinct from
   degraded. Honest, and it is a schema change the consumer must learn, so it
   needs a contract version and a decision on both sides of D-020.
2. **Poll outcomes in the store.** Freshness computed from observation rather
   than from events, which is what the word `newest_observation` already
   promises. Changes what the store is for and grows it by one row per poll.
3. **Leave the behaviour, change the sentence.** Cheapest, and it concedes that
   a reader is told to distrust an accurate picture roughly *n* percent of the
   time, where *n* is the number this task is waiting for.

**Acceptance:** a decision entry naming the chosen option, the measured duty
cycle it was chosen against, and a reopen condition. F107 closes with it.

**Closed at 0.39.1.0 by D-034**, on 19,761 `publish.cycle` records:
**20.5% `degraded`**, daily range 13.2 to 32.8 over six full days
`[measured]`. Option 2 chosen and narrowed to one contract field, the age of
the last successful poll, with T71 named as its prerequisite because
`mavo collect` has no sink to read that age from.

Option 3 was refused for a reason the entry could not have known: it is already
implemented, by the consumer, as a heuristic on its own render age, and that
heuristic failed silently for a fortnight under F116. **F107 closes with this.**


## T66. Attempt completeness, as its own instrument
Status: `done` at 0.41.0.0, **on a premise this entry got wrong** [tier 1], **S9**

**Closed by `tools/attempts.py`**, which reports, for a window: the attempts
made, the attempts that refused, and the stretches with neither, counted
separately, with unknown printed as unknown. Eleven regressions, four of them
verified red against a plausible wrong implementation - a gap detector at one
cadence that reports jitter as blindness, one that reports 0% refusals over
zero attempts, one that folds the window edges into the covered time.

**It reads the store, and the sentence below says it cannot.** That sentence
is exact about the `events` table and false about a table holding one row per
attempt, which is what `feed_attempts` became for the channel under D-036. The
premise changed; the conclusion drawn from the old premise did not survive it.
Recorded rather than edited away, because a backlog that repairs its own false
premises stops being evidence about how the work is done (T20's rule).

**What this does not close.** The tool has never been run against a window
with rows in it, because the collector writes its first row on the deploy of
this release. The first run is a host measurement and it belongs to T40, whose
`docs/CHANNEL.md` 8a row is what needed the attribution in the first place. An
instrument that exists and has not been read is not a measurement, and this
project has shipped that mistake before (T40's own latency tool, built at
0.30.0.0 and unread for nine releases).

*Original entry below.*

`tools/latency.py` reads the store, and the store by construction cannot tell
silence from blindness: a poll that never returned writes nothing, and a quiet
channel writes nothing, and the two are the same row count. The first framing
of this task was "add a continuity check to `latency.py`" and that framing was
wrong for exactly the reason the instrument exists.

Attempt completeness lives in journald and in `run.jsonl`, not in the store.
The distinction is `gaps` against `unobserved` in `mavo-adsb`, which measured
it first and can be read for the shape.

**Why it is tier 1.** `docs/CHANNEL.md` section 8a is empty and stays empty
until the latency tail is attributed, and the tail cannot be attributed
without knowing which minutes we were blind for. One term of a shipped
measurement rests on this.

**Acceptance:** a tool that reports, for a window, the attempts made, the
attempts that failed, and the stretches with neither, with the three counted
separately and unknown printed as unknown.


## T67. The RSO reader, and what it is a reader of
Status: `ready` [tier 2]

`mavo/sources/rso.py` parses the MSWiA feed run by TVP: pagination, the
communique fields, voivodeship scope, empty-versus-absent, and a conversion
that takes its zone from the caller and refuses an hour the zone maps twice.
It has no `ThreatSource.poll` and will not get one: a communique is not an
alert transition. **From 0.55.0.0 it has a place in the pipeline that is its
own** (D-053): `mavo rso` records what each address served (D-054),
`mavo-rso.timer` is the unit the 0.55.0.0 install writes, and `mavo/poland.py`
composes `pl_warnings` from those rows. It has had a caller since before this
entry said otherwise (F166).

**What remains.** The table of its own exists (`communiques`, 0.38.0.0). A page
fetched over the wire *on the host*, which is now T85's first reading rather than
a separate chore; and backfill as far as the endpoint pages, which nothing has
started.

**The endpoint, found 2026-08-22** `[reported by the publisher, not yet
fetched from this project]`. TVP's own integration page publishes it and
states outright that the XML is public:

    https://komunikaty.tvp.pl/komunikatyxml/{WOJEWODZTWO}/{KATEGORIA}/{STRONA}?_format=xml

`wszystkie` stands in for either scope parameter, page `0` returns everything
with pagination suppressed, and `_format` also takes `json`. The slug
vocabularies are their own documents at `/wojewodztwa?_format=xml` and
`/kategorie?_format=xml`. The identification is not just the address: the page
says `itemsPerPage` is an attribute of `pagination_info`, which is exactly what
`tests/fixtures/rso_page.xml` carries, so the fixture came from here.

**There is a second interface and it fails the first FEED-SPEC property.** The
same page offers CAP (Common Alerting Protocol, OASIS v1.2) with an OpenAPI
description, behind an access token issued by writing to the system's
administrator. That is the permission regime section 3 names, sitting beside a
public feed of the same data, and it is a finding for T8a rather than a route
to take.

**RCB publishes into this feed, and `mavo/sources/rso.py` said otherwise.**
MSWiA's own page records that on 2024-04-30 the Government Centre for Security
was given the task of publishing communiques, and names RCB and MSWiA as
responsible for the nationwide ones. The date shipped at 0.38.0.0 as 2026 and
was wrong by two years (F112); this session quoted the source correctly and
transposed it while writing the tree. What is *not* in RSO is Alert RCB, the
statutory SMS, and RCB's own FAQ says so in those words. Two different objects,
one abbreviation. The docstring's blanket claim is corrected at 0.38.0.0.

**The consequence is a naming problem the consumer already has.** RCB
communiques and voivodeship ones arrive in the same stream, and the payload
carries no issuer field to tell them apart `[n=1 fixture]`. A consumer heading
that says `Komunikaty RCB` is wrong for most rows and a heading that drops RCB
is wrong for some. This is FEED-SPEC's next property rather than a defect in
the parser.

**The number to expect before sizing this.** Pomorskie carried two messages on
2026-08-20 and Podkarpackie seventeen, dominated by storms and water levels.
The air-threat categories exist in the scheme and were not observed in the
sample; RENEGADE, chemical and biological air or naval threats and ballistic
attack are named as publishable categories `[reported]`. This is not a second
alert stream.

**Acceptance:** communiques from the live endpoint in a table of their own,
with the timezone decision recorded, and a count of pages the endpoint offers.


## T69. A connect budget and one retry, on the measured failure
Status: `done` (0.37.0.3) [tier 1]

Shipped at 0.36.0.0 and **not exercised once**: the retry never fired, because
the exception that was actually being raised was outside the tuple it caught
(F110). Repaired at 0.36.0.1. What remains is the part a release cannot do,
which is finding out whether it works.

**The estimate this rests on is seven observations.** 7 of 7 retries connected
on 2026-08-20, giving a one-sided 95% lower bound of 65% on retry success and
a repaired rate between 1.1% and 3.7% `[inference]`. The failures are
independent at a one-second timescale or they are not, and seven trials cannot
tell 100% from 70%.

**Acceptance:** the refusal rate over at least 24 hours on the host after this
release is deployed, read the same way F109 read it - refusals and attempts
counted separately from the journal, not a ratio quoted from anywhere. Below
4% closes it. At or above 4% reopens F109 rather than closing this.

**The window is anchored to a timestamp nothing in this tree can derive.** The
deploy moment has to be read from the host at install time and written here,
because a window that starts too early mixes in the old transport and produces
a rate that looks plausible and measures two regimes. Journald takes
`--since 'YYYY-MM-DD HH:MM'` in host local time, and this host is on UTC
`[measured 2026-08-20]`.

| | |
| --- | --- |
| Deploy of 0.36.0.0 to `vm-mavo` | 2026-08-20 18:19:43 UTC |
| First reading, 14 h later | **void.** F110 killed 168 polls before they could refuse, so the window measured a broken exit path rather than a network |
| Deploy of 0.36.0.1 | **2026-08-21 08:52:36 UTC** |
| Read no earlier than | 2026-08-22 08:52 UTC |
| Refusal path re-verified | 08:52-09:09: 31 starts, 31 finishes, 0 refusals, no exits - the three counts agree, which under F110 they could not |
| **The binding reading** | 2026-08-22 08:55:17 UTC, window 24 h 2 m [measured] |

**Acceptance met, 2026-08-22.** Starting 2628 = Finished 2604 + Failed 24, and
Failed 24 = UNREACHABLE 24: exact three-way agreement, so the token is alive
and the zero-shaped failure F110 produced is excluded. **Refusal rate 24/2628
= 0.9%**, against the 4% threshold. T69 closes; F109 stays closed. An earlier
read at 23 h 49 m returned the same rate and was discarded for being eleven
minutes short of the window, because a window rounded up is not a window.

**The mechanism measurement contradicts the estimate this task shipped on.**
`2 attempts` counted 23, so the retry rescued 23 of 47 first-attempt refusals:
**49% retry success, 95% CI roughly 34-64%** [inference], which excludes the
65% one-sided lower bound the seven-observation sample gave. Refusals are
correlated at the one-second timescale: an endpoint that refused is inclined
to refuse again. The retry **halves** the refusal rate (1.8% to 0.9%) rather
than eliminating it, which is worth having and is not what 7/7 suggested.
Seven trials could not tell 100% from 70%; forty-seven can.

**The first attempt at this measurement returned zero refusals and it was
wrong.** Not because the arithmetic was wrong but because the line it counted
had stopped being written. A count of a token is a measurement of the token,
and the token is only a proxy for the event while the code that writes it is
on the path. Check that `[UNREACHABLE]` lines exist at all before dividing by
anything.

Three counts, and they are three because a ratio quoted from one command is
the shape of F109:

```
sudo journalctl -u mavo-collect.service --since 'FILL IN' --no-pager | grep -c UNREACHABLE
sudo journalctl -u mavo-collect.service --since 'FILL IN' --no-pager | grep -c 'Finished mavo-collect'
sudo journalctl -u mavo-collect.service --since 'FILL IN' --no-pager | grep -c '2 attempts'
```

Attempts are the first plus the second: a refusal prints `Failed to start`
with `status=3` and never `Finished`. The third count is new information
rather than a check - it says how many polls the retry rescued, which is the
only direct measurement of the mechanism this task shipped, and it can be
compared against the first to see whether the two agree about how often the
network refused.


## T70. Which side drops the packets
Status: `ready` [tier 3]

`time_connect` is zero on every refusal and no bytes arrive, so a SYN leaves
and nothing answers. Three explanations are excluded by measurement: DNS (40
probes with resolution skipped refused at the same rate), the absent IPv4
route (20 consecutive fetches all chose the AAAA record), and path MTU (a
black hole there completes the handshake and stalls on transfer, and these
never reach the handshake).

What remains is loss on the IPv6 egress path or refusal at the far end, and
nothing in the journal distinguishes them, because the application sees one
duration either way.

**Tier 3, deliberately.** T69's repair works whichever answer this has, so
knowing costs a diagnosis and buys nothing operational today. It matters if
T69's acceptance fails, and then it is the next question rather than a
parallel one.

**Acceptance:** `tcpdump -i ens4 ip6 and port 443` across at least one
refusal, with the SYN retransmissions counted and any response recorded.
Refusal at the far end and loss on the path look different on the wire even
though they look identical from inside the process.

## T71. The collect path writes to journald only, and journald is not a sink
Status: `ready`, **re-scoped at 0.41.0.0 by D-036** [tier 2]

**The half that mattered has shipped somewhere else.** This entry justified
itself on diagnostics that were greppable prose - attempts, refusals,
latencies - and on unblocking D-034. Both now come from `feed_attempts`: one
row per poll with its outcome and its duration, queryable by window, read by
`tools/attempts.py`. D-036 records why the store rather than the sink, and the
short version is that the report path reads the store and only the store, so a
fact the contract must publish cannot live in a log.

**What is left is smaller and blocks nothing.** Whether `mavo collect` should
also open the sink for run-level lines - the same `sink.opened` and provenance
records `mavo report` writes - is a question about the collect path's own
diagnostics with no decision waiting behind it. It is not tier 1 and it is not
a prerequisite for anything named in this file.

**One thing this entry asked for is still not delivered and is named rather
than rounded off:** the attempt *count*, which distinguishes a poll that
connected first try from one the retry rescued. That figure exists only inside
the text of a `SourceUnavailable` message and is discarded entirely on the
success path, so surfacing it is a change to the `Transport` protocol. It was
deliberately not made in the same release as a store schema change: F110 is
what a transport change made alongside something else costs, and T46's rule -
two changes, one measurement, no attribution - applies to a protocol as much
as to a marker table.

*Original entry below.*

`mavo report` has `run.jsonl` through `mavo.obs` - rotation, retention,
provenance fields, a schema with one owner. `mavo collect` has `print`. Every
figure this week's findings rest on - attempts, refusals, latencies, F110's
168 silent deaths - was greppable prose in a journal that rotates on the
system's schedule, not ours, and the counting rules had to be rediscovered
twice (F109's denominator, F110's missing token).

**What this buys, stated from this week rather than in general:** a
`collect.attempt` record with outcome, duration and attempt count would have
made F109 a one-line query, made F110 visible within an hour instead of
fourteen, and would give T69's acceptance a denominator that is a field
rather than a subtraction of two greps.

**Scope:** `sink_from_environment()` in `_cmd_collect`, one record kind, no
new module. `MAVO_LOG_FILE` already sits on `mavo-collect.service` - the
variable has waited for a reader since F103.

**Acceptance:** one poll on the host produces one `collect.attempt` record,
and the three journald counts in `docs/DEPLOYMENT.md` reconcile against the
sink's own totals over the same window.


## T72. Warnings are not errors in the suite, and the suite leaks handles
Status: `done` at 0.39.1.0 [tier 3]

`filterwarnings = error` is absent from `pyproject.toml`. Adding it today
fails the suite on unclosed file handles in `tests/test_obs.py` and
`tests/test_store.py` - about fifteen sites - so the flag documents a debt the
suite currently carries rather than a switch to flip. Deferred knowingly at
0.33.0.2 and recorded here so the deferral has a number; the handles are the
work, the flag is the receipt.

**Acceptance:** `filterwarnings = ["error"]` in `pyproject.toml`, gate green.

**Closed at 0.39.1.0.** `filterwarnings = ["error"]` is in `pyproject.toml` and
the gate is green. The work was four sites writing `with sqlite3.connect(...)`,
which commits and does not close: `tests/test_rso.py`, `tests/test_latency.py`,
`tests/test_sprint8.py` and `tools/latency.py`. **Neither file this entry named
was among them**, and the fourth is not a test, so the entry's own title was
narrower than its subject. Logged as **F119**, with the stale file list as the
second instance of **F118**.

## T73. The delivery cadence has no record in this project's own sink
Status: `ready` [tier 1], follows F116

`run.jsonl` carries three event kinds and none of them names a delivery
`[measured, 39,524 lines: `publish.interval`, `publish.cycle`, `sink.opened`].
Every figure F116 rests on came from `sshd` in journald on the *consumer's*
host, which records the channel by accident and under a retention nobody has
measured on either machine.

**Tier 1 because it is the last stage before a reader and the only one with no
instrument.** T71 is the same shape at the collect stage, where the cost is
diagnostic; here the cost is that a four-fold cadence error ran for weeks and
was found by reading somebody else's log.

**Acceptance:** one delivery on the host produces one record in `run.jsonl` with
its outcome and the target, and the gap distribution F116 leaves outstanding is
computed from that record rather than from `sshd`.

## T74. The delivery timer describes a cadence it stopped running
Status: `ready` [tier 3], follows F116

`mavo-push.timer` still carries `Description=push state.json every two minutes`
while `OnUnitActiveSec` is 30 `[measured, systemctl cat, 2026-08-24]`.
`mavo-collect.timer` carries a `description.conf` drop-in for exactly this and
the delivery timer never got one - including from the release that changed its
cadence, which is F116's own mechanism reappearing inside F116's repair.

**Acceptance:** the description matches the effective interval, read back with
`systemctl cat` rather than asserted, and `docs/DEPLOYMENT.md` quotes the
reading.

## T75. A drop-in that has been dead since it was written
Status: `done` (0.48.0.1, settled on the host 2026-08-31) [tier 3]

**Closed by the F137 read.** `systemctl show mavo-report -p ExecStart` read
`--feed` and `--interval 30` - the lexical prediction held - and `feed.conf`,
the decoy, was deleted with the surviving `interval.conf` re-read after
`daemon-reload`. `docs/DEPLOYMENT.md` quotes the reading in the unit table at its 2026-08-31
revision, which is this entry's acceptance, met.

`mavo-report.service` carries two drop-ins and both reset `ExecStart=`.
Drop-ins apply in lexical order, so `interval.conf` overrides `feed.conf`
entirely and `feed.conf` contributes nothing `[measured, systemctl cat,
2026-08-24]`. The effective command is the one in `interval.conf`, which happens
to carry `--feed` as well, so **nothing is broken and the file is a decoy**: a
reader looking for where `--feed` comes from finds it in a file that does not
supply it.

**Acceptance:** one drop-in, or two that do not both reset the same directive,
and either way the reading pasted into `docs/DEPLOYMENT.md`.

## T76. A tag push re-runs the same bytes through CI
Status: `done` at 0.42.0.0 by **D-037** [tier 3]

**Both halves of the acceptance, because taking only one leaves the same
accident with better manners.** The trigger names branches - `main`, tags
`v*`, and pull requests - and the decision records why the tag run is kept
rather than dropped: `actions/checkout` resolves the ref it is given, so the
tag run asks whether the tree *this tag points at* passes, which the commit run
cannot ask and which is the failure the "tag on the full commit hash, never
`HEAD`" rule exists to prevent.

**The disagreement with `mavo-site` is now on the record rather than by
default.** That repository refuses the duplicate under D-S57 because its
minutes are metered; this one is public and keeps it for a check the other
buys differently. Two repositories, two answers, one stated reason each.

*Original entry below.*

`.github/workflows/ci.yml` triggers on `[push, pull_request]` with no branch
filter, so pushing a tag seconds after the commit went green runs the whole
matrix again over an identical tree. Measured on `v0.39.0.0`: two runs, 38 s and
40 s, same commit `[measured, from the run list]`. The consumer refuses this
deliberately under D-S57 and this repository does not, which makes the
difference an accident rather than a position.

**This repository is public, so the minutes are free**, and that is the reason
it survived rather than a reason it is right: a second reading of the same bytes
tells a reader nothing and appears in the history as if it did.

**Acceptance:** either the trigger names branches, or a decision records why a
tag run is worth taking here and not next door.

## T77. The false-precision counter counts version numbers
Status: `done` at 0.54.3.0 [tier 3]

`FIGURE` in `tools/precision_lint.py` excludes version strings, and the
exclusion is `(?!\.\d)`, which only reaches the four-segment form this
repository uses for itself. Two ceilings were raised at 0.39.1.0 for figures
that are not measurements: `0.37.x` and `0.38.x` in prose, and `3.12` and
`3.14` naming the interpreters a defect appeared and disappeared on.

**A ceiling that rises for reasons the module is not about stops measuring the
thing it was built for.** Each raise carries a written reason, so the record is
honest and the trend is still upward for the wrong cause.

**Acceptance:** either the pattern excludes an interpreter or truncated version
by shape, verified red against `3.14` and green against a genuine `7.84`, or a
decision records that version-shaped tokens are counted deliberately and the
ceilings are read with that in mind. What does not close it is another raise.

**Closed at 0.54.3.0 on a third answer, and the entry's two branches were both
wrong.** Excluding by shape catches a genuine two-decimal measurement, which is
precisely the figure this counter exists to find; counting interpreter tokens deliberately is what made
two ceilings rise at 0.39.1.0 for reasons the module is not about. The tree
excludes interpreters by an explicit list of names, document versions and
section numbers by context, and four-part versions by shape. **D-052** records
that, `test_an_interpreter_token_is_not_a_figure` is the red and green the
acceptance named, and the cost of naming rather than shaping is paid by
`test_the_exclusion_covers_every_interpreter_the_matrix_names`, which reads the
CI matrix and fails when an interpreter runs there and is not on the list. No
ceiling rose to close this; two fell earlier when the exclusions landed.

## T78. The corpus measurements were taken against the wrong text
Status: `ready` [tier 1]

F121: `read_snapshot_messages` stripped tags and stopped while every live poll
goes through `_strip`, which also breaks `<br>` into a newline and decodes HTML
entities. The reader is repaired at 0.39.1.0; **the figures taken with it are
not, and this task is not a re-run for tidiness, it is a re-run because the
numbers are currently unsupported.**

What rests on the old normalisation: `kind_coverage_1h`,
`kind_join_coverage_1h`, the `unmapped_tags` pile behind T59, the
`vocab_gaps` candidate list, and the near-miss review that produced the current
`KIND_MARKERS` table under F71 - which is to say the evidence for the marker
table, not only a report about it.

**The direction of the bias is known and is not one direction.** The corpus
over-read states, because a marker broken by `<br>` was rejoined with a space;
it under-read areas, because an undecoded `&#39;` broke the tag pattern. Three
of the 127 rows in `tag_map.csv` carry an apostrophe `[measured]`. How often
the channel serves either shape is unknown and is exactly what this measures.

**Acceptance:** `tools/kind_coverage.py` and `tools/unmapped_tags.py` re-run
over the same corpus, before and after, with the difference recorded in
`docs/METHODOLOGY.md` **including when it is zero**. A zero difference is a
finding: it says the shapes are rare in this corpus and bounds the damage. What
does not close this is quoting the new figure without the old one beside it.

## T79. One page-walking loop, or six that can disagree
Status: `ready` [tier 2]

F121 was a divergence between two text normalisations. Underneath it the tree
holds **six separate loops over `page-*.html`**: `mavo/backfill.py` (twice),
`consistency_check`, `label_sample`, `register_probe`, `threshold_sweep`,
`west_activity`, `corpus_inventory`. They now agree about text because one of
them was changed to match the others; nothing makes them agree about anything
else, including which files count as snapshots and whether a post seen twice is
one post.

`read_snapshot_messages` was moved into the package precisely so a second tool
could use it without copying it, and three tools use it. The other five kept
their own loops.

**Acceptance:** either every corpus reader goes through one function, verified
by a lint that fails on a new `glob("page-*.html")` outside it, or a decision
records which loops are deliberately separate and why. The lint is the half
that survives an editor in a hurry.

## T80. The collector leaves no record either invocation can read
Status: `done` at 0.41.0.0 by **D-036** [tier 1]

**The decision is D-036**, and the number was issued by reading
`docs/DECISIONS.md` rather than by inferring it from `decisions_recorded`,
which is what the last paragraph of this entry says and what the entry itself
got wrong once. The record is a row per attempt in `feed_attempts`, for every
feed, and the discriminator is whether anything in the product reads it back
rather than which sprint wrote the collector. What it costs T66 and D-034 is
stated in the entry, and D-034's rejection of "poll outcomes as rows in the
store" is reversed there against a measured storage cost rather than an
asserted one.

**One argument in this entry was wrong and the register says so.** It cited
`tests/lint_domain.py` as asserting that the pipeline never reads its own
reader. That lint forbids `mavo/` importing `tools.progress` and nothing else.
The conclusion holds on other grounds - two processes sharing only the store -
and it was reached by citing a check that does not support it. **F125.**

**Still open behind it and not closed by this**, because they are the work
rather than the decision: T18's cursor still has nowhere to live that two
invocations can both reach, so `skipped` remains `unknown` on every poll
(F123); and D-034's contract field is not published yet. Both are named in the
release note with their sequencing.

*Original entry below.*

F123: `skipped` is `unknown` on every poll the host has ever made, because
`_last_id` lives on a source object and `mavo-collect.service` is a `oneshot`.
T18 is recorded done on an acceptance production never reaches.

**The same gap blocks D-034.** That decision publishes the age of the last
successful poll and names T71 as its prerequisite. T71 delivers a
`collect.attempt` record in `run.jsonl`, and the field is composed by
`mavo report --watch`, which reads the store and not the log -
`tests/lint_domain.py` asserts that the pipeline never reads its own reader,
"one writer, one record, one direction". **So T71 as scoped does not unblock
D-034**, and noticing that now is cheaper than noticing it after the work.

**The two answers already in the tree, and they disagree.** `feed_attempts`
holds exactly this for RSO - outcome, url, item count, NULL for a refusal - and
its schema comment calls it FEED-SPEC property nine, owed by this project to
itself. T66 records that attempt completeness for the channel "lives in
journald and in `run.jsonl`, **not in the store**". One question, one tree, two
answers, decided per feed by which sprint wrote the collector.

**Acceptance:** a decision entry naming where the collector's record lives,
citing T66 and D-034 without overwriting either, and stating what it costs the
other one. Then the work, which is small in either direction and is not this
entry.

**No number is reserved here, and the first draft of this entry reserved one.**
It cited D-035, inferred from `decisions_recorded` in `STATUS.json` rather than
read out of `docs/DECISIONS.md`, which is the act D-030 forbids. D-035 was
taken at the same release by the decision that tags stay unsigned, so the
citation pointed at a real entry about something else. **`make verify` was
green over it**, and the reason is worth keeping: `docs_audit` asks whether a
cited `D-` number *has an entry* and cannot ask whether the entry is *about the
thing citing it*. A referential check does not catch a semantic collision. The
number for this decision is issued by reading the log when the entry is
written, which is what D-030 says and what reserving a number in advance
quietly stops being.

## T81. An alert episode has no expiry and a kind declaration does
Status: `decision` [tier 1]

`mavo/kinds.py` closes a declaration whose lift never arrived after
`DEFAULT_KIND_TTL`, with the reason written down: an unlifted declaration is
"worse than unknown because it is confidently wrong at an unbounded distance
from the evidence". The alert stream has no equivalent. Measured on a scratch
store `[measured, 2026-08-26]`: an ACTIVE from 300 days ago with no affirmative
all-clear is still published as `active` with `since: 2025-10-30`, and beside
fresh traffic the same store publishes `state: ok` and
`alert_seconds: 604800`, the full window, `still_under_alert: true`.

**This is not a request to resolve unknown to clear**, which the project
refuses everywhere and should keep refusing. It is the observation that a lost
all-clear is a measured reality - unparsed messages have run at two per
twenty-message window for a day at a time - and that the two streams treat the
identical failure in opposite ways, with the argument for one of them written
out in full.

**Input required before deciding:** the distribution of ACTIVE-to-CLEAR
intervals over the corpus, which is the same arithmetic `kind_coverage` already
prints for declarations. Do not pick a threshold before that exists.

**The options:** a `stale_since` field, leaving the state alone and letting the
consumer decide; a fifth alert state; or nothing, with a reopen condition. The
option that is not available is a number chosen because it sounded reasonable.

**Acceptance:** a decision entry naming the option, the measured distribution
it was chosen against, and the reopen condition.


## T84. D-038 was applied to one instrument rather than to its class
Status: `done` at 0.54.0.0 [tier 2], found while reading S9 at 0.50.0.0

D-038 says an instrument whose input is the event store ships as a `mavo`
subcommand, and one whose input is the tree stays in `tools/`. It was adopted
on 2026-08-29 after `attempts.py` was found unrunnable on the host that holds
the store, and `attempts.py` was moved. `tools/latency.py` reads the store too,
by the same `sqlite3` connection to the same file, and was left where it was.
Nothing in the gate compares the decision against the population it governs, so
a rule with one worked example looks satisfied.

**Acceptance met at 0.54.0.0.** `mavo latency` ships in the wheel, has its own
section in `docs/MANUAL.md` and is policed by the manual audit; `tools/latency.py` is a
forwarding shim like `tools/attempts.py`; and
`lint_domain.check_no_tool_reads_the_store` enumerates the modules under
`tools/` that open the store and fails on any that remain. Verified red by
leaving one behind, using `tools/latency.py` as it stood at 0.53.5.1 as the
fixture. The check reads imports and connection calls from the syntax tree, so
`tools/manual_audit.py` naming `EventStore` in a comment is not an instrument
and the two forwarding shims are not either - which is why it needs no
exemption list, and an exemption list nobody maintains cannot rot into one.

**What the move immediately found, and it is the argument for the decision
rather than a footnote.** The instrument had never been run against a store the
package writes. The first run found F154 - it read a table `mavo/store.py` has
never created, and the miss was swallowed as backwards compatibility - and
F155, no source dimension across the channel era and the API era. An instrument
kept where it cannot reach its input is not merely inconvenient; it is
untested against the thing it measures.

## T83. Unknown type strings on the primary source are folded without a counter
Status: `done` at 0.52.0.0 [tier 2], found while paying F135 at 0.49.0.0

**Closed at 0.52.0.0, and one value wider than the entry asked.** A type
string outside `_KIND` is still folded into UNKNOWN - a type this vocabulary
cannot read is not the absence of an alert - but the adapter now names it and
the regions it arrived on, the recap prints both, and the type strings land in
`feed_attempts.detail` beside the attempt so drift is read off the table and
not off a journal. The wider part: `INFO`, which the Home Assistant
integration D-029 cites lists beside the five categories D-029 recorded, is an
informational message and not an alert, and until this release it would have
raised an ACTIVE of unstated kind on the map. It is now left out of the
snapshot and counted by region. Whether this key ever returns it is
`[unmeasured]`: `tools/api_kind_compare.py` prints the returned vocabulary, and
one run on the host settles it either way.

`parse_alerts` marks *structurally* bad records `unparsed`, and 0.49.0.0
counts and stores them. A well-formed alert whose **type string** is simply
new takes a different road: `_KIND.get(alert.alert_type, ThreatKind.UNKNOWN)`
folds it into UNKNOWN with no counter and no name, so the API can grow a new
type - the exact event D-042 documents this vocabulary lagging on - and the
first sign will be a reader asking why a named threat renders as "type not
stated". The channel path prints a drift note for its unresolved patterns;
the primary source stays silent on this axis.

**Acceptance:** the recap counts and names type strings absent from `_KIND`,
distinctly from `unparsed`, with the same rising-count drift note; a test
feeds a novel type string and reads it back by name; and the count lands in
`feed_attempts` or beside it so drift is visible between sessions, not only
in a journal nobody replays.

## T82. The channel's silence, measured as a distribution
Status: `ready` [tier 2]

**Origin, measured on 2026-08-29:** the channel served no new message between
04:55:28 and at least 14:40 UTC - 9 h 33 m of verified silence (curl from two
networks and the collector's own transport all read the same page, top post
`334744`), against a corpus mean of 514 posts a day. The pipeline reported it
correctly (`degraded`, `observation_age_s` 34,214). What nobody can currently
say is whether nine hours of silence is the tail of this channel's ordinary
distribution or an event, and "the channel is quiet" will keep being read off
the state page without that context.

**Acceptance:** the distribution of gaps between consecutive `ts_source`
values, from the host store (18 days) and from the corpus (99 nights),
reported as count, p50, p95, p99 and max, with 34,214 s placed in it; landed
beside the arrival-rate material in `docs/CHANNEL.md` with provenance labels.
The two datasets are reported separately, not pooled: the corpus is raid
nights by construction and the store is whatever the timer saw.

**Why tier 2 and not 3:** D-034's field, when it ships, will be read against
exactly this question - "degraded because the source is quiet" needs a base
rate for quiet, or the word carries alarm it has not earned.

## T85. The Polish pipes on the host, read rather than declared
Status: `ready` [tier 1]

0.55.0.0 moves RSO and the PAŻP plan into this package (D-053) and ships four
claims about the host that no reading supports yet: that `mavo-rso.timer` runs
every 900 s and `mavo-airspace.timer` every 300 s (declared in
`mavo/liveness.py` and in `docs/DEPLOYMENT.md`, written before either unit
exists); that the first open by the new version creates three recorded tables
and says so once; that the consumer stands its own readings down on the keys
(read from `mavo-site` 4.76.0.0's `server.py`, never observed on the wire); and
that `pl_airspace.features` keeps `state.json` small enough to push every thirty
seconds, which rests on one body measured by the consumer on 2026-09-14.

**Acceptance.** The `systemctl cat` readings of both units quoted in
`docs/DEPLOYMENT.md` in place of the plan, and `liveness.py`'s comment changed
from declared to measured with the date; the first `mavo rso` and
`mavo airspace` journal lines with `snapshot=changed`, and the three
`[STORE-MIGRATED] created ...` lines in exactly one of the three units'
journals, `mavo-report` included since F168, naming which; both feeds reading
`delivering` in the `sources` block within one cadence of install; over seven
days, `feed_snapshots` rows per day for each feed and the table's growth in
bytes, which is the input D-054 names for a retention decision; the size of
`state.json` at the reading of that week with the most structures drawn; and,
reported from the consumer's session, the areas page showing the producer's
blocks (`data-state` on `#rcb` and `#airspace`) with the consumer's own timers
still running beside them, which is the handover observed rather than read.

**The install half is met**, read on the host on 2026-09-21 and recorded at
0.55.3.0 (`docs/DEPLOYMENT.md`, the 0.55.0.0 section and Appendix A). Both
units are quoted in place of the plan, with five lines more than it asked for;
`mavo/liveness.py` calls both cadences measured; the first `snapshot=changed`
lines came from both readers at 18:38:28 on 2026-09-19; the three
`[STORE-MIGRATED] created ...` lines are in the report unit's journal alone,
one second after `pip`; and both feeds have read `delivering` since their
first read. The areas page showing the producer's block beside the consumer's
own reader was observed on the wire the same morning for `#airspace`
(`data-state="active"`, 91 activated, the tiled map's own reader reporting the
same 91) and not yet for `#rcb`. **The week half is not met**: rows per day
over seven days, the growth in bytes over a week and the largest `state.json`
of that week need a reading taken after 2026-09-26 18:36 UTC. The first forty
hours are in Appendix A, and they already say where the bytes go: 130
snapshot rows, and a store growing 9.3 MB a day against 1.4 before, most of it
`communiques`.

**Not this task.** Pointing the consumer's `/airspace.json` at
`pl_airspace.features` and removing its two readers are the consumer's release.

## T86. How RCB ends an alert, measured over a week of recorded rows
Status: `ready` [tier 1]

D-055 rests on one pair. The store now keeps every `ogolne` communique and
every list the page served, so the rule can be re-run over a week without a
second guess. **Acceptance.** For every threat recorded in T85's week: whether
an all-clear followed, after how long, naming the same voivodeships or a
subset; every communique `classify` calls an all-clear, read by a person
against its text; every threat that reached `valid_to` unended, read for the
sentence that should have ended it; and the `ALL_CLEAR_*` terms revised from
that reading, with the count of rows each term matched beside it. A threat the
publisher ended in words this rule does not recognise reopens D-055.

**F209 is that case.** lubelskie ended alerts with "Odwołano zagrożenie
atakiem z powietrza" from 2026-10-16, which no term read until D-071 added it.
The pass of 2026-12-04 counted the terms over the whole store: `zakończył się
atak` 59 versions, `odwołano zagrożenie` 5, the title's `odwołan` 3, and no
stored threat that says "brak zagrożenia" or carries "odwoł" `[measured]`.
Still owed: every threat that reached `valid_to` unended, read for the
sentence that should have ended it.

## T87. The primary collector and the delivery unit run unconfined
Status: `decision` [tier 2]

Read on the host on 2026-09-21 (`docs/DEPLOYMENT.md`, Appendix A). Four of this
package's units carry the same five confinement lines: no new privileges, a
private `/tmp`, the system read-only, home directories hidden, and
`/var/lib/mavo` as the one writable path. `systemd-analyze security` scores
them 8.3. `mavo-collect-api.service`, which reads the API key and has been the
primary source since D-040, carries none of them and scores 9.2, and so does
`mavo-push.service`, which carries the key to the site host. The ADS-B sampler
beside them scores 1.5, so the host already holds a worked example.

**The decision.** Whether the two units take the same five lines or the
tighter set the sampler's unit shows. Neither changes what the units do; both
are edits on the host that this repository can only quote, and each costs one
restart window and a reading after it.

**Acceptance.** Both units quoted in `docs/DEPLOYMENT.md` after the edit;
`systemd-analyze security` read before and after; and one cycle of each
observed completing under the new unit, which for the API collector is a row
in `feed_attempts` and for delivery the site's `state.json` staying inside its
age ceiling.

## T88. The host reading, as a `mavo` subcommand
Status: `decision` [tier 3]

The reading behind `docs/DEPLOYMENT.md` Appendix A was taken by a session
script, named there by its sha256, staged on the host and not in this tree. It
cannot live in `tools/`: it opens the store, D-038 ships such an instrument as
a `mavo` subcommand, and `tests/lint_domain.py` refuses the alternative. The
freshness check forces a reading at least every fourteen days, so the question
is whether a repeatable command is worth its tests: the reading calls
`systemctl`, `journalctl` and `systemd-analyze`, and the coverage floor holds
only if each of them is faked.

**Acceptance, if taken.** One invocation on the host producing the appendix's
sections, with tests that fake the three system commands. If declined, the
decision recorded with the cost that decided it, and the appendix keeps naming
the script by its digest.

## T89. The strike tally on the host, read rather than declared
Status: `ready` [tier 1]

0.56.0.0 declares two units and a cadence it has not observed
(`docs/DEPLOYMENT.md`, the units table and the 0.56.0.0 unit text), exactly as
0.55.0.0 did for the Polish readers before T85 read them. The install replaces
the corpus sampler that has read `@kpszsu` from the operator's home directory
since 2026-09-21, and the backfill puts the harvested nights into the store
before the first contract is written.

**Acceptance.** The two unit files quoted from the host in place of the
declared text; the migration line for `strike_tallies` found in exactly one
journal; the backfill's counts as the command printed them; the first
`feed_attempts` rows for `kpszsu` with `first_id`, `last_id` and `elapsed_s`;
the timer's spacing over a day, measured rather than declared, and written into
`PRODUCTION_FEEDS`' comment; the sampler's process gone and its corpus still on
disk; and `strike_tally` read on the wire with `sources.kpszsu` delivering. A
`skipped_before` on any attempt row over that day is a finding, not a failure:
it is the catch-up doing what it is for, and the row says how far it got.


## T90. The timeline's cost on the host, measured before the flag goes in
Status: `done` at 0.58.0.1 [tier 1]

0.58.0.0 ships `timeline.json` (D-058) and a `--timeline` flag no unit passes
yet. Each cycle that writes the file folds the log a second time, reads a week
of lists and polls from the store and adds a file to every push, and none of
that has a figure: D-058 declares the file's shape and not its size. The
flag's own guard is `--timeline-every`, and nothing yet says what it should be.

**Acceptance.** On `vm-mavo`, from the release, installed or in a venv beside
the installed one, and run as `mavo`: `mavo timeline --store
/var/lib/mavo/events --out` printing the
file's size raw and gzipped and the time the replay, the build and the write
each took; three moments printed both ways, `--store --at` and `--file --at`,
with nothing in their `diff`; and from those figures the `--timeline-every`
the unit will carry, written into `docs/DEPLOYMENT.md` beside the reading.

**Measured before the host, and why it is not the answer.** The week ending
2026-09-26, recorded from the host, gives a file of 1,143,022 B, 113,149 B
gzipped, built in under two seconds in the session's container (D-058). The
size carries over, because it is the data's; the time does not, because the
container replays 7,491 events where the host replays its whole log.

**Acceptance met at 0.58.0.1.** On 2026-09-28 at 05:09 UTC, on the installed
0.58.0.0 and as `mavo`: 1,097,908 B written and 109,491 B gzipped, the replay
of 42,758 events in 1.0 s, the build in 5.2 s and the write in under a tenth
of a second; three moments printed both ways and the same byte for byte.
`--timeline-every 10` went into the report unit the same morning, and
`docs/DEPLOYMENT.md` carries the reading and the reason beside it.

## T92. The two days of RCB alerts on the host, read rather than declared
Status: `ready` [tier 1]

0.59.0.0 adds `pl_rcb_recent` to every contract the report loop writes (D-062)
and declares two things about the host that no reading supports yet: that the
walk over two days of lists costs the cycle about an eighth of a second, which
is the session container's figure over the recorded week, and that the key
reaches the site inside `state.json` with nothing else changed. No unit, flag or
table moves, so the install is the package and a restart.

**Acceptance.** On `vm-mavo`, as `mavo`, after the install: `pl_rcb_recent` read
from `/var/lib/mavo/state.json` with `hours` 48 and `end` equal to
`generated_at` to the second; the alerts it still holds open equal to the rows
of `pl_warnings` in the same file, or, where one file's pair differs, in the
next cycle's, because the two keys come from separate reads of the store and a
poll written between them can make one cycle disagree (D-062); the cost of one
composition over the production store, timed against the installed package,
written into `docs/DEPLOYMENT.md` beside the reading; and, reported from the
consumer's session, the areas page carrying the block with `data-recent` other
than `unknown`. A figure above a second is a finding for D-062's last reopen
condition, not a failure of the install.

## T93. The level on the host, read rather than declared, and the reading a decision defers to
Status: `ready` [tier 1]

0.60.0.0 adds `level` to every area and kind of `state.json` and to every area
interval of `timeline.json`, plus `alert_levels` (D-063), and moves a recorded
table: `alert_levels` gains `first_read` and `last_read` on the first opening of
the production store, and the collector records its read after the rows it
listed. It declares what no reading supports yet: that the two
`[STORE-MIGRATED] added alert_levels.…` lines print once; that the presence
record opens when the first API poll after the install that listed a level had
its page; that the level read costs a report cycle a few small queries; and
that the week, which a level change splits into more intervals, stays inside
T90's budget. On the recorded week, 0.59.0.0 writes 1,143,021 B, 113,147 B
gzipped, in 3,753 area intervals; 0.60.0.0 writes 1,241,535 B, 114,421 B
gzipped, for the same week with no level stream, because every area interval
and every kind gains `"level": null`; and 1,723,564 B, 150,503 B gzipped, in
3,778 area intervals, with the stream rebuilt as one declaration per alarm
from the rows' `api_level` `[measured 2026-10-04 in the session, by a script
not in the tree, on tests/fixtures/store_week_2026-09-26.sqlite3.xz; the
host's figure is this task's]`.

**Acceptance, first half.** On `vm-mavo`, after the install: the two migration
lines in the journal of the first unit that opened the store, once; the D-050
reading the install took first, its three figures and the script's digest,
written into `docs/DEPLOYMENT.md`; `alert_levels.recorded_since` in
`/var/lib/mavo/state.json` equal to the smallest `first_read` in the table
plus that read's `elapsed_s` in `feed_attempts`, truncated to the second, the
precision the file publishes; for every kind
of the same file whose `level` is not `null`, a row of `alert_levels` on its
key with that word and that stamp, listed by one of the two newest API reads;
in `/var/lib/mavo/timeline.json`, no interval of an open alarm with `level:
null` under five seconds long whose predecessor on the same area and the same
`since` carries a level, the sliver F198 repaired; one composition and one
timeline build timed against the installed package and written beside T90's
figures, with the week's size raw and gzipped; and, from the consumer's
session, the map filling a levelled raion by its word with no "not read"
sentence under it.

**Acceptance, second half (F195).** A gate line that reads every decision
naming an earliest reading and fails once that date has passed with no reading
recorded against it, or the decision recorded not to build it with the cost
that decided it.

## T94. The weekly analysis on the host, read rather than declared
Status: `done` at 0.61.0.1, from a reading of 2026-10-19 [tier 1]

**Acceptance met, 2026-10-19.** 0.61.0.0 installed 2026-10-18 20:19:55 UTC and
byte for byte the tag by its content digest; the analysis pair's `ExecStart`
and `OnUnitActiveSec` as `docs/DEPLOYMENT.md` quotes them; the first run's
line, 424,540 B, 47,593 B gzipped, 64,838 events, a replay of 1.1 s and a build
of 8.8 s, ten usable weeks and twenty-six comparisons; the timer's next run an
hour on; and the sha256 of `/var/lib/mavo/analysis.json` equal to the site's
`/analysis.json` at two readings `[measured 2026-10-19]`. Ten seconds a run, so
D-064's last reopen condition is not near. The readings are in
`docs/DEPLOYMENT.md`, in the section on the 0.61.0.0 install.

0.61.0.0 adds a fifth file, `analysis.json`, written once an hour by a new
unit pair, `mavo-analysis.service` and `mavo-analysis.timer`, and sent to the
site as the push unit's fourth file (D-064). It declares what no reading
supports yet: that one run over the production store costs well under its
hour, and that the file reaches the site unchanged. On the production export
of 2026-10-18 the file is 422,682 B, 46,856 B gzipped, and its computation
took 1.1 s in the session's container from intervals already built `[measured
2026-10-18, verify2/prod_inputs.py, a script not in the tree]`; the host
replays the whole store and builds the ninety days of intervals itself, which
no reading has timed.

**Acceptance.** On `vm-mavo`, after the install: the unit pair as quoted in
`docs/DEPLOYMENT.md`, read with `systemctl cat`; the first run's one line from
the unit's journal, with its bytes, gzipped bytes, events, the replay, build
and write seconds, usable weeks and comparisons, written into
`docs/DEPLOYMENT.md`; the timer's next run scheduled; and the sha256 of
`/var/lib/mavo/analysis.json` equal to the sha256 of the site's
`/analysis.json` after the next push. A run over ten minutes is a finding for
D-064's last reopen condition, not a failure of the install.

## T95. The sixth RSO category and the canary on the host, read rather than declared
Status: `ready` [tier 1]

0.62.0.0 walks `atak-z-powietrza` and reads the partial scope as a canary
before every walk (D-065, F203). It declares what no reading supports yet:
that the host's walk prints `canary` and `refused=0/7` with no
`[UNKNOWN-CATEGORY]` line, that the canary's comparison holds against the live
feed rather than against the session's stubs, and that the next RCB air
communique reaches `communiques` from the new address within a cadence.

**Acceptance.** On `vm-mavo`, after the install: one `mavo-rso` run's journal
lines, with the canary's row count and `refused=0/7`; the attempt rows of that
run, seven reads; the first air communique read from `atak-z-powietrza`, its
`ts_ingest` against its `created_at` (which closes the 70-second check owed
since 2026-09-30, `docs/DEPLOYMENT.md`); and `pl_rcb_recent.unread` in
`state.json` carrying a stretch that opens at or before 2026-10-21 02:46:22
UTC and closes at the install's first vouched walk. Whether the site renders
that stretch as unread rather than as a quiet two days is `mavo-site`'s to
read, and is read on the page as part of this acceptance. An
`[UNKNOWN-CATEGORY]` line on a healthy feed is a finding for D-065's reopen
conditions, not a failure of the install.

## T96. FEED-SPEC on the publisher's sixth category
Status: `ready` [tier 2]

Both editions of `docs/FEED-SPEC.md` describe RSO as five categories, with
the air alert of 2026-09-16 arriving in `ogolne`, the general category, among
notices for residents. The publisher's build of 2026-10-21 gave air attacks a
category of their own (F203), which answers part of what the document asks
of the feed and makes its count false. Not edited in 0.62.0.0 on purpose: the
document is written for the ministry, under the editorial framework the
operator set for it, and a production fix should not wait on that prose.

**Acceptance.** Both editions state the sixth category, its date and what it
holds `[measured]`, re-read which properties it changes, and pass
`make feed-spec-check`.

## T97. A wrong figure in prose fails no gate
Status: `ready` [tier 2]

`brief_check` reads digits in the two briefs, `precision_lint` counts
decimals, `claim_lint` reads provenance verbs and `docs_audit` recomputes the
figures it owns. A count spelled in words ("seven requests a run", "fifteen
minutes") is read by none of them, and the review of 2026-10-25 found D-065
stating its own cost as one request more a run where the tree adds two
(F55, F158 and F204's class).

**Acceptance.** A tool in `make verify` that recomputes, from the tree, every
count a registry of current-state sentences states, in digits or in words,
and fails on a mismatch; seeded with the RSO category count, the requests a
walk makes, and the threat rows and attacks; each entry seen failing on a
sentence written to fail it.

## T98. The RSO cadence the repository declares is still 900 s
Status: `ready` [tier 1]

The host has read RSO every 60 s since its drop-in of 2026-09-30. The
repository's unit text, `mavo/liveness.py` (`cadence_s=900.0`) and no decision
entry say so, three releases on. The consequences are not only documentary: a
dead RSO pipe is published as delivering for thirty minutes, and the
forty-eight-hour register's unread gate (`rcb_recent.SILENCE_S`, two cadences)
lets twenty-five minutes of the air address unread pass as read (the review of
2026-10-25, N-4).

**Acceptance.** The unit at 60 s in `docs/DEPLOYMENT.md`, `cadence_s=60.0`, a
decision entry naming the register consequence, Appendix A re-read, and a test
that a 25-minute hole in the air address's reads is `unread`.

## T99. The running week on the analysis page
Status: `decision` [tier 1]

Raised by the operator on 2026-10-20: RCB alerts of the day were missing from
`/pl/analysis`. Measured by the review of 2026-10-25: they are in
`analysis.json` (`days[]`, `rcb.alerts[]`) and on no element of the page,
because the page compares usable weeks only, and the running week becomes
usable no earlier than Thursday noon; the card's "w ostatnich dwóch
tygodniach" carries no dates. Cross-cutting with `mavo-site`.

**Acceptance.** The operator chooses between a consumer-only note with the
window's dates, a `current_week` block in this file drawn as a strip that is
never compared (D-064 amended), or both; the choice is recorded and built.


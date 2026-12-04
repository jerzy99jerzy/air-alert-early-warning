# DECISIONS

```
Document:  docs/DECISIONS.md, version 2.45
Audience:  a contributor about to propose something that was already rejected,
           and anyone asking why an obvious approach was not taken
Companion: MECHANISMS (decisions at the level of one mechanism), FOUNDATIONS
           (the assumptions underneath), METHODOLOGY (what went wrong anyway)
Note:      every entry carries what would reopen it. A decision without a reopen
           condition is a preference wearing a decision's clothes
```


One entry per decision, including the ones that felt obvious. The last field is
the one usually omitted and the one that keeps a decision from becoming dogma.

## D-001. Codename in documentation, descriptive slug, unique namespace
Date: 2026-08-05. Status: adopted

**Decision.** The repository slug is `air-alert-early-warning`, the import
namespace is `mavo`, and the codename MAVO lives in documentation.

**Reasoning.** A slug is a search term and should be boring. An import path is a
namespace and must be unique rather than descriptive; five generic top-level
packages in an earlier repository planted five collision candidates in
`site-packages` on every install. The codename carries the thesis and belongs
where a reader is already reading prose.

**What would change this.** Publication to PyPI under a name collision, or a
decision to ship several related tools that should share a namespace prefix.

## D-002. A covariate that measures null is excluded, not merely unused
Date: 2026-08-05. Status: rejected (the covariate), adopted (the rule it set)

**Decision.** A candidate covariate that has been tested against the
attack-density series and returned a null does not enter any rule, score or
feature afterwards. The exclusion is enforced by `tests/lint_limitations.py` at
the term level, and the excluded terms are enumerated there rather than in the
documents: a guard has to name what it forbids, and that is the only place the
requirement applies.

**Reasoning.** The case that set this rule was tested on the full series, not a
subset: 738 attack nights, 87,093 munitions, September 2022 to April 2026.
Rayleigh R = 0.013, p = 0.95 on the directional test; Spearman correlation with
intensity r = +0.03, p = 0.44; mean covariate value on attack nights 49.1%
against a population mean of 50.1%. Three tests, one series, no effect at any
of them.

The general rule matters more than the instance. A variable that has been
measured to nothing is not neutral to leave lying around: it stays plausible,
it stays easy to reach for when a rule underperforms, and the next person to
reach for it will not repeat the measurement. Excluding it mechanically costs
one lint and removes a whole class of future argument.

**What would change this.** A published mechanism tied to a specific guidance or
acquisition mode, plus a pre-registered test on data not used to generate the
hypothesis. A fresh correlation found by searching the same series does not
qualify and is the exact failure being guarded against.

## D-003. Explicit rules, not a learned model
Date: 2026-08-05. Status: adopted

**Decision.** Rules are hand-written predicates with thresholds in
configuration. Runtime dependencies stay empty.

**Reasoning.** The positive class is roughly a dozen events across four years.
Any model fitted to that reproduces the overfitting that invalidated the first
analysis, and is unauditable besides. Explicit thresholds are falsifiable.

**What would change this.** A positive class in the hundreds, from a real
multi-year dataset with independent validation, and a use case where a human
cannot inspect the decision.

## D-004. Not a competitor to the state alerting system
Date: 2026-08-05. Status: adopted

**Decision.** No pursuit of mass adoption. The tool is positioned one step
earlier in the chain and says so.

**Reasoning.** The announced government application inherits a fourteen-million
user base and official authority. More importantly it is fed by the same
detection chain as the sirens, so its latency floor is the moment of detection.
This tool reads a feed from before the border, which is a different point in the
chain rather than a competing product. A state actor also cannot tolerate false
positives at that scale, which permanently leaves the early and uncertain niche
vacant for structural rather than technical reasons.

**What would change this.** The state channel publishing an ingestible upstream
feed, which would make the early tier redundant rather than complementary.

## D-005. No web UI, no mobile client
Date: 2026-08-05. Status: adopted

**Decision.** The first output channel is a Signal bot reusing existing
infrastructure. No browser interface.

**Reasoning.** A mobile client is a sprint of work that tests nothing about
whether the signal is worth delivering. Recorded because it is obvious now and
will not be in three months.

**What would change this.** A recipient group that cannot use Signal, or a
requirement to display geography that a text message cannot carry.

## D-006. Apache-2.0
Date: 2026-08-05. Status: adopted

**Decision.** Apache-2.0.

**Reasoning.** A licence chosen without stated reasoning is the first thing a
partner asks about. This repository is defensive tooling with no commercial
dual-licence intent, and the patent grant is worth more here than copyleft
would be.

**What would change this.** A commercial offering built on the same tree, which
would make an AGPL-plus-commercial split the better model.

## D-007. Alarm rate is a hard control, not a quality metric
Status: **superseded by D-014 (0.8.0.0).** Left in place with its reasoning intact: a decision log that deletes a superseded entry loses the ability to show what was believed and why.

Date: 2026-08-05. Status: adopted

**Decision.** A rule exceeding two alarms per week fails the gate outright,
regardless of precision, recall or lift.

**Reasoning.** Above that rate the audience learns to ignore the channel, which
destroys the product's only function. It is also an attack: an adversary who can
induce sub-threshold conditions can exhaust attention for free.

**What would change this.** Measured recipient behaviour showing tolerance for a
higher rate, which is an empirical question and not a preference.

## D-008. One shared alarm budget, allocated by measured demand
Status: **superseded by D-014 (0.8.0.0).** Left in place, same reason.

Date: 2026-08-06. Status: adopted

**Decision.** The two alarms per week limit is a property of the recipient. Rules
divide one total rather than each holding their own, allocation follows measured
firing rate with headroom, and an allocator that cannot fit the demand raises
instead of trimming.

**Reasoning.** Two rules each cleared at the full budget produce twice the budget,
which is the number that destroys the channel. Trimming a share silently to make
the sum fit yields a policy that passes its own gate and overruns the person it
is meant to serve, which is worse than a policy that refuses to exist.

**What would change this.** Measured recipient behaviour showing a different
tolerance, or a delivery channel where alarm cost is not attention (a dashboard
rather than a push).

## D-009. Drone regime demoted to the observation tier
Date: 2026-08-06. Status: adopted, provisional

**Decision.** Only the missile regime may raise a critical alarm. The drone
regime runs silent, and the coverage gap is declared in the output rather than
hidden by scoping the denominator.

**Reasoning.** The two-regime policy recovers full recall but leaves 2% of the
attention budget spare, which is not a margin. The drone rule buys its recall by
firing often, because nothing in oblast-level alert state separates a drone night
that ends in a crossing from one that does not.

**What would change this.** A second signal type that discriminates within drone
nights. ADS-B activity over eastern Poland is the leading candidate, which is why
that work is now a prerequisite rather than an enrichment. Real data showing the
discriminator exists in the alert stream after all would also reopen it.

## D-010. Both Ukrainian feeds are one dependency, accepted with open eyes
Date: 2026-08-08. Status: adopted

**Decision.** alerts.in.ua, api.ukrainealarm.com and the public Telegram channel
are treated as a single correlated dependency, not as independent sources.
Two-source agreement between them is never counted as confirmation (MT9). Access
to both APIs is revocable without cause or notice, and the ukrainealarm offer
contract changes unilaterally by being reposted (MT10, T12); the dependency is
accepted on those terms because no alternative feed of Ukrainian alert state
exists at this latency.

**Reasoning.** All three surfaces draw on the same upstream alerting chain, so a
wrong or silent upstream is wrong or silent everywhere at once. Multiple sources
protect against transport failure only. Pretending otherwise would let a
correlated failure masquerade as consensus, which is the exact class of
flattering default this repository is built against. The revocability is a legal
fact of the accepted contract, reviewed in full before acceptance, not a risk
discovered later.

**Which surface is upstream of which is not established.** The working model,
that the channel feeds the APIs, is an inference from public statements, not a
measurement. The correlation conclusion holds under any internal topology; the
relative latency of channel versus APIs does not, and is measured in sprint 6
rather than assumed.

**What would change this.** Either service moving to its own independent
acquisition; the ADS-B channel landing as a genuinely independent observation
(T14); or a Polish source with a stated availability commitment (T8a), any of
which would demote this from an accepted single point of failure to one input
among several.

## D-011. The classifier redesign waits for the corpus, not for the schedule
Date: 2026-08-09. Status: adopted

**Decision.** Sprint 5 was scheduled as the pattern-table redesign and did not
run it. The redesign waits until at least a week of real channel content exists
(T19). Sprint 5 instead built the parts of the source layer that determine
whether that content, once collected, can be trusted: the fourth state and
window-gap detection.

**Reasoning.** The table can only be rewritten against observed content, and the
only content in hand is twenty messages from twenty minutes of one evening,
covering four eastern oblasts and no western one. Fitting to it would reproduce
F23 at a smaller scale, which F28 already refused once. Meanwhile the corpus has
a property the code does not: it can only be collected forward in time, because
the page is a twenty-message window. *(Recorded as reasoned, and later found
false: the preview pages backwards, F44. The decision's conclusion - wait for a
corpus rather than fit to a sample - survived its wrong premise; the schedule
built on the premise did not, and 0.5.0.0 reordered it. Left in place because a
decision log that edits its own reasoning after the fact is a changelog of
opinions.)* A week spent redesigning against a sample
is a week the corpus is not being collected, and an undetected skip during a
mass alert would put holes in it that nothing downstream could see.

**What would change this.** Seven consecutive days of snapshots with gap
statistics, split into a design window and a holdout window. A gazetteer arriving
sooner would change what the redesign can attempt but not when it should start.

**What this costs.** The alarm tier cannot ship in September either way, because
border crossings run at two to four a year and no four-week window validates
recall. The schedule in `docs/MVP.md` is amended rather than quietly slipped.

## D-012. The corpus is split before it is read, and the rule is written down first
Date: 2026-08-09. Status: adopted

**Decision.** The design window is everything the classifier redesign may look
at. The holdout is everything it may not, until the redesign is frozen. The
boundary is a post id, chosen before any message content is read, and recorded
here: **the holdout is the newest 20% of posts by id in the corpus at the moment
the redesign begins.** Newest rather than oldest, because the redesign must be
tested against the channel as it writes today, not as it wrote in 2023.

**Reasoning.** This project already abandoned one analysis for fitting to noise.
The corpus removes the excuse that there was nothing to fit to, and replaces it
with the harder problem: with hundreds of thousands of messages it is possible to
iterate a pattern table until it scores well on everything it has seen and
nothing else. A holdout chosen after looking is not a holdout, and a holdout
chosen by a rule written after the first disappointing result is worse, because
it comes with a story.

**What this costs.** A fifth of the corpus is unavailable during the work that
needs it most, and the first honest score arrives only once. If the frozen table
scores badly on the holdout, that is the finding, and the response is a recorded
defect and a new sprint, not a second look.

**What would change this.** Nothing about convenience. A change in what the
channel emits, a restructuring that makes the newest fifth unrepresentative of
the near future, would justify moving the boundary, and would be recorded as a
scope change with its reason before the new boundary is used.

## D-012a. The boundary, computed and frozen
Date: 2026-08-09. Status: adopted, applies D-012

The corpus was retrieved on 2026-08-09: post ids 260841 to 321520, 60,680 posts
across 3,034 pages, spanning 2026-04-13 to 2026-08-09, contiguous with no
holes. The boundary below was computed from those ids **before any message
content was read**, which is the only property that makes it a holdout rather
than a test set chosen with hindsight.

| Window | Post ids | Posts | Share |
| --- | --- | --- | --- |
| Design | 260841 to 309380 | 48,540 | 80.0% |
| Holdout | 309381 to 321520 | 12,140 | 20.0% |

The boundary falls on a page edge because a page is the indivisible unit on
disk. That is why the split is 80.0% rather than exactly 80%.

**Frozen.** Moving this boundary after seeing a result is not a refinement, it
is the null result this project was built around, repeated with more data. If the
frozen table scores badly on the holdout, the response is a recorded defect and
a new sprint.


## D-013. The event store is a derived artifact, versioned by its parser

Date: 2026-08-09. Status: adopted

`content_hash` deliberately excludes `kind` and the message text: identity means
"this area entered this state at this moment according to this source". A
reclassification of the same transition - the exact thing the sprint-7 redesign
will produce for every message the 0/20 table misread - is a better *reading* of
an event, not a new event. Under `INSERT OR IGNORE` that has a sharp
consequence: appending re-parsed events to a store built by the old parser
silently keeps the old rows and drops every corrected one. The store would
preserve the defect the redesign fixes, invisibly, at the moment of fixing it.

The decision is not to widen the hash. Widening it to cover `kind` or the text
makes every parser improvement mint new identities, so a re-ingest *duplicates*
history instead of correcting it - the same defect with the opposite sign.

The decision is to name what the store is. **The raw page corpus is the
evidence; a store is a reading of it, and a reading is versioned by the parser
that produced it.** A new parser writes a new store from the raw corpus; it
never appends over an old parser's rows. This is already how the repository
works - `backfill` writes pages and nothing else precisely so parsing can happen
"later, from disk, as many times as the redesign needs" - so the decision
records the practice and closes the one path that contradicts it.

Trigger to reopen: a live, append-forever deployment where rebuilding from raw
pages stops being cheap. At that point a `parser_version` column and a stated
migration rule replace this convention, in the same release.


## D-014. The attention budget is removed; a lift floor takes its place
Date: 2026-08-09. Status: adopted, superseding D-007 and D-008

**Decision.** The two alarms per week limit is removed. It is no longer a gate
condition, no longer a constant in `mavo/baserate.py`, and no longer an
allocation refused at policy construction. The gate keeps three conditions:
recall at or above 0.90, **the lower bound of lift at or above 1.5**, and a
one-sided Fisher p at or below 0.05. The alarm rate is still computed and still
printed, labelled as measured and not gated.

**Reasoning, in the operator's words and not softened.** The budget encoded an
assumption about how a recipient behaves at a given notification frequency, and
nobody had measured it. Users who care will leave the tool on and moderate the
push settings themselves; users who do not will mute it and open it when they
are worried. Modelling that behaviour from an armchair and then hard-coding the
model as a refusal is the same error this project refuses everywhere else: a
plausible mechanism, encoded before measurement.

**What the budget was accidentally doing, and what replaces it.** With the
alarm-rate condition removed, a rule firing on every campaign night has perfect
recall and a p-value of 1e-03, so it passes on the two remaining conditions
while telling the recipient nothing they did not have from the calendar. The
budget had been serving as an accidental proxy for "the firing must carry
information". The lift floor states that directly, and states it at the *lower*
bound of the precision interval rather than the point estimate, because with a
dozen positive events a point lift moves by a factor on one night either way.
On the measured scenarios: a rule firing on 57% of nights reaches a lower bound
of 1.01 and fails; on 30% it reaches 1.92 and passes; on 14% it reaches 3.70.

**What was lost, stated plainly rather than argued away.** Alarm fatigue as an
attack surface is no longer refused by construction. An adversary able to
induce firings can no longer be stopped by a rate condition; what remains is the
poison check, the lift floor, and the recipient's own notification controls. The
author considers this an acceptable trade because the removed control rested on
an unmeasured number. This paragraph exists so that a future reader can weigh
that trade rather than discover it.

**Measured consequence, recorded rather than tuned.** On the adversarial
synthetic history, `R1-border-active` now passes the gate at 2.52 alarms per
week with a lift lower bound of 1.69. Through 0.7.x nothing passed. The margin
over the floor is thin, and the history is synthetic, so this is a statement
about the machinery and not about the world.

**What would change this.** A measurement. If mute and unsubscribe rates are
recorded once the channel exists and show that recipients disengage above some
frequency, that frequency returns as a condition with a number behind it. The
successor to T11 is that measurement rather than two conversations.


## D-015. The tool reports a picture; it does not predict a crossing
Date: 2026-08-09. Status: adopted

**Decision.** The product is a real-time situational report about the threat
picture on the Ukrainian side, with area resolution and distance to the Polish
border. Predicting a crossing is out of scope, permanently, and no output may be
phrased so that a reader can mistake one for the other.

**Reasoning.** A crossing is the outcome of processes none of the available
feeds observe: interception, where debris of an intercepted munition falls,
navigation failure, and an adversary's choices minutes earlier. A predictor
trained or tuned against roughly a dozen positive events would be fitting to
noise generated by mechanisms it cannot see, which is the failure this project
was founded on refusing. Reporting what is happening now, faster and more
completely than anything else available to a private person, is both achievable
and useful, and it is what the observation of 30 July showed to be missing.

**The figure this decision originally cited was wrong, corrected 2026-08-10.**
It said the episode lasted thirteen minutes. Checked against reporting: the
object was detected in Polish airspace at 03:40 and disappeared from radar at
03:46, six minutes later, near Tarnawa-Kolonia in Lubelskie `[reported;
Dowodztwo Operacyjne RSZ via Polish press]`. No source found supports thirteen.
The number had been carried in this repository unsourced since the decision was
written.

**The correction strengthens the decision rather than weakening it.** Six
minutes is less room, not more, and the same reporting supplies something the
decision only asserted: Ukrainian fighters were pursuing the missiles up to the
Polish border and their radar signature was hard to separate from the missiles
themselves, which delayed identification. That is the mechanism D-015 names as
unobservable, described from the other side by the people who were watching it
happen.

**What this changes, and it is more than wording.** The dozen crossings stop
being the target variable, so T28 stops blocking and the corpus no longer needs
to be long enough to contain them. The 57% base rate stops being the number to
beat. The gate, with recall, lift and Fisher, applies to an alarm class alone,
if one is ever built; the reporting tier is judged on correctness, latency and
completeness, all measurable on the corpus in hand. Area resolution stops being
a supporting gazetteer and becomes the core of the product (D-016).

**What would change this.** Evidence that a specific, mechanically explicable
precursor is observable in the feeds and precedes crossings, pre-registered and
tested on data it did not generate. Not a correlation found by searching the
same series.

### D-015, revision 1. From reporting instrument to warning infrastructure
Date: 2026-08-10. Status: adopted. The text above stands as the record of the
earlier position; this revision supersedes its framing and not its boundary.

**Decision.** MAVO is designed as an element of warning infrastructure rather
than solely as a situational reporting instrument. The design target is to be
the best available warning channel on the interval *before* a potential
crossing, judged on its own merits rather than against what the sirens, the RCB
text alerts or the RSO application do. Good situational awareness is the
product; latency is a property of it, not an enrichment of it.

**What does not change, and it is the part that matters.** The epistemic
boundary above holds in full. MAVO does not predict crossings; the 0 of 22
result stands, and no output may be phrased so that a reader can mistake a
report for a prediction. Being a warning channel means delivering the Ukrainian
picture faster and more legibly than the alternatives, not claiming to know
what crosses. `docs/FEED-SPEC.md` section 6 says sirens remain the fastest
channel to a sleeping person; that describes a different interval, after a
crossing and inside Poland, and is not in tension with this revision.

**What changes.**

1. **Silence becomes a liability rather than a gap.** A reporting instrument
   that goes quiet has missing data. Warning infrastructure that goes quiet is
   telling its reader the sky is calm. Heartbeat, staleness on the face of the
   output, and an explicit blind state move from backlog to core requirement.
   `docs/FEED-SPEC.md` section 4 was written about the Polish feed that does
   not exist; it now applies to this project's own output.
2. **Latency becomes a measured property end to end**, from channel post to
   state to rendered page. T39, T40, T41 and D-018 move from a backlog thread
   into the core. The MTProto latency claim in T41 stays
   `[inference, unmeasured]` until it is measured: infrastructure does not get
   to assume its own speed.
3. **T11 is a blocker rather than a formality.** Two conversations with
   recipients is the floor before shadow mode, not a box to tick.
4. **T6 escalates from a September date.** The distance between what the tool
   claims and what a reader does with it at half past three is a design
   surface, not a legal afterthought.
5. **Public framing follows.** Once this ships, no description of the project
   as pure reporting is accurate. The notifications sentence removed from the
   LinkedIn draft is a temporary hedge to revisit rather than a settled
   position.

**Reasoning.** Stated by the operator on 2026-08-10: sirens fail by reach and
audibility; machine data fails differently, by a silence that looks like calm.
That asymmetry is the one this repository documents about itself (F69, and
FEED-SPEC section 4), so accepting it as a design constraint is consistent
rather than novel. Designing to be best-possible on the pre-crossing interval
is the honest version of what the project was already doing, and the
reporting-instrument framing was in part a hedge against a responsibility now
explicitly accepted.

**What would change this.** T11 surfacing recipients who treat the output as a
take-cover signal despite the framing, which would reopen whether this posture
is tenable without institutional backing. A regulatory development making an
unofficial warning channel untenable for a private operator in Poland. Or
shadow-mode measurement showing end-to-end latency cannot in fact beat the
channels this means to precede, in which case the claim is withdrawn from the
framing rather than softened in it.

## D-016. Geocoding is a versioned file, not a service call
Date: 2026-08-09. Status: adopted

**Decision.** Area resolution uses the Ukrainian state administrative register
(KATOTTG, КАТОТТГ, successor to KOATUU) as a file in the repository, joined to centroids
and boundaries from OpenStreetMap. Distance from each area to the Polish border
is computed once, offline, and stored as a column. No geocoding API is called at
runtime, by this or any other provider.

**Reasoning.** A commercial geocoding API would produce the same numbers and
would add three things this project refuses: a runtime dependency and an API key
in the warning path, a rate limit on the one path where latency is the product,
and a third party who learns which rajons a Polish user is asking about at three
in the morning. A file has none of those, is auditable, is diffable, and works
with the network down, which is the state the tool most needs to survive.

**Practical shape.** The register gives the hierarchy hromada, raion, oblast
with stable codes, which is exactly the mapping the channel's wording needs
(F23: the shipped table keyed on oblasts while the channel emits the smaller
units). Distance to the border is a precomputed scalar per area, so a message
becomes "Yavorivskyi rajon, Lviv oblast, 34 km" without a single network call.

**What would change this.** Nothing about convenience. Only a demonstration
that the register is unusable for the wording the channel actually emits, which
is an empirical question the design window can answer.

## D-017. The channel is consumed at its own pace, under one identity

Date: 2026-08-09. Status: adopted

**Decision.** MAVO consumes the Telegram channel from one address, under one
identity, at a rate it can state publicly. Rotating IP addresses, distributing
requests across proxies, or otherwise obscuring the consumer from the source in
order to raise throughput is refused. Rejected while re-collecting the corpus
after losing it (F68), when the question "could we stress-test the limit
anonymously" was the obvious next thought.

**Reasoning.** Three, in ascending order of weight.

It would measure the wrong thing. The question worth answering is not where the
limit is but whether the requirement sits below it, and the requirement is one
poll every two minutes (T39). Probing for a ceiling we do not intend to
approach is looking for a block.

It would make availability depend on concealment. A warning system whose feed
survives only while its consumer is unrecognisable to its source has a
dependency it cannot supervise, cannot document, and cannot hand to anyone else
to operate.

It would cost the argument. `docs/FEED-SPEC.md` asks Polish institutions for a
feed that is public, unauthenticated and honestly consumable, and it rests on
the observation that the Ukrainian channel could be verified rather than taken
on trust. A project that simultaneously rotated addresses to extract more from
someone else's preview page forfeits the standing to ask.

**What would change this.** Not throughput. Only a demonstration that ordinary,
identified consumption at the required rate is refused *and* that no faster
interface exists - and the second half is already false, because MTProto is a
push interface and is the answer to the latency question anyway (T41).

## D-018. Collection does not scale; delivery does

Date: 2026-08-09. Status: adopted

**Decision.** The collector runs as exactly one process on one always-on host
that the operator controls (T25). Moving it to cloud infrastructure is a
decision about *availability*, not about throughput, and it is taken on those
grounds or not at all. The scalability question belongs to the delivery side and
arrives with M2, when the number of recipients stops being one.

**Reasoning.** One channel, one stream. A second collector instance adds no
throughput: it doubles the request rate against a source this project is
deliberately careful with, and it produces two copies of the truth about one
window that then have to be reconciled. Under the push interface (T41) it is
starker still, since that is a single long-lived connection under a single
identity and replicating it is meaningless.

What genuinely fails today is uptime, and it failed visibly during the corpus
re-collection: a laptop taken out of a clamshell stand is an outage, and in a
log an unplanned one is indistinguishable from a gap in the channel. That is
the argument for a host, and it is sufficient on its own.

The side that does scale is delivery. `docs/MOBILE.md` already records that an
ntfy instance serving one operator is a container while the same instance
serving an open subscriber list is a service with an availability target, which
would be the first component here to have one.

**Consequence for T39, and it is not optional.** The two successful backfill
runs went out over a residential connection. Data-centre address ranges are
treated differently by most anti-bot layers, so moving the collector to cloud
infrastructure changes the consumer's profile and **invalidates both
observations**. The tolerated-rate ladder restarts from five minutes on the new
address; it does not continue. Recorded here because the alternative is somebody
migrating the host and assuming the measurement travelled with it.

**What comes with the host, into `docs/DEPLOYMENT.md` before the move rather
than after.** An MTProto secret on someone else's machine, tier-1 corpus data on
someone else's disk, and a Telegram identity linked to the operator administered
remotely. None is a blocker; all three are things to write down first.

**What this does not license.** Being in a cloud is not an argument for moving
the alarm path onto managed push. The constraint in `docs/MOBILE.md` is
infrastructure the operator controls, which a VPS satisfies as well as a box
under a desk; FCM and APNs are a third party on the path that wakes a person,
and that is a separate decision with separate reasoning.

**What would change this.** A measurement showing that one collector cannot keep
up with the channel, which the window arithmetic currently says is not close, or
a second independent signal (ADS-B, T20) whose collection genuinely parallelises
because it is a different source rather than a second reader of the same one.

## D-019. ADS-B visibility of military aircraft: measured, aggregated, published
Date: 2026-08-10. Status: adopted

**Decision.** MAVO consumes OpenSky Network state vectors for the western box
(latitude 48 to 52, longitude 22 to 27) and may publish an aggregate count of
transmitting military aircraft in the report and on the site. Raw vectors -
positions, callsigns, ICAO24 addresses - stay in the offline measurement layer
and are not published.

**Reasoning.** ADS-B is voluntary emission. An aircraft broadcasting on 1090 MHz
has chosen to be visible, and an operator that wants silence switches the
transponder off, which is routine practice. Aggregating public emissions is
standard and openly practised OSINT; this project adds no collection capability
and no datum unavailable to anyone with a receiver. During a war, logistics
activity at a hub is part of the situational picture a reader near the border
is entitled to see.

**The counterargument, recorded and rejected.** Raised in review on 2026-08-10:
a Polish-language threat-awareness site aggregating "ISR active over
Podkarpacie now" lowers the access threshold to information about defensive
assets, which inverts the argument this project makes in `docs/FEED-SPEC.md`
section 5, where the information defended was already broadcast by siren.
Rejected on the grounds above. The aggregate-only publication form is kept as a
hedge rather than as an admission that the objection holds.

**Semantics of the published figure, which is the load-bearing part.** The
count is a lower bound on *transmitting* aircraft and not a measurement of
activity. A high number means something; a low number means nothing, and
transponder silence plausibly correlates with exactly the situations a reader
would most want to know about [inference from operational practice,
unmeasured]. The field carries that framing in itself rather than in a
footnote. A zero rendering as calm would be this repository's founding failure
wearing a new coat.

**Preconditions before the field ships.** Sampler measurement across at least
three nights, one of them with a western-Ukraine alert, establishing the base
rate, its variance by hour, and the frequency of a null response. A schema
version bump on `state.json`, because FEED-SPEC section 3 property four is a
requirement this project wrote for others and therefore owes its own consumers.
And no participation in any score: the figure is reported, never weighed, the
same separation applied to the 96.5% of front-line traffic.

**What would change this.** A request from a Polish or allied institution to
withhold the field. Evidence that the aggregate is being cited as
targeting-relevant in a way raw trackers are not. A change in OpenSky's terms
restricting redistribution of derived aggregates. Or a measured base rate so
low that the field carries no signal, in which case it is dropped for being
uninformative rather than for being dangerous.

## D-020. The contract file is written by the producer, not inferred by the consumer
Date: 2026-08-10. Status: adopted

**Decision.** MAVO writes `state.json` itself, through `mavo report --json`.
The schema lives in `mavo/report.py` and is exercised by this repository's own
gate. The companion site reads that file and nothing else: no import of
`mavo`, no traversal of the event store, no knowledge of the domain types.

**Reasoning.** The site was built with an adapter that imported MAVO, walked
its store and read attributes off its domain objects, and the binding was
honestly labelled `[inference]` because it had never run against the package.
Its own pre-flight tool exists to discover which attribute names are wrong.
That arrangement puts the contract in the hands of the party that cannot check
it: a rename in `AreaRef` passes MAVO's gate, ships, and breaks the site
silently, at a moment nobody is watching a web page for regressions. Ownership
belongs where the checking is. The producer publishes a file with a schema
version in it; the consumer validates that version and refuses what it does
not understand.

**This is also what `docs/FEED-SPEC.md` asks of everyone else.** The
specification demands a public feed with codes rather than prose, both
transitions, a versioned schema and a heartbeat. Consuming our own output
through an inferred adapter, while asking a ministry for a versioned schema,
would be arguing a case this project does not follow. The `state.json` in
section 5 of `SITE-ARCHITECTURE.md` and the payload in `mavo/report.py` are
now the same artifact, written once.

**What this costs.** The site's adapter and its MAVO-introspection checks
become dead code and should be deleted rather than left as a second path. Two
readers of one contract is how the schema drifts.

**What would change this.** A consumer needing a projection MAVO has no reason
to compute, which would be an argument for a second exporter rather than for
an adapter reaching into the store. Or a measurement showing the file write is
a bottleneck under load, which the window arithmetic says is not close.

## D-021. One review per major release, and the ones that never got one are named
Date: 2026-08-10. Status: adopted

**Decision.** A review is written for every **major** release, meaning a change
to the second version component: 0.19.x to 0.20.0.0 needs one, 0.20.0.0 to
0.20.1.0 does not. `tools/docs_audit.py` fails the gate on a major release with
no file in `docs/reviews/`, and the releases that shipped without one are a
frozen list in that check rather than a date cutoff.

**Reasoning.** Four documents said this repository files one review per
release. It had filed nine for fifty. The rule was not being broken by
carelessness: reviews kept being written, and kept landing in session artifacts
outside the tree, so the practice continued while the record of it stopped
(F79). At five releases in an afternoon, one per release is a rule nobody can
follow, and a rule nobody can follow is not a stricter version of this one, it
is an absent one wearing a stricter one's language.

**Why a frozen list rather than a cutoff date.** A cutoff would silently absorb
the next release that skips a review, which is exactly how the first nineteen
accumulated. Adding a version to `UNREVIEWED` is an edit somebody makes on
purpose, in a file the gate reads, with a sentence in `docs/reviews/README.md`
saying why.

**What a review is, and what forbids writing them backwards.** A reading of a
tree by somebody who does not yet know what they will find. Three were filed
late at 0.20.1.0, unedited, each carrying a note saying when it was written;
that is legitimate because the reading happened. Producing a file now for
0.12.0.0 from the changelog would assert that something was examined when it
was not, which is the fabrication the rest of this apparatus exists against.

**What would change this.** A run of majors where the review finds nothing
three times running, which would suggest the trigger is wrong rather than the
practice. Or a move to release trains, where the unit worth reviewing stops
being the version number.


## D-022. A default argument may not select a superseded implementation

Sprint 7 replaced the oblast-stem area table with the register map and left the
old one behind `areas=None`. `probe()` - the whole live path - passed nothing,
so the product ran the superseded implementation for two sprints while the
repair sat one argument away (F90).

**The decision.** When an implementation is replaced, the old one is deleted in
the same release. A caller that has not been updated fails loudly or does the
new thing; it never silently gets the old behaviour. A `None` default that
means "use the version we stopped believing in" is the worst available option,
because it is invisible at every call site and reads as a convenience.

**Why not a deprecation warning instead.** A warning printed by a library into
a process nobody is watching is the same class of mechanism as the assertion
that failed here: it addresses a reader who is not there. Deleting the code
makes the compiler and the test suite the readers, and both are present.

**What this cost, stated so the cost is not forgotten.** Deleting `AREAS`
turned seven tests red, and repairing them meant rewriting three fixtures. That
work was not incidental to the deletion; it *was* the deletion doing its job,
surfacing the tests that had been written against the old implementation and
had been quietly passing ever since.

**What would reopen it.** A replacement that genuinely needs a migration window
- an external consumer on the old behaviour, which this project does not yet
have. In that case the old implementation stays reachable under a name that
says what it is (`classify_with_the_pre_sprint7_table`), never under a default,
and the name carries the release in which it goes.

## D-024. The event stream: two files, a twenty-minute window and a day

**Decision.** The contract gains an event stream at schema v3, published in two
places from one composition. `state.json` carries `events`, a twenty-minute
window of every transition, with `window_start` beside it. `feed.json` carries
the same shape over twenty-four hours. Both carry **all of Ukraine** and
**both roles**, `subject` and `continuation`. A cap of 5,000 events applies to
either window, with `truncated` in the payload when it binds.

**Why a stream at all.** `state.json` v2 carried the current picture and
seven-day counts and no history. A consumer cannot build a panel of what
happened tonight from a picture of now, however the page is written, and the
contract belongs to the producer (D-020), so the absence was ours to fix
rather than the site's to work around.

**Why two files rather than one longer window.** They have different costs.
`state.json` is re-read on every cycle and every open tab pays for it; a day of
history there is a recurring charge on a phone that may be on one bar during
exactly the night it matters. `feed.json` is fetched when a reader opens the
history and then obeys ordinary HTTP caching. Measured against the same budget
as the geometry: roughly 800 events a day is about 18 KiB gzipped, 1.2 seconds
on 120 kbit/s once, against 0.3 KiB per cycle for the short window.

**Why twenty minutes and not sixty.** Operator's decision, 2026-08-12. A dead
collector empties the panel three times faster, and the panel emptying is a
signal the page exists to deliver. The cost is that a device asleep for longer
than the window cannot distinguish a gap from a quiet stretch, which is why
`window_start` is published rather than left to be derived: the consumer
compares it against its own last successful read and refuses to render
continuity across a hole.

**Why all of Ukraine, and not the west.** The first draft filtered to the eight
western oblasts on a bandwidth argument. Measured, that argument was weak:
1.2 seconds once on the worst line this project designs for. The stronger
reason against filtering is that a quiet twenty minutes in the west during a
night when the east is burning is a different fact from a quiet night, and a
reader near the border is entitled to both. `counts_24h` splits west from rest
so the page can say which it is.

**Why both roles.** One message can clear an area and list five others as still
under alert: one `subject`, five `continuation`. A stream carrying only
subjects would drop the five areas that are still dangerous. This repository
has already made that loss once, in the 4,064 continuation areas discarded
before T37, and F82 is the same family.

**Why the cap is 5,000 rather than 200.** The first proposal said 200, on a
figure of "a dozen transitions a day". That figure described **western** areas
while the stream carries **all** of Ukraine: two denominators for one number,
the shape of T49. Measured: production ingested 27 events in 97 minutes on
2026-08-11, which is about 400 a day, and the per-message estimate over the
corpus gives about 800. A 200-event cap would have bound every single day,
which makes it a window with a misleading name and makes `truncated`
permanently true and therefore useless. At 5,000 the cap binds only above six
times anything measured, so `truncated` firing is itself a measurement.

**What would reopen it.** `truncated` going true, which turns the cap from a
safety net into a design parameter and means the window needs re-thinking
rather than raising. Or a measurement showing consumers fetch `feed.json` far
more often than the design assumes, which would collapse the cost argument for
the split.

## D-026. Beta stops depending on anyone asking for it

**Decision.** The beta definition in `docs/MVP.md` loses its middle clause.
Beta is the reporting instrument, live, with its correctness and latency
measured and published. Whether anyone has asked for it no longer bears on the
version number, and the blocker row for it is gone from the readiness table.

**Reasoning.** The clause was written when the only imagined delivery was a
push to two named phones, and in that world it was the same thing as consent.
It is not the same thing now. The site has been publicly reachable since
2026-08-12; who visits it is not a property of the instrument, is not
controlled by this repository, and does not shrink by writing code. Asking
permission to exist and being correct are different questions, and only the
second is what a version number should turn on.

**What did not change, and this is the part worth reading twice.** T11 still
gates **push delivery**. Waking somebody's phone at three in the morning
requires that they asked; a page they chose to open does not. The two were one
clause because the project once had one delivery path, and separating them is
the whole content of this decision. `docs/MVP.md` section 3 keeps the
requirement where it belongs, and the README keeps saying that recipients are
gated by T6 and T11.

**What stays in the way of beta.** Correctness measured on western areas
(T36), and end-to-end latency as a distribution rather than as fetch time per
poll (T40). Both are properties of the thing rather than of its audience, and
neither is close.

**What would reopen it.** A delivery path that pushes rather than waits,
at which point the consent question returns to the definition, because it is
then a property of what the instrument does rather than of who happens to read
it.


## D-027. The poll interval goes to thirty seconds

**Decision.** The channel is polled every 30 seconds rather than every 120,
and the report loop follows at the same cadence. `--interval` defaults to 30.

**What the change buys.** Two things, and the second matters more.

The obvious one is freshness: the floor on channel-to-render latency was half
the poll interval on average, so it falls from about 60 seconds to about 15.
On a page whose subject is announced in seconds, that is not a rounding error.

The one that decided it is **the cost of a missed poll**. The collector fails
on roughly one attempt in eight, measured, and consecutive failures happen: the
longest observed gap between successful reads was 7.0 minutes against a
600-second staleness threshold, leaving three minutes of margin rather than the
eight an independence assumption predicted. At 30 seconds the same run of two
failures costs 90 seconds instead of 390, and the margin stops being the thing
standing between this page and a degraded state nobody has ever watched it
enter.

**Why this is not rude to the source.** Measured on 2026-08-12: ten requests
in fifty seconds all returned 200 with a median of 0.24 s, a rate twenty-six
times more aggressive than the interval this decision replaces and five times
more aggressive than the one it introduces. That is evidence about a burst
rather than about a sustained rate, and the difference is stated rather than
glossed: a limiter that tolerates a burst can still act on a sustained
quadrupling.

**How we will know if it is.** T55 shipped at 0.26.0.0, so every refusal now
carries its elapsed time and exception class. A source that starts throttling
produces fast refusals with a recognisable shape, and the journal will say so
within a night. **The unreachable rate is the number to watch: if it rises
after this change, this decision caused it.** That is the measurement that
would reopen this entry, and it is available without any new work.

**What was deliberately not done.** No retry inside a poll, and no change to
the ten-second timeout. Both would mask the symptom T39 is still chasing, and
the interval change is defensible on its own terms while a retry would confuse
two questions.

**Correction, 0.28.1.0 (F98). The arithmetic above understates the cost of a
failure, and the decision survives the correction with a smaller margin than it
claimed.** Two errors, one in this repository and one on the host.

The ten-second timeout was ten seconds *per socket operation and per resolved
address*, not per attempt: a failed collection was measured twice at 20 seconds
on 2026-08-13. F98 makes the number a deadline for the whole fetch, so from
this release the figure the paragraph above uses is the figure the code
enforces. It was not, when the paragraph was written.

The second error is in the unit file rather than here, and it is
[reported, from the production host, not reproduced in this repository]:
`OnUnitActiveSec` measures from activation, so a failed run displaces the
following cycle by its own duration, and `AccuracySec` defaults to one minute,
which systemd may spend coalescing wakeups. Start-to-start intervals were
60, 37, 53, 33, 37, 37 and 33 seconds against a nominal 30 plus 5 of jitter.
At a 120-second interval this was invisible; at 30 it is the dominant term.

**Consequence for the decision.** A run of two failures costs more than the 90
seconds stated above, and the margin against the 600-second staleness threshold
is correspondingly smaller. The decision still holds - 90 or its corrected
value are both far below 390 - but the number in it was derived rather than
measured, and this entry should carry a measured cadence once the host has run
one uninterrupted hour with `AccuracySec=1s` in place. **That measurement is
the outstanding item on this decision**, and until it exists the margin here is
an estimate, not a bound.

**The outstanding measurement, taken 2026-08-14. This entry no longer rests on
an estimate.** [measured, on the production host, one uninterrupted hour]

`AccuracySec=1s` was applied to `mavo-collect.timer` and confirmed in place
(`systemctl show` reports `AccuracyUSec=1s`). One hour of the journal, read
after the change:

| | Start-to-start interval, nominal 30 s + 5 s jitter | n |
| --- | --- | --- |
| Before | 33, 37, 37, 37, 53, 60 s | 7 intervals, 2026-08-13 08:53-08:58 |
| After | 31 s ×20, 32 ×21, 33 ×24, 34 ×18, 35 ×23, 36 ×1 | 107 intervals, 2026-08-14 09:00-10:00 UTC |

Mean after: 33.06 s. Spread fell from 27 s to 5 s. The distribution is flat
across 31-35 with a single value at 36, which is the shape `RandomizedDelaySec=5`
predicts, and its theoretical mean is 32.5 s; the +0.56 s residual is
[inference] attributable to process spawn, against poll latencies of 0.29 to
0.60 s measured the previous day.

**Confirmed at twenty-four times the scale, 2026-08-17.** [measured, on the
production host, 24 hours] n=2619 start-to-start intervals: min 30.06, p50
33.00, p90 35.00, p99 35.01, **max 36.06** against the configuration's
theoretical ceiling of 36 s. The one-hour figure above was not a lucky window,
the mean is unchanged at 33.0, and **the caveat attached to this entry - that
the margin is an estimate until a measured cadence exists - is discharged.**
Method and units are in `docs/DEPLOYMENT.md`, which carries the date the host
was read.

**What this settles.** The hypothesis written into the drop-in was that
`AccuracySec`, rather than the duration of the run itself, dominated the
jitter. It did. Had the after-distribution still carried a tail near 50 s, the
mechanism in the paragraph above would have been wrong and this entry would
have needed rewriting rather than closing.

**Two facts that came free with the same reading.** 3600 / 33.06 = 108.9 and
108 polls were recorded, so the hour has no missing cycle [measured]. No
interval exceeded 36 s, so no poll in that hour hit a timeout, unlike the
window the day before which contained a 20.12-second failure and the 60-second
gap that followed it [inference from the interval distribution].

**The margin is now a bound rather than an estimate**, for this cadence on this
host. It stops being one if the interval changes, if `RandomizedDelaySec` is
removed, or if an hour appears with intervals above 40 s that no long-running
poll explains. The unreachable rate named earlier in this entry remains the
measurement that would reopen the decision itself.

**Provenance note.** The before-distribution was not instrumented for this
purpose. It was recovered from a journal excerpt pasted while checking
something else, which is why it has n=7 and the after-distribution has n=107.
An old behaviour already sitting in a log is cheaper than instrumenting for it
and cannot be contaminated by knowing what the change was meant to do; worth
looking for one before changing any timing in this project again.

## D-028. The ADS-B sampler: sixty seconds, raw vectors, and a record of every attempt
Date: 2026-08-14. Status: adopted

**Decision.** T42's sampler polls OpenSky `/states/all` over a box around
Rzeszow-Jasionka once every 60 seconds, stores **raw state vectors and never
derived landings**, keeps 8 days, and writes one row per poll attempt beside
the observations. It runs on `vm-mavo` as a separate unit, user and store, and
is not in this tree (`docs/DEPLOYMENT.md` section 2 says why).

This decision is about **collection**. D-019 governs publication and is
unchanged by it: the aggregate-only rule, the lower-bound semantics and the
preconditions all still hold, and nothing here brings a field closer to the
page than D-019 already allows.

**The box is not D-019's box.** D-019 samples the western box, latitude 48-52
and longitude 22-27, for transmitting aircraft over western Ukraine. This one
is latitude 49.75-50.47, longitude 21.35-22.69, roughly one square degree
around the airport, and it extends west of longitude 22 where D-019's does not.
Two boxes for two questions, stated here so a later reader does not merge them
into one dataset.

**Why raw vectors rather than landings.** Deriving a touchdown from ADS-B is a
guess that will be rewritten after the first week of real data, and an
interpretation can be recomputed over stored vectors any number of times while
an hour that was never polled does not come back. Writing the interpretation
first would have fixed a guess into the only record that exists.

**Why 60 seconds and not 300.** Credits are not the binding constraint: 1,440
of a 4,000-per-day allowance, and unused credits do not carry over, so a longer
interval saves nothing that can be spent later. The binding constraint is that
an approach through the box lasts roughly five minutes, so a 300-second
interval samples the phenomenon at its own period and yields one point per
approach or none. Aircraft that transmit intermittently would then be dropped
**selectively rather than randomly**, and that subset is the one with
diagnostic value. Over-sampling can be thinned at read time; under-sampling
cannot be undone. [inference, from approach speed and box size; the first week
either supports it or does not]

**Why 30 seconds was not chosen either.** 2,880 of 4,000 leaves 28% for retries
and restarts. Exhausting the allowance mid-afternoon would produce a hole whose
shape is indistinguishable from an outage, which is the failure this project is
built against.

**The attempt log, which is the load-bearing part.** A `polls` table records
every attempt, its HTTP status, its result count and whatever the server said
about remaining credits. Without it, an hour in which nothing was observed and
an hour in which the sampler was dead are the same empty set in storage, and no
care at rendering time recovers a distinction that was never written. The count
of results is **null for a failed poll and zero for an empty one**, and a
regression exists whose data can tell those apart, because a schema that cannot
represent the difference collapses it back at the first timeout. This is
`docs/FEED-SPEC.md` section 4 applied to this project's own consumption rather
than asked of somebody else, and it is written up there as property nine.

**Interval is a coverage parameter, not a setting.** Changing it mid-window
makes that window's sampling density non-uniform, and any chart drawn across
the seam has to say so rather than average over it. The `polls` table records
real timestamps, so achieved cadence is measurable rather than asserted; D-027
is the precedent for why that matters.

**What this does not become.** Not a drone-tier source. The premise that it
might be is recorded as false: Shahed-type munitions and cruise missiles carry
no transponder, and no sampling rate changes that. What is observable is the
operating intensity of a logistics hub, reported and never scored (D-019, T42).

**Cost per call is unmeasured at the time of writing.** The published allowance
is 4,000 per day and a small box is the cheapest bracket, but whether
`x-rate-limit-remaining` is returned on this endpoint has not been read from a
response yet. Until it is, the budget arithmetic above is [inference] and the
60-second choice is defended by resolution alone.

**What would reopen this.** The first week showing that adjacent samples add
nothing, in which case 120 or 300 seconds is right and the seam is documented.
A measured cost above one credit per call, which changes the arithmetic. The
deliverable narrowing to hourly density with no aircraft-level classification,
which removes the resolution argument entirely. Or the free-trial expiry, which
is a harder date for this collector than for anything else in the project: the
alert store is reconstructible from `data/raw` and from the channel, and a
rolling window of observation is reconstructible from nothing.

## D-029. The API's `type` is a category of alert, not a means of attack
Date: 2026-08-14. Status: adopted

**Decision.** `api.ukrainealarm.com`'s `type` field will not be used to resolve
`ThreatKind`, and no `ThreatKind` member will be added because that API has a
corresponding category. The field is recorded, mapped and reported by
`tools/api_kind_compare.py`; it reaches nothing else.

**What the field is.** Five categories: air alert, artillery, street fighting,
chemical, radiological. [reported, 2026-08-14, from three independent
descriptions: Ajax Systems' account of the Air Alert app it built and which
feeds this API, the Home Assistant integration's sensor list, and the
alerts.in.ua client library's typed accessors. Not [measured]: no response from
this project's key has been read, and `tools/api_kind_compare.py` prints the
returned vocabulary precisely so that this entry can be upgraded or reopened.]

**Why it cannot answer the question.** `AIR` covers a drone, a glide bomb, a
cruise missile, a ballistic missile, a MiG-31K takeoff and a threat from the
sea, under one value. **The single question a reader has - what is coming - is
exactly the one the category does not answer.** `ThreatKind` comes from a
different stream entirely: the channel's own declaration messages, which the
API does not model in any field.

**How the mistake was made twice, which is the part worth recording.** A
category and a kind have the same shape - a short enum hanging off an alert -
so the field reads as an answer. This project planned work on that assumption
and then wrote a recommendation on it, both before anybody read what the values
mean. Neither error was caught by reasoning; both were ended by reading a
description of the vocabulary. **The fixtures made it worse rather than better:**
all five in `tests/test_sprint13.py` use `"type": "AIR"`, a value invented by
whoever wrote them. That they happen to be right is coincidence, not
verification, and a suite full of one invented value looks exactly like a suite
full of measured ones.

**On the members that were asked for.** CHEMICAL, NUCLEAR and URBAN_FIGHTS get
no `ThreatKind` member here. The criterion is the one `ThreatKind.ARTILLERY`
states about itself: a member exists when **the channel names the thing and the
schema cannot hold it**, which is what F71 measured before 0.19.3.0 - messages
rejected whole for want of a member. Whether this channel names chemical,
radiological or street-fighting threats is **unmeasured**, and it cuts both
ways: if it does not, the members would be unreachable and the site would carry
legend entries for categories it can never draw; if it does, those messages are
being discarded today and this is a live defect rather than a feature request.
A corpus count decides it and has not been run.

**What must not follow from this entry.** That the API is useless. Its two
purposes stand and are why the adapter exists: end-to-end latency for T40, and
area coverage against the pattern table. Neither needs the `type` field.

**Reopen if:** the returned vocabulary contains a value outside the five;
the provider documents a sub-type or a free-text description beside the
category; or a corpus count shows the channel naming a threat this schema
cannot hold, which reopens the enum question on its own terms rather than on
this API's.

**Amendment, 2026-09-04, not a reopening.** The Home Assistant integration
this entry cites lists seven values, not five: `UNKNOWN` and `INFO` sit beside
the five above `[reported, from the integration's own constants; the
vocabulary returned to this key remains unmeasured]`. The entry stands - none
of the seven names a means of attack - but the adapter that became primary
under D-040 folded any string outside its three rows into UNKNOWN by default,
which would have rendered an informational message as an alert. 0.52.0.0
lists `INFO` as not an alert and names every other unknown string (T83). The
reopen condition is unchanged and is now observable: the recap and
`feed_attempts.detail` carry the strings, so a value outside the seven will be
read, not inferred from a reader's question.

## D-030. A task identifier is issued by reading the file, never from memory
Date: 2026-08-14. Status: adopted

**Decision.** The next `T<n>` is `1 +` the highest number present in `TODO.md`,
read from the file in the same session that writes the entry. Precedence
resolves a collision: the entry that held a number first keeps it, and the
later entry is renumbered together with every reference to it.

**Class.** The same mechanism as a version typed at tag time: a value issued
from memory rather than derived from the artefact it must be unique within.
Three identifiers were each issued twice, one holder months old and one opened
in 0.32.x.

**Why it survived.** The index check counted entries and compared totals, and a
count is blind to identity. Completeness and uniqueness are different questions
and only the first had a check. The cost was realised before it was noticed:
`docs/DEPLOYMENT.md` tracked one `T57` while the changelog closed a different
one, so a sentence naming a task named two.

**Enforcement.** `check_identifiers_are_unique` in `tools/todo_index.py`, wired
into `--check` before the index comparison, because a colliding identifier
makes every later message ambiguous. Verified red against the collision as it
stood and green after the rename.

**What this enforcement does not cover.** The entry regex is `^## (T\d+)\.`,
so a suffixed identifier is invisible to it and a collision between two `T8a`
entries would pass. Named here rather than left implicit, and tracked as T62.

**Reopen if:** an identifier is issued by any means other than reading the
highest number from the file; or a collision is found that the check did not
stop, which means the check's parser and the file's headings have diverged.

## D-031. The collector runs as a systemd timer and a oneshot unit on a Linux VM

**Decision.** MAVO's collector runs on `vm-mavo`, an e2-micro in
`europe-central2-a`, as `mavo-collect.service` (`Type=oneshot`, `User=mavo`)
triggered by `mavo-collect.timer`. Supervision is systemd's: the timer owns the
cadence, the unit owns one poll, and neither owns a loop. The same shape runs
`mavo-push`; `mavo-report` and `mavo-adsb` are long-running units.

**This decision was made by deploying it on 2026-08-11 and is being recorded on
2026-08-17.** T25 asked which host the daemon lives on and carried status
`decision` for six days after the question had been answered by an operator
typing `systemctl enable`. Writing it down now is not bookkeeping: an
unrecorded decision cannot be reopened, because nobody can say what it was.

**Why a timer and a oneshot rather than a daemon**, argued after the fact and
therefore stated as such:

- **A crash is a missed poll, not an outage.** The next timer trigger starts a
  fresh process. A long-running loop that dies stays dead until something
  notices, and the thing that would notice does not exist yet.
- **Attribution is free.** Every poll is its own unit invocation in the
  journal, with its own exit status, which is how the 366-versus-14 timeout
  comparison in `docs/DEPLOYMENT.md` was possible at all. A loop would have put
  the same information inside one process's log, which is the log F103 records
  as never having been written.
- **T25's own argument holds.** A laptop that sleeps writes a record whose holes
  look like quiet nights. A named systemd unit on a VM gives that attribution
  without a signed wrapper, a `KeepAlive` plist or a TCC-safe data directory.

**What this costs, and it is not nothing.** A oneshot per poll pays process
spawn 2,619 times a day; measured at roughly 0.56 s of the 33.06 s mean
interval, which is the residual D-027 attributes to spawn. It also means there
is no process holding state between polls, so anything needing cross-poll
state - a skipped-window count, a session's own cycle numbering - belongs to a
loop rather than to this unit.

**Corrected before this entry shipped, and the correction is F104.** The first
draft continued: *M0 is therefore a new unit, not a change to this one.* That
was inferred from `Type=oneshot` in the unit file without reading the CLI, and
it is wrong. **The loop already exists**: `mavo report --watch --json` runs on
this host as `mavo-report.service`, `publish()` has accepted a `log` since
0.23.0.0, and attaching the run log turned out to be one argument at one call
site. What this entry governs is the *collector*; the loop is a second
long-running unit that was already there and already the right place. The
distinction that survives is narrower than the sentence claimed: the collector
cannot carry cross-poll state, and nothing about the run log ever needed it
to.

**Reopen if:** a poll's work grows to where spawn cost is no longer a rounding
error against the interval; or M0 needs cross-poll state, in which case this
entry governs the collector and a second entry governs the loop; or the host
moves off GCP, which changes the supervision question rather than reusing this
answer.

## D-032. S9's window admits planned restarts of the report loop, and says how many

**Decision.** S9's exit criterion is amended while the window is running. It
now requires 72 hours of **uninterrupted collection** with every cycle
accounted for and every pause named with its cause, and permits **at most two
planned restarts of `mavo-report.service`**, each reported as its own segment
rather than absorbed into a single figure. `mavo-collect.timer` is untouched
for the duration: it produces the evidence and it feeds T40.

**Amending a criterion inside its own window is the shape this project treats
as a defect elsewhere**, so the reasons are stated rather than assumed.

- **The original number was declared, not measured.** "72 hours unattended"
  entered `docs/MVP.md` before the collector had run at all. It survives here
  because it has a defensible reading found afterwards - three nights is the
  minimum at which time-of-day separates from night-to-night variance, and
  ~8,640 report cycles put an upper bound of 3.5e-4 on the unexplained-gap rate
  by the rule of three - and neither of those was the reason it was written.
- **The decision is taken while it is free.** Nothing needs a restart today.
  A rule settled at the moment it becomes expensive is a rule shaped by what
  the author wanted at that moment, which is the rounding-up F102 describes.
- **The permitted restart does not threaten what the window measures.** The
  three things it must show are the latency distribution, the gap rate in the
  collector's cadence, and the `degraded` duty cycle. All three are properties
  of `mavo-collect` and of the store; a five-second restart of the consuming
  loop is visible in `run.jsonl` as a `sink.opened` line and is therefore a
  **named** pause rather than a hole.

**What is refused.** Restarting or reinstalling anything under
`mavo-collect`. That resets the window, with no argument available, because the
collector's continuity *is* the measurement.

**Honest note on the author's interest.** This amendment is convenient for the
rate of work, and convenience is a reason to distrust it. It is recorded with
that stated rather than left for a reader to infer.

**Reopen if:** a third restart of the report loop is wanted inside one window,
in which case the window restarts rather than the limit rising; or any restart
turns out not to be visible in `run.jsonl`, which would make "named pause" an
assertion rather than a record.
## D-033. Delivery is paced to composition, not to a fraction of it

**Decision.** `mavo-push.timer` runs at `OnUnitActiveSec=30` with
`AccuracySec=1s`, matching `mavo-collect.timer` and the report loop rather than
sitting at a multiple of them.

**The alternative was 60 s and it was not obviously worse.** Worst-case payload
age at the consumer would have been roughly 95 s, still under the 120 s the
consumer uses to decide whether its own reading is current, and it would have
doubled the connection count rather than quadrupling it.

**Thirty wins on the shape of the claim, not on the margin.** At 30 s the
property is an invariant a reader can check in one sentence: *every picture the
producer composes reaches the site.* At 60 s the property is a ratio, and a
ratio is a claim about two numbers that must both stay put. Either cadence
moving breaks it silently, which is exactly how F116 happened: the ratio was
one in four and nothing watched either side of it. An invariant survives a
change to one side by failing loudly; a ratio survives it by drifting.

**The cost, named rather than absorbed.** Accepted `mavo-push` connections go
from about 1,290 a day to about 5,760, so journald on `vm-site` grows roughly
fourfold. **Journald retention is unmeasured on both hosts**, which means this
decision spends a budget nobody has counted. That is accepted here as a task
rather than as an assumption; the sibling repository carries the same gap as
TA-09.

**What does not change.** The consumer's stream keys on the content of the
picture rather than on the file's timestamp, so delivering an identical
document does not wake a reader's tab, and the reload cost the consumer tracks
does not rise with this.

**What this decision does not touch.** `RandomizedDelaySec` on this timer. It
was not read in the session that made the change, so it is neither restated as
a fact nor adjusted on the strength of a document.

**Reopen if:** the 24-hour distribution after this change shows a p99 above
45 s, which would mean something other than the interval is pacing it; or
journald retention on either host turns out shorter than the window a
post-mortem needs; or the report loop's cadence moves, in which case this timer
moves with it rather than staying at 30 and re-earning the ratio this decision
refuses.
## D-034. The producer publishes whether it polled, instead of leaving the consumer to infer it

**The measurement this was waiting for.** `feed_state` is computed from the age
of the newest *event*, not of the newest successful poll, so a channel that is
quiet ages into `degraded` while every component is healthy. T65 blocked on the
duty cycle. It is **20.5% of cycles**: 4,051 `degraded` against 15,710 `ok`
over 19,761 `publish.cycle` records, 2026-08-17 to 2026-08-24 `[measured]`. The
daily spread is 13.2% to 32.8% over six full days, so no single figure
describes it and any sentence quoting one is quoting a mean over a range that
doubles.

**Decision: option 2, narrowed to one field.** The contract gains the age of
the last successful poll. Not a fourth feed state (option 1) and not poll
outcomes as rows in the store (option 2 as originally posed, which grows the
store by 2,861 rows a day and changes what the store is for).

**Why not option 3, which is cheapest and which this project would normally
take.** Option 3 was to leave the behaviour and change the sentence. It is
already implemented, by the wrong party: the consumer's `headline()` splits
`degraded` into "the source is quiet and our reading is fresh" and "something
on our side is not working", and it decides which by measuring **its own render
age** against a threshold. That is a heuristic reconstructing a fact the
producer holds and does not publish. It also failed for a fortnight without
anybody noticing, because the delivery cadence pushed the render age past the
threshold on a healthy pipeline (F116), and the consumer logged its half as
F-S45. **A downstream heuristic standing in for an upstream fact is the thing
to remove, not the thing to bless**, and blessing it in a decision entry would
make the accident permanent.

**What it costs and what it blocks on.** The field is cheap; the value behind
it is not, because `mavo collect` writes to `print` and has no sink, so nothing
in this repository currently knows when the last successful poll was without
grepping a journal (T71). **T71 is therefore a prerequisite and this decision
schedules it rather than assuming it**, which is the sequencing D-032 used for
the same shape. Adding an optional field to schema 3 does not break a consumer
that ignores it, so the contract version does not move under D-020.

**Reopen if:** the duty cycle falls below about 5%, which would make the whole
question small enough that option 3's concession is honest; or T71 turns out to
cost more than a fourth feed state would, in which case the two options are
re-compared on measured effort rather than on the shape of the claim.

**F107 closes with this**, having been the anecdote that opened it: eight
minutes on 2026-08-17 gave 13 against 5, which is 27.8% and sits inside the
measured daily range rather than outside it. The anecdote was directionally
right and was labelled as an anecdote, which is the only reason it survives
being quoted here.

## D-035. Tags stay unsigned, and the record says so rather than the reader guessing

**Decision.** Tag signing is out of scope. Every tag this repository has is
annotated and unsigned, and every tag it makes next will be, until something in
the reopen condition below changes.

**The state, measured 2026-08-17** across `v0.3.2.0`, `v0.20.0.0`, `v0.30.0.0`,
`v0.32.0.0` and `v0.32.4.0`: all annotated, none signed, no secret key on the
operator's machine, `user.signingkey` unset. `v0.39.0.1` was cut on 2026-08-24
under the same conditions.

**Why not start now.** A signed tag in the middle of an unsigned series is a
question a reader has to research rather than an assurance they can act on:
they must establish whether the earlier tags are unsigned because the practice
began later or because something failed. Starting badly is worse than not
starting, and this is a single-maintainer repository where a signature attests
to a key nobody has published or cross-signed.

**One claim from T65's entry is not repeated here, deliberately.** That entry
argued signing was unnecessary because "the authorship record this project
already has, Software Heritage and OpenTimestamps", is independent of it.
**Nothing in this tree establishes that either exists** - no archival
identifier, no timestamp receipt, no check. It may well be true and it is not
evidence, and a decision resting on it would be the shape of F100 again:
believing a claim about this repository because a document about this
repository made it. This decision therefore rests only on the measured state of
the tags.

**Reopen if:** a second maintainer can cut a release, which turns a signature
from self-attestation into a distinction; or this project accepts recipients
under T6 and T11, which changes what a reader is entitled to verify; or the
Software Heritage and OpenTimestamps claim is checked and turns out to be
false, which would leave the authorship record resting on nothing and make the
cheap half worth taking.

## D-036. The collector's record is a row per attempt in the store, and the sink keeps the run
Date: 2026-08-29. Status: adopted

**The question, and it had two answers in one tree.** T80: `mavo collect`
leaves nothing either invocation can read, so `skipped` is `unknown` on every
poll the host has ever made and D-034's field has no value to compose from.
Where the record lives was answered twice, differently, and the answer taken
depended on which sprint wrote the collector. `mavo/store.py` holds
`feed_attempts` for the RSO feed - outcome, url, item count, NULL for a
refusal - and its schema comment calls it FEED-SPEC property nine, owed by
this project to itself. T66 records that attempt completeness for the channel
"lives in journald and in `run.jsonl`, **not in the store**". One question,
one tree, two answers.

**Decision.** Every poll of an external feed writes one row to
`feed_attempts`, whichever feed it is. The channel joins RSO in the table it
already has rather than getting a second mechanism next to it. `run.jsonl`
keeps what it holds today, which is the *run*: cycles, intervals, the sink's
own provenance. The discriminator is not the feed and not the sprint. It is
**whether anything in the product reads the record back**. The report path
reads the store and only the store, so a fact the contract must publish lives
in the store; a fact only a person greps lives in the sink.

**What this costs T66, stated rather than absorbed.** T66's sentence is that
attempt completeness cannot live in the store, and its reason is exact: "a
poll that never returned writes nothing, and a quiet channel writes nothing,
and the two are the same row count". That reasoning is about the `events`
table and it is correct about it. It is false of a table with a row per
attempt, which is what `feed_attempts` is and what the `events` table is not.
The premise changes; the conclusion drawn from the old premise does not
survive it. T66's instrument therefore reads the store, and the entry is
corrected with this reason rather than quietly re-pointed.

**What this costs D-034.** That decision names T71 - a `collect.attempt`
record in `run.jsonl` - as its prerequisite, and T80 showed T71 as scoped
cannot deliver it: the field is composed by `mavo report --watch`, which reads
the store. So the prerequisite moves rather than the decision. D-034's chosen
option is unchanged, its field is unchanged, and what it waits on is now a
`feed_attempts` row from the channel. **D-034 also rejected "poll outcomes as
rows in the store" and this entry adopts it**, which is a reversal and is
recorded as one. The rejection rested on two grounds. The first was row
growth, asserted at 2,861 a day and never costed: measured here at **146
bytes a row, 372 KiB a day, 133 MiB a year** at the 33 s cadence with one
refusal in eight `[measured, 2026-08-29, on a synthetic store in a container,
not on the host - the host figure is a deployment reading and is owed]`.
Against a store the host has been filling since 2026-08-11, that is a cost
worth naming and not one worth a second mechanism. The second ground was that
it "changes what the store is for", and that had already happened: T67 put
`feed_attempts` and `communiques` in this file at 0.38.0.0 and nothing
reopened the question.

**What this costs T71.** Re-scoped, not closed. `sink_from_environment()` in
`_cmd_collect` is no longer the route to D-034, and whether the collect path
wants run-level lines in `run.jsonl` for its own sake is a separate and
smaller question with no decision blocked behind it.

**One consequence was found by taking this decision and is worse than the
decision.** Adding one column to `feed_attempts` makes every store written by
an earlier version unopenable, and the remedy `_refuse_an_older_schema` prints
is D-013's: rebuild from the raw corpus. That remedy restores `events` and
`kind_events` and **deletes `communiques` and `feed_attempts`**, neither of
which is derived from anything - a poll attempt is a record of what this
program did at a moment that will not come again. The guard's prescribed
repair destroys the evidence the guard was protecting, and it would have run
on the production host in this release. F124. The tables are now split:
derived tables are refused with D-013's remedy and its scope stated, recorded
tables gain the missing column, nullable and without a default, so a row
written before the column reads NULL. A column this version cannot type is
still a refusal, with a remedy that does not begin by deleting the file.

**Reopen if:** the attempts table outgrows what a person can read on the host
- the measurement above says when, and the answer is retention rather than a
second mechanism, which is what `mavo-adsb` already does; or a second consumer
appears for the run-level record, which would make `run.jsonl` a product
surface rather than a diagnostic one and move the discriminator; or the report
path acquires a reason to read a log, which would be a change to "one writer,
one record, one direction" and belongs in its own entry rather than here.

## D-037. The workflow names its triggers, and the tag run is kept on purpose
Date: 2026-08-29. Status: adopted

**Decision.** `.github/workflows/ci.yml` triggers on pushes to `main`, on tags
matching `v*`, and on pull requests. The tag run stays.

**What was there.** `on: [push, pull_request]`, no filter, which runs the
matrix on every branch and every tag. Measured on `v0.39.0.0`: two runs, 38 s
and 40 s, over one commit `[measured, from the run list]`. `mavo-site` refuses
the same duplication deliberately under its D-S57 and this repository did not,
which made the difference between the two an accident rather than a position -
T76's actual complaint, and it is answered by naming the triggers whichever way
they are named.

**Why the tag run is kept rather than removed, which is the half T76 left
open.** `actions/checkout` resolves the ref it is given, so the tag run asks a
question the commit run cannot: *does the tree this tag points at pass*. The
release procedure here says to tag on the full commit hash and never on `HEAD`
or `HEAD~n`, and a tag placed on the wrong commit is precisely the failure that
rule exists to prevent. Nothing else in this project can catch it: the local
gate runs before the tag exists, and `make manifest` on the commit push reads
the commit. **The duplicated bytes are the ordinary case and the run is not for
the ordinary case.**

**What it costs.** A second matrix run per release, free here because the
repository is public, and not free in the consumer - which is why D-S57 goes
the other way there and why the two repositories now disagree on the record
rather than by accident. And branch pushes other than `main` stop being built:
this is a single-maintainer repository that works on `main`, pull requests
still run, and a branch that wants a run gets a pull request.

**What this does not do.** It does not make the tag run *verify* anything the
commit run did not, in the case where the tag is correct, and no reader should
take a green tag run as independent evidence about the code. It is a check on
the pointer, not on the tree.

**Reopen if:** this repository stops being public, which makes the second run
cost money and re-weighs it against a check that fires on a mistake nobody has
yet made here; or a release procedure lands that verifies the tag's target
locally before pushing, which would move the check inside the gate where it is
cheaper and earlier.


## D-038. An instrument that reads the store ships in the package
Date: 2026-08-29. Status: adopted

**Decision.** Diagnostic instruments whose input is the event store are `mavo`
subcommands, installed by the wheel and documented in the manual, which the
manual audit polices. Instruments whose input is the tree stay in `tools/`,
where the gate runs them. The discriminator is where the input lives, and it
mirrors D-036's: that decision asked *who reads the record back*, this one
asks *where must the reader stand to read it*.

**Found on deploy day, one command after it mattered.** 0.41.0.0 shipped
`tools/attempts.py` to read `feed_attempts`; 0.42.0.0 gave that table its
first production rows; and the first attempt to read them on `vm-mavo` found
that `pip` installs the package and not `tools/`, so the instrument built for
the production table could not run on the only machine that has one. It was
also in no operator document, because `manual_audit` covers `mavo` commands
and nothing covers `tools/` - two absences with one cause, which is that the
instrument was filed by what it is instead of by where it runs.

**What it costs.** The package gains an import of no runtime weight and the
CLI gains a subcommand; the wheel stays dependency-free. `tools/attempts.py`
remains as a one-screen forwarding shim so a written-down command line keeps
working, and prints where the instrument went.

**Applied to its class at 0.54.0.0, twenty-six releases late, and the delay
is the finding.** (Twenty-six is counted from the changelog: this decision
was adopted at 0.43.0.0. The first draft of this paragraph said
twenty-three, from memory, in a repository whose subject is that figures
come from measurement - F158.) `tools/latency.py` opened the same store by the same
`sqlite3` connection on the same host and was left in `tools/` when
`attempts.py` moved, because the decision was carried out on the instance that
prompted it rather than on the population it names. It ships as `mavo latency`
from this release, with the same forwarding shim. The cost was not
hypothetical: T40's row went unwritten for twenty-eight releases behind a
*stated* blocker that had been discharged at 0.41.0.0, while the real one was
this and nobody was looking at it. `tests/lint_domain.py` now enumerates the modules under
`tools/` that open the store and fails on any that remain, so the next
instance is caught by the gate rather than by a reading of the backlog. That
check reads imports and connection calls from the syntax tree, so it sees an
instrument and not a mention; what it cannot see is a store reached through a
subprocess or over SSH, and the narrower scope is stated in the check itself.

**Reopen if:** an instrument turns up that reads both the store and the tree,
which this discriminator cannot file; or the host gains a repository checkout
for some other reason, which would make `tools/` reachable and the move
merely aesthetic.

## D-039. `collect` takes no lock, on arithmetic rather than on hope
Date: 2026-08-29. Status: adopted

**Decision.** `mavo collect` does not serialise against a concurrent
invocation of itself. `backfill` keeps its `DirectoryLock`; `collect` runs
bare, and this entry is the reason a reader will not find one.

**The arithmetic.** The timer fires every 30 s with 1 s accuracy; the fetch
deadline is 10 s (F98) and the store writes are milliseconds on the measured
path (0.26 s total poll latency on the host, 2026-08-29). For two invocations
to overlap, one poll would have to outlive the interval, and the deadline
forbids it by a factor of three. `systemd` additionally serialises starts of
the same `oneshot` unit, so overlap requires a *manual* invocation beside the
timer - which deploy day produces, and which is why this entry exists.

**Why the overlap is benign when it happens anyway.** Both invocations read
`newest_page_id`, which is `MAX(last_id)` and cannot be moved backwards by
either writer; both append attempt rows, which do not collide; and event
writes are idempotent by content hash. The worst measured outcome is the same
window's `skipped` computed twice and printed twice, two journal lines for
one fact - noise, not loss. A `DirectoryLock` here would convert that noise
into a refused poll, and T26 records that the lock's liveness check reads pids
through a namespace it does not verify, so the cure carries its own defect
into the one path that matters.

**Reopen if:** the fetch deadline is ever configured at or above the timer
interval, which deletes the arithmetic; or a second writer to the same store
appears that is not this command.

## D-040. `api.ukrainealarm.com` becomes the primary source, immediately
Date: 2026-08-30. Status: adopted

**Decision.** `mavo collect-api` is the production collector from the 0.44.0.0
deploy onward. There is no waiting period and no fallback threshold: the
switch happens the moment the deploy does. The channel collector's timer
stays running beside it - as the watchman for the publisher's return, not as
a source of anything while the channel is silent.

**What forced a decision at all.** The Telegram channel, the only signal
source in use since the project began, stopped publishing on 2026-08-29 at
04:55 UTC on post 334744 and stayed silent through an attack ISW measured at
over 28 hours. Three independent readers (the `/s/` web preview, TGStat,
telemetr.io) see the same last post; the host, the link, the parser and the
cache are each excluded by measurement; the sky was not quiet. The publisher
stopped publishing mid-wave, gave no announcement, and the cause is
unestablished. Meanwhile the official API was measured live on 2026-08-30:
authenticated, answering in about a quarter of a second, carrying 62 alerts begun after the channel
fell silent. A working upstream behind a dead output.

**Why immediately, with the 72-hour window considered and rejected.** A
fallback threshold of 72 hours from the last post (2026-09-01 ~05:00 UTC) was
proposed and had one honest property: it was a calendar convenience aligned
with the CI budget reset, not an epistemic requirement. Every criterion that
would make the switch safe is already met and measured - the API observed
live and authenticated, the adapter through the full gate, all-clear
synthesis closed by tests, the persistence that a `oneshot` deployment needs
shipped in the same release. The threshold's passage would have added no
information about either pipe. This project's own rule says a rule without a
gate check is a preference; a wait without a criterion is the same defect
with a clock on it. And the cost of waiting is not neutral: each cycle spent
polling a dead output while a live path stands measured is manufactured
blindness, the exact condition - silence rendered as something other than
what it is - the project exists to refuse.

**What this is not.** Not a second source. MT9 stands in full: the API and
the channel draw on one upstream, agreement between them is agreement between
two views of one origin, and no sentence anywhere may read "two sources
confirm". The switch buys delivery-path resilience, not observational
independence. `source_id` on every event keeps the pipes distinguishable in
the store, which is also what makes the switch reversible by data rather than
by memory if the channel returns.

**The cost, named.** Three, all bounded and pointing the safe way. *One:* the
all-clear degrades from an announced transition to an inference dated at
observation - the API stops listing an alert rather than ending it, so every
`CLEAR` this source emits carries `Provenance.INFERENCE` and the moment we
saw the absence, not the moment it happened. *Two:* channel episodes still
open at 04:55 that the first API snapshot does not list stay open - the API
cannot close what it never saw. The pre-switch `mavo report` reading in
`docs/DEPLOYMENT.md` establishes whether that set is empty; if it is not,
reconciling it is a named follow-up, never a silent one. *Three:* if the
channel returns while the API collects, both pipes write the same
transitions with skewed timestamps; event writes are idempotent by content
hash, the episode builder treats a duplicate as a no-op, and the store's
labels keep the union's provenance statable - a union of two delivery paths
of one upstream, deduplicated by content, is a sentence someone can say.

**Reopen if:** the API's terms change to forbid this use; its measured
latency or availability degrades below what the channel provided; or a
genuinely independent observation path appears, at which point the question
is no longer which pipe but whether "two sources" can finally be said.

## D-041. Episodes the dead channel left open are closed by observation or not at all
Date: 2026-08-30. Status: adopted, mechanism deferred

**The problem, measured.** On the day of the D-040 switchover the store held
29 areas whose newest event was an ACTIVE from the channel, the oldest stamped
2026-08-28T04:00Z. The API cannot close them: it never saw them, and an
episode with no all-clear grows against the wall clock forever (T81). **None
is western**, measured twice before and after the switch, so the contract a
Polish reader sees was never affected; the whole question is about the rest of
the map.

**Decision.** A frozen episode may be closed by a synthesised CLEAR **only
when a successful observation says the area is not alerting**, and never as
housekeeping. Three conditions, all required:

1. The area is in the area table, so the API is able to name it at all.
2. The API resolved that area on a poll that succeeded, and did not list it.
3. **No area containing it was listed either.** This is the condition the
   first draft of this decision lacked, and it is the one that matters most.

**Why the third condition exists.** The channel tagged raions; the API reports
whichever level the operator declared, which on 2026-08-30 was 56 districts, 5
states and 5 communities. Donetsk oblast alerts as a *state*, and the eight
frozen Donetsk raions are eight different area ids that the API will never
mention while it is naming their parent. Closing them on absence would write
into the store, permanently, that the front line is quiet - the exact
inversion of this project's rule, produced by a repair.

**No hand-edited store, ever.** Any closure is a `ThreatEvent` appended
through the normal path, carrying `source_id="reconcile"` so the store can
always say which rows came down a pipe and which were derived,
`provenance=INFERENCE`, and `ts_source` set to the observation that licensed
it. `docs/DECISIONS.md` D-013 says a re-reading happens by rebuilding from the
corpus, and this is the one thing a rebuild cannot produce, which is why it
gets a label of its own rather than a quiet insert.

**Mechanism deferred to a later release, deliberately.** F128 in this same
release makes the API resolve four names it could not resolve before, so the
set of areas the API is *able* to name changed inside the release that
discovered the problem. Writing the tool against the old measurement would
build on a number this release invalidates. The next step is to re-measure
after this deploy, not to ship `mavo reconcile` on figures from before it.

**Reopen if:** the frozen set reaches a western area, at which point this stops
being a question about the rest of the map and becomes one about the contract.

## D-042. The API says "air" and this project does not say "missile"
Date: 2026-08-30. Status: adopted

**Decision.** `AIR` maps to `ThreatKind.UNKNOWN`. `ARTILLERY` keeps its name,
because the source states it.

**What was wrong.** The adapter shipped at 0.44.0.0 mapped `AIR` to
`ThreatKind.MISSILE`, and from 15:11 on the day it deployed every alert on the
map drew a missile icon. The channel named the means of attack because it
wrote it in prose - ballistic, drone, glide bomb - and the API has one type for
everything that flies. The mapping put a classification on the reader's page
that no operator made.

**Three consequences, and the icon is the least of them.** `kind` crosses the
contract, so the consumer renders it: a reader saw a claim about means of
attack that came from this repository rather than from Ukraine. `r3_border_missile`
fires on a border oblast reporting an alert **classified as a missile threat**,
so a blanket MISSILE hands it a match for every air alert, and its hit count
stops measuring anything. And `ThreatKind.DRONE` can no longer occur at all, so
the drone rule's silence would read as a measurement rather than as a missing
input.

**The cost, which is the third cost of D-040 and was not named there.**
Switching sources cost this project the classification of the means of attack.
The kind-dependent rules are not wrong; they have no input. Their zero is
`[unestablished]`, not `[measured]`, and any evaluation run over API-sourced
events must say so rather than reporting a rate. Recovering it needs a source
that classifies - the channel returning, or a second endpoint that states a
type - and until then the honest page says the kind was not stated, which is a
sentence the consumer already knows how to render and explain.

**Reopen if:** the API gains a type that distinguishes what is in the air, or
the channel returns and can be joined on the same transition.

## D-043. D-041's parent condition is retired on a measurement

Date: 2026-08-30. Status: adopted. Settled in `docs/reviews/0.47.0.0.md` §3 and
written here one release late; the gap between settling and recording is the
numbering drift D-035 already paid for once.

**Decision.** `mavo reconcile` no longer refuses closure when a parent area is
mentioned. The other two D-041 conditions stand unchanged: the snapshot must be
`fresh`, and membership in it protects every live alarm from closure.

**Why.** The condition guarded against closing raions the API would only ever
name through their oblast. The payload of 2026-08-30 named eight Donetsk raions
individually, each resolving; the premise is measured false, and a guard whose
premise is false does not guard, it filters. The falsification is recorded in
the review rather than deleted, because a guard removed without its reason
recorded is a guard someone will reinstall.

**Reopen when** the API is observed naming an oblast in place of its raions
during an alarm those raions are under - the original premise, measured true.

## D-044. An area present in a fresh snapshot never renders as calm

Date: 2026-08-31. Status: adopted

**Decision.** The unit of alarm is `(area_id, kind)` at every layer, and three
changes ship together because no one of them is sufficient:

1. **The fold works per `(area_id, kind)`.** `compose` and
   `EventStore.newest_by_area_kind` fold on the key; an area is not clear when
   any of its kinds is not clear, tested with `is_clear` and never with
   `!= ACTIVE`, so the ACTIVE-to-UNKNOWN asymmetry survives. Which surviving
   kind *names* the area is `state_precedence` - `ACTIVE > PARTIAL_CLEAR >
   UNKNOWN > CLEAR`, ties to the newer stamp - a headline, never a verdict.
   `AreaPicture` gains `kinds`, one standing per live kind; `kind` and `since`
   remain as the headline's derived fields, so the v3 contract is extended and
   not changed, and the consumer at 4.60.0.0 - measured to validate required
   fields only - keeps rendering without a coordinated release.
2. **A re-assertion on the snapshot source is dated by observation.**
   `redate_reassertions` (pure, in `mavo/schema.py`) runs at the write boundary
   in `collect-api`: an ACTIVE whose `(area_id, kind)` carries a stored CLEAR
   no older than its stamp takes `ts_source = observed_at`, with the source's
   own word kept in `raw_fields`. Snapshot sources only. An assertion from a
   snapshot means "standing now"; from a log it means "a message existed at T",
   and re-dating the log path resurrected ended alerts on every re-read and
   broke idempotence - measured by `test_sprint11` against the first draft. The
   check lives in the collector rather than the adapter because the store
   belongs to the collector and the `ThreatSource` protocol is `source_id` and
   `poll()`.
3. **`reconcile` tests ghosts per kind and gains `--unmask`.** A ghost is a
   `(area_id, kind)` whose newest row is a channel ACTIVE and whose key the
   fresh snapshot does not hold; the old area-level test left thirteen stale
   channel rows out of reach on areas the API was reporting under a different
   kind. `--unmask` raises `ACTIVE` for every key the snapshot reports whose
   newest stored row is a clear or absent: `ts_source = saved_at`,
   `provenance=INFERENCE`, `source_id="reconcile"`, the superseded clear in
   `raw_fields`. A gate refuses `--apply` when a ghost sits on an area the
   snapshot reports and `--unmask` was not given, because closing it alone
   would take a live area dark while reporting success.

**What was wrong.** F133: source, identity and fold held three different
answers to what a unit of alarm is, and the clear of one threat kind erased
the area. Fifteen areas rendered calm during measured alarms on 2026-08-30 -
thirteen whose API key was cleared by the D-042 re-key with no activation
stored since, two whose concurrent air alert ended over a chronic artillery
alarm running since 19 April. The population was a ratchet, not a tide: a
chronic alarm never re-emits, and a re-assertion was unstorable by content
hash, so "wait for it to end" was not a mitigation on any human timescale.

**Why no part ships alone.** Part 1 alone publishes the thirteen on a dead
channel's authority. Part 2 alone changes nothing for anyone currently masked.
Part 3 alone raises rows the area-level fold can still lose to a later clear
on another kind. Together the fifteen clear at the next `--unmask`, the class
stops recurring, and no area is published on a dead channel's word.

**Reopen when** a source appears whose unit is neither an area nor an
`(area, kind)` pair - a corridor, a trajectory - and the fold's key stops
being the source's key again.

## D-045. `kind` is part of row identity

Date: 2026-08-31. Status: adopted. Its own number rather than a clause of
D-044, because it changes the identity of every row this project will ever
write and it touches D-013.

**Decision.** `ThreatEvent.content_hash` includes `kind.value`. `ts_ingest`,
`oblast` and the raw text stay out for the reasons D-013 gave.

**Why this is D-013 outgrown rather than reversed.** D-013 excluded `kind` on
the premise that a transition is something an *area* undergoes, so a
reclassification was a better reading of one event. D-044 measured that
premise false: an area carries several threat kinds at once and they begin and
end independently. Under the old identity, two kinds asserted for one area at
one instant by one source were one row, and the second was silently discarded
at the write boundary - a granularity mismatch of exactly F133's class, one
layer down. The API stamps batches identically (eight areas measured sharing
one `ts_source` on 2026-08-26), so the collision is live on the primary
source, and `reconcile --unmask` produces it by construction, since every row
it writes carries one `saved_at`.

**The finding that settled it** `[inference, mechanical]`: the old identity is
the measured mechanism behind the thirteen's missing activations. At the
D-042 re-key, `(area, UNKNOWN)` entered `current` as a new key and the source
emitted its activation - which hashed identically to the pre-D-042
`(area, MISSILE)` row already stored, `kind` being excluded, and was discarded
as a duplicate. The thirteen were not areas the API forgot; they were areas
whose activations this store refused.

**Migration, bounded and stated.** Old rows keep the hashes they were written
with; nothing rewrites them. A transition re-offered across the deploy lands a
second time under the new formula. The API source re-offers nothing - a key in
`previous` never re-emits - and the channel collector reads forward of its
page cursor against a publisher that stopped on 2026-08-29, so the expected
duplicate count on the production store is zero and any duplicate that does
land carries the same area, kind, state and stamp as its original and folds to
the same standing. D-013's own mechanism is untouched: a re-reading of the raw
corpus still happens by rebuilding a store, and a rebuild computes every hash
with one formula.

**Reopen when** a source is observed reclassifying a live transition in place -
same area, same instant, better kind - at a rate where two rows per
reclassification distort the trailing counts. That was D-013's case; it has
not been observed on either source.

## D-046. A figure the tree can recompute is generated, never pinned by hand
Date: 2026-08-31. Status: adopted

**Decision.** Any figure derivable from the tree by counting - files, lines,
tests, coverage, defects, decisions, releases - is written by
`tools/figures.py` into every place that holds it, and the gate checks the
regeneration. No such figure is maintained by a person, and no check exists
whose job is to compare two hand-maintained copies of one number.

**Why.** F139: `Releases | 44` sat in the README's headline table while the
changelog held 122, unpinned and therefore unguarded, kept looking fresh by a
release ritual that incremented it without ever counting it. Two adjacent
mechanisms cost time every release without catching anything: a fixed point
between the README and its own line count, and a precision linter that read
document version strings as measurements.

**What this does not cover, and the boundary is the decision.** A figure a
person measured - corpus counts, host readings, latency distributions, anything
carrying `[measured]` against an event outside this tree - is not derivable and
stays pinned with its provenance. The discriminator is whether the tree can
recompute the number from itself. `tools/figures.py` refuses to invent one when
the artefact is missing rather than writing a zero, because a zero written into
a pin is a measurement claim nobody made.

**The boundary was tested by breaking it, in this same release.** The first
implementation also read the test count and the coverage percentage from
`.gate/`. Those describe a *run*, not a tree, and `make verify` writes them
before it calls this check, so the gate went red on any run that changed a
test - the manual convergence dance this decision retires, reintroduced one
directory over and caught the same afternoon. They stay pinned and policed by
`docs_audit`. The discriminator, stated once: can the tree recompute the
number by being **read**, without being executed.

**Reopen if** a generated figure is ever wanted in a document the generator
cannot parse, or if the generator's own correctness becomes the thing in doubt:
a generator nobody checks is the ritual again with better manners. That
condition was live for one hour, which is why `tests/test_figures_generator.py`
exists: nine regressions, each planting the drift it claims to find, including
one that fails if the run-derived figures ever migrate back.

## D-047. A specification corrected by its addressee is revised as a delta, and the source is cited by its reference
Date: 2026-09-04. Status: adopted

**Decision.** `docs/FEED-SPEC.md` 2.4 folds the operator's reply into the 2.3
lineage: header, note, sections 2, 3, 6 and 7 amended in place, and two
sections added - a correction record and a sources list. A rewrite drafted on 2026-09-02
against the 1.0 text is discarded: it was written against a copy three minor
versions behind the tree and would have deleted section 4a, the reading of
2026-08-22 and the record of 2026-08-29.

**What forced it.** A reply from outside this project, to correspondence the
specification travelled with. Its content is not recorded here and was
removed from the specification at FEED-SPEC 3.2: what a body states about its
own systems in a reply to one person is that body's to publish. What survives
of the episode is the discipline - the specification had promised in its own
section 7 to record a correction, and section 8 records that one arrived.

**Why a delta and not a rewrite.** 2.3 had already withdrawn "RSO is closed"
on its own reading; the letter adds facts rather than overturning a thesis, so
the version moves one minor step and the correction record says what moved. A
rewrite would have made the document's own history unreadable, and a document
that argues for versioned schemas cannot carry an unversioned self.

**Why the letter is cited by reference.** Every load-bearing figure in this
repository carries its provenance. A statement by the operator of a system is
`[reported]`, not `[measured]`, and a reader is owed the reference that lets
them put the same question to the same operator. The letter is not reproduced.

**What it costs.** The statutory wording is cited second-hand until read in
the published text, and section 9 says so. T8a's table gains rows whose
provenance is the letter; T8a stays open, because the reading it asks for -
one real read of CAP, an area resolved to TERYT, the end of a threat as a
message - is now possible and not yet made.

**Reopen if:** the category reaches RSO production, at which point sections 2
and 8 are read against the result and the note block is rewritten; a CAP token
is granted, at which point property one is re-measured and the fact of the
grant is stated in this repository rather than left to be inferred; or the
published text of article 71(2)(6) differs from the letter's paraphrase.

## D-048. Three trailing windows from one fold, in a third file that says what it has not seen
Date: 2026-09-04. Status: adopted

**Decision.** `mavo report --history PATH` writes `history.json` beside the
other two files, every cycle, from the same composition: the trailing window
at seven, thirty and ninety days, each at oblast granularity (the `recent_7d`
shape) and at raion granularity (the `recent_7d_areas` shape). Every window
carries its start, the oldest source stamp in the store, and a boolean
saying whether the store reaches the start. The seven-day entry is the very
tuple `state.json` and `feed.json` publish, taken from the history rather
than computed beside it. `--windows` moves the set and must keep the seven.

**What forced it.** The store keeps every event and prunes nothing, so the
month and the quarter have been in it since the collector started; nothing
read them. `compose` had taken `trailing_days` since 0.33.0.0 and no caller
could set it: a parameter with no gate is a preference, and this one was
never even a preference anyone had expressed. A reader asking how a week
compares with the quarter had the map's week and nothing to compare it with.

**Why a third file and not more blocks in `feed.json`.** D-024's argument,
one file further: a reader who opens the day panel pays for the day, and a
reader who opens the quarter pays for the quarter. On a synthetic log of
180,000 events over 120 days across 126 areas the file is 173 KiB raw and
19 KiB gzipped [measured 2026-09-04, this tree, `gzip -9`]; the production
store resolves more areas than the synthetic table, so the production figure
is larger and unmeasured [assumption]. `recent_7d_areas` stays in `feed.json`
for the consumer that reads it there. Retiring the copy is a schema step and
is not taken here.

**Why one fold and not three.** Three windows from three compositions would
be three moments, and a page whose week disagreed with its own quarter's
first seven days would have no way to say which to believe. The cost is
three passes of `trailing_counts` and `trailing_areas` over one replay:
1.4 s for the week alone against 2.9 s for all three on the 180,000-event
synthetic log [measured 2026-09-04, CPython 3.12, median of three], on a
sixty-second cycle. A single-pass fold with per-cutoff counters would halve
that and is the reopen condition, not the design: the two folds are proved,
and a third arithmetic beside them would need proving against both.

**Why the store's reach is a field.** The collector has run on the host
since 2026-08-11 [reported, `docs/DEPLOYMENT.md`] and the quarter's start
is earlier than that until November. A quarter published
without that fact reads as a quiet quarter over the weeks nobody observed,
which is the unknown-resolves-to-calm failure (F85's shape) one window out.
`log_reaches_window_start` is a boolean beside a stamp rather than a clipped
window because the question a reader asks is "does this cover ninety days",
and the honest answer is the date it covers from. What it does not say: a
gap inside the window. The collector's own attempt record could say so
(T57's uptime figure) and does not travel here yet.

**What it costs.** A third file crosses the push channel, so the consumer's
forced command needs a third target and its server a third route; until
both exist the file is written on `vm-mavo` and read by nobody, which is
harmless and is what `--history` being optional is for. `tools/contract_check.py`
holds the three-file agreement in the gate: same moment, the default set in
order, and the week byte for byte the week of the other two files.

**Reopen if:** the cycle time on the production store exceeds a quarter of
the interval, at which point the single-pass fold is written; the consumer
retires its reading of `recent_7d_areas` from `feed.json`, at which point
that block leaves in a schema step; or a gap inside a window needs stating,
at which point the attempt record joins the window.

## D-049. A pipe's health is measured from its attempts, and a watchman cannot vouch for a primary
Date: 2026-09-08. Status: adopted

**Decision.** Feed liveness is decided from `feed_attempts` and never from
`events`. Every declared feed carries a role, `primary` or `watchman`, and the
number a reader-facing rule reads is how many **primary** feeds are delivering,
not how many feeds are.

**The defect.** `compose` took freshness from one `max()` over a pool keyed
`(area_id, kind)`. There is no source dimension in that pool, so while any feed
produced rows the loss of another was invisible. Two outages measured on
2026-09-08 make the two halves of the failure concrete. The API stopped at
2026-09-07 08:24 and stayed stopped for 28 h 30 min; that one was caught, but
only because the channel happened to have gone silent two hours earlier, so
nothing was arriving from anywhere. The channel stopped at 2026-09-07 06:09 and
was still stopped 33 h 50 min later with the page reporting `ok` throughout,
because the API was delivering.

**Why attempts and not events.** A source that is alive and has nothing to
report produces no events. On the evening of 2026-09-06 both feeds went silent
together for 4 958 s and again for 4 922 s, beginning within a minute of each
other, because the sky was quiet: an observation-age threshold at one hour
would have claimed an outage twice in nine days with both pipes at full health.
Over the same window `feed_attempts` recorded 1 287 reads on the API and 7 852
on the channel with one gap between them, and that gap was an operator stopping
a timer. The pipe signal detects in 240 s what the age signal detects in 3 600
s, and it produced no false reading in the measured window.

**Why the two sources cannot cover for each other.** They are not independent.
Daily row counts run in step - 949 against 904 on 2026-09-03, 883 against 877
on 09-04, 751 against 755 on 09-06 - and the two quiet stretches above began in
the same minute on both. `t.me/s/air_alert_ua` and `api.ukrainealarm.com` are
two delivery paths of one Ukrainian system, which is what MT9 says about two
views of one origin agreeing. Redundancy of paths is not redundancy of sources,
and no rule may treat it as such.

**Why the role and not a count.** `mavo-collect.timer` polls every 30 s and on
2026-09-08 had 7 852 attempts and 7 852 reads against a page nobody was writing
to. A plain count of delivering pipes reads one throughout an outage of the
only source the page can be blind without. The role makes D-040's own
vocabulary executable: `docs/ARCHITECTURE.md` has called the API the primary
source and the channel the watchman since the switchover, and until this
decision that distinction lived only in prose.

**What was designed and then removed.** A second constant counting consecutive
refusals. It is redundant: the n-th refusal in a row is n cadences without a
successful read, so the single threshold `cadence_s * GAP_CADENCES` already
carries it. Checked against every refusal episode in the production table, the
single rule raises on the second consecutive 503 of 2026-09-06 and on the
second 401 of 2026-09-07, and stays silent on both isolated refusals.

**What this decision does not do.** It does not remove the observation-age
heuristic on the consumer. A new signal is added beside a working one and the
old one is loosened only after the new one has been observed correct in
production; swapping a working detector for an unproven one in one release is
how a page loses a check it had.

## D-050. The alert level is captured as the source's word and not yet read
Date: 2026-09-08, second half 2026-09-09. Status: adopted; the open half closed by D-063 on 2026-10-01

**Decision, the half taken.** From 0.53.2.0 the adapter carries an alert's
current level on the ACTIVE row's `raw_fields`, as `api_level` (the API's own
string, `Red` or `Yellow`, verbatim) and `api_level_at` (the stamp of the
record that says so). The current level is the level record with the newest
`createdAt`, taken by value and never by list position. Two alerts of one kind
on one area, which F147 folds to one row, contribute their level records
together, so the row can begin at the earlier alert and wear the level of the
later. An alert with no readable level record carries neither key: absence
means the payload said nothing, and an empty string would say something. The
adapter also counts every key on an alert record or a level record that it has
no reading for, prints them in the recap and persists them in the attempt
row's `detail` beside the unmapped type strings (T83).

**Decision, the half not taken.** No event carries the level as a state, no
`ThreatKind` is derived from it, the level joins no identity, nothing in
`state.json`, `feed.json` or `history.json` reads it, and no reader is shown
it. Each of those is a change to the three-file contract or to the map's
vocabulary, which is D-021's territory and a minor release.

**Why capture first.** Every fact this decision will need is on the wire and
was on the wire for two days before anyone read it. Measured on 2026-09-08
from a captured payload: `activeAlertLevels` is a list on 40 of 40 alerts, its
order does not encode time, `reason` is free Ukrainian text that repeats the
level in parentheses and is empty on today's declarations as often as on old
ones, six alerts carry a `Red` from 2022 to August 2026 with no other mark of
age, and a level changes inside an alert without an end event and without a
new key. A rule for what a reader sees written before rows exist to test it
against is the class of defect F146 and F148 are: reasoning from a shape
assumed rather than measured.

**Why the level cannot join the identity.** D-045 put `kind` in the row key
and an escalation would then open a second row on the same area with no CLEAR
between - a ghost per escalation, seven in the payload above. The level lives
on the row and can be re-read; the row's identity is the alarm, which did not
change when its colour did.

**Decision, the second half taken (0.53.4.0).** The level is its own stream.
`alert_levels` holds one row per declaration the source made - area, kind,
the word verbatim, the record's own `createdAt`, and when this pipeline first
saw it - keyed on the word and the moment and never on the observation, so a
declaration that stands is one row however many polls see it and a change is
a second row with a second stamp. The adapter hands over every open alert's
current declaration on every poll and the store's hash does the rest; the
adapter remembers nothing. `newest_level_by_area_kind` answers the question
a reader will be shown, by the source's stamp and never by arrival order.
The table is recorded rather than derived: nothing archives the API's
snapshots, so no corpus rebuilds it, and an older store gains it additively
and says so once (F124's split, applied to a table). The alert row's
`api_level` stays what the capture half made it, the level at the start, and
is read as nothing else (P2, review of 2026-09-08): a reader shown that
field would be shown yellow over an alarm that went red.

**Still not taken.** Nothing in `state.json`, `feed.json` or `history.json`
reads the table, and no reader is shown a level. That is the release after
the week of rows below, and it moves the contract (D-021). **Taken by D-063
(0.60.0.0):** `state.json` and `timeline.json` read the stream, by what the
newest API read listed, and a reader is shown the level; `feed.json` and
`history.json` still read nothing of it, no event carries the level as a
state and the level joins no identity, so the half above stands as written.

**What settles the open half, restated 2026-09-09.** Not a calendar. A date
in a condition is a preference: three quiet days yield five escalations and
a display rule tuned to quiet, three loud days yield three hundred, and a
calendar knows neither. The condition is on content. The open half closes
when `alert_levels` holds **at least 50 level changes inside open alerts,
across at least 15 distinct `(area_id, kind)` keys**, and the age
distribution of standing declarations has a tail that has been read. The
earliest reading is 2026-09-12; if the condition is not met that day, the
reading waits and says why. The third question below, whether the
resolution's weekly thresholds move the meaning of a colour between weeks,
is a between-weeks comparison by construction and cannot be bought with
three days; it is split off as its own item with its own condition, two
full weeks, and does not block showing a level to a reader, only the claim
that a colour means the same thing this week as last. The store is read for: how often a level changes inside an episode, how
old the `Red` records the map does not draw are, and whether the thresholds
the resolution says are set weekly move the meaning of a colour between
weeks (which bears on the trailing windows of D-048). Until then the map draws
what it drew, and the legend's sentence that the source has one category for
everything that flies stays as the operator's open item, to be corrected in
the release that first shows a level.

**Reopening condition.** The API renaming or restructuring `activeAlertLevels`,
which the unknown-key canary is there to print on the day it happens.

## D-051. S9 closes on an amended criterion, and the amendment withdraws the latency row rather than declaring it met
Date: 2026-09-10. Status: adopted

**Decision.** Sprint S9 is closed. Two of D-032's three clauses are met and
measured; the third - the first end-to-end latency measurement as a
distribution, written into `docs/CHANNEL.md` 8a - is **withdrawn from the
sprint and not met**. Section 8a stays empty. The task that carries the row is
T40, which leaves the sprint board and keeps tier 1.

**Why this is an amendment and not a completion.** S7 closed on an amended
criterion and said so; S8 closed on an amended criterion, withdrew its
hand-checked accuracy sample to S12, and said so. This is the third of the same
shape and it is recorded the same way, because the alternative was worse in
both directions: leaving S9 open indefinitely on a clause whose referent has
changed, or filling the row to close the sprint. Filling it is the act this
plan exists to prevent - a criterion satisfied by producing an artefact rather
than by measuring the thing the artefact was for.

**What changed under the clause.** D-032 was written on 2026-08-17, while the
Telegram channel was the source. Since 2026-08-30 the channel is the watchman
and `api.ukrainealarm.com` is the source (D-040). A distribution over channel
rows remains a true statement about the channel; it is no longer a statement
about how late this instrument's picture is. The equivalent quantity on the API
path is not the same measurement - an alert's declared start against the
snapshot that first listed it, with all-clear rows stamped at the observation
because the source never says when an alert ended - and nobody has taken it.

**What the withdrawal costs, stated rather than absorbed.** Every argument in
this repository that touches lateness still rests on an unmeasured term:
whether thirty seconds is a defensible poll interval, how much of the wait is
ours, whether the warning budget has room. Closing the sprint does not measure
it and this entry is not permission to stop asking.

**The instrument was not ready to be believed until this release, which is the
strongest argument for withdrawing rather than hurrying.** `latency.py` lived
where it could not reach a store (D-038, T84). Moved into the package at
0.54.0.0 and run against a store the package writes, it was found to be reading
a table `mavo/store.py` has never created - skipping an entire stream in
silence, nine observations where there were eighteen (F154) - and pooling two
feeds that measure different quantities into one median (F155). A row taken
before this release would have been wrong twice over and would have closed a
sprint.

**Reopen if:** the channel resumes publishing as a source rather than a
watchman, which would make the withdrawn clause measurable in the sense it was
written; or a latency measurement is taken on the API path, at which point the
question is whether S9's criterion or S10's is the right home for it. Neither
reopens the sprint's closure; both reopen what the closure was allowed to
claim.

## D-052. Version-shaped tokens are excluded from the precision counter by name and by context, never by shape
Date: 2026-09-10. Status: adopted

**Decision.** `tools/precision_lint.py` counts figures written to two or more
decimals. Four-part version strings are excluded by shape; document versions
(`Version: 1.16`) and section numbers are excluded by *context*; CPython
interpreter tokens are excluded by an explicit, dated *list of names*. No rule
excludes a token because it merely looks like a version.

**Reasoning, and it is T77's third answer rather than either of the two the
entry offered.** T77 asked for exclusion by shape or a decision that
version-shaped tokens are counted deliberately. Neither is right. A shape wide
enough to catch `3.14` catches `7.84`, and `7.84` is exactly the kind of figure
this counter exists to find - a measurement carrying two decimals it has not
earned. Counting interpreter tokens deliberately is no better: it made two
ceilings rise at 0.39.1.0 for reasons the module is not about, and a ceiling
that rises for the wrong cause stops measuring.

**The cost of naming rather than shaping, stated because it is real.** A list
falls behind the thing it names. That cost is payable once, by a check:
`test_the_exclusion_covers_every_interpreter_the_matrix_names` reads the CI
matrix out of `.github/workflows/` and fails when an interpreter runs there and
is not in `_INTERPRETERS`. The list cannot silently rot, and a version added to
the matrix must be added here in the same commit.

**What this does not license.** A token is excluded because it is on the list
or because the words around it say *version* or *section*, never because it has
two digits and a dot. `test_a_version_shaped_token_that_is_not_an_interpreter_still_counts`
holds that line: `3.15` in a ratio is a figure until CPython 3.15 is in the
matrix, at which point it is a figure everywhere except beside an interpreter.

**Reopen if:** the interpreter matrix grows past a handful of entries, at which
point a list becomes a maintenance surface rather than a footnote; or a
document needs to quote an interpreter version as a measurement, which this
exclusion would then hide.

## D-053. The Polish channels are collected, recorded and composed here, and the consumer reads them from the contract
Date: 2026-09-16. Status: adopted

**Decision.** RSO communiques and PAŻP's updated airspace use plan (UUP) are
read by this package on timers (`mavo rso`, `mavo airspace`), recorded in the
event store, and composed by `mavo/poland.py` into two keys of `state.json`:
`pl_warnings` and `pl_airspace`. Which communique is about the air, and which
airspace structure is drawn, is decided here too. `mavo-site` stops reading
either endpoint and renders what the contract carries.

**Reasoning, three causes, each of which would have been enough.**

*Two readers of one feed.* From 4.72.0.0 the consumer read RSO itself, with a
parser ported from `mavo/sources/rso.py`, while this package kept the original.
The two had already diverged in ways neither gate could see: the consumer read
the first page of one category, gave the autumn change's doubled hour the
summer offset without saying so, and kept a failed refresh's voivodeships while
dropping the communiques behind them. D-020 moved the Ukrainian contract here
on exactly this argument, and it applies to a second feed unchanged.

*A scrubber cannot repaint what nobody recorded.* The operator decided on
2026-09-16 that the seven-day scrubber repaints the airspace as well as the
alerts. The consumer kept one reading of the plan in memory and nothing else,
and the plan the agency serves at one moment is replaced minutes later with no
archive of it anywhere this project can reach. History has to be recorded where
the store is, from the first day, or the scrubber's first week is a week of
nothing. The same holds for the seven-day communique outlines the operator asked
for on 2026-09-13 and placed in this store the same day.

*The CAP channel's credentials are bound to this host's address*
`[reported: MSWiA correspondence of 2026-09-15, not in this tree]`. The address
is `mavo-cap-egress` in `docs/DEPLOYMENT.md`. Whatever reads communiques after
RSO's XML is replaced will run here, so a consumer-side reader would have to be
moved again.

**The classification moved with the reading, by the operator's decision of
2026-09-16.** A voivodeship painted for a rail notice (the consumer's first live
reading, 2026-09-13) is reproducible from rows this store holds, and each
published communique carries the `air_term` that classified it, so a false
paint names the word that caused it.

**Ported, not redesigned, and the port is tested against the consumer's own
evidence.** The term lists, the airspace rules and the payload shapes are
`mavo-site` 4.76.0.0 verbatim. The consumer's tests are ported with its
expected values; the outlines are compared against the GeoJSON file the
consumer committed as its own output for the same fixture and moment.
**Three differences are chosen, and `mavo/poland.py` names them:** the
communique scope is `ogolne` at page 0 rather than page 1, which removes a
cost the consumer stated if page 0 is the unpaged reading the publisher's page
says it is `[reported, T67]`; a stamp inside an hour the clock change
doubles or skips is passed through as the feed's text, and as an end it is the
later of its two readings (amended 2026-09-19, F177: first written as *not an
end*, which kept such a communique painted for as long as the feed listed it,
though past the later reading it is over under either); and a communique list
older than an hour is `null` rather than current, because that payload has no
field for age and the consumer's kept list, empty or not, rendered as fresh
through any outage. One difference is inherited rather than chosen: this
parser keeps a province only by its `slug`, where the consumer kept a slugless
one by its text. All three provinces in the reduced page recorded from the
live endpoint carry one `[measured, tests/fixtures/rso_page.xml, n=3]`, which
is evidence about three rows and not about the feed; a communique whose only
province arrived without a slug would be recorded in `communiques` and absent
from `pl_warnings`, and T85's first readings on the host are where that would
show.

**What does not move.** Weather, the incidents archive, the crossings and all
rendering stay in the consumer. So does the replacement of its own
observation-age outage heuristic with `sources.primary_delivering`, which this
package has published since 0.53.0.0 and which the consumer validates and does
not yet read (its D-S69).

**The handover is per key and needs no coordinated release.** The consumer's
server stands its own reading down on the presence of each key
`[measured, mavo-site 4.76.0.0 server.py, _picture]`. A key is absent until the
feed behind it has been polled once, so installing one timer hands over one
layer and not both. The outlines are carried inside `pl_airspace` as `features`,
so the text and the shapes come from one reading; the consumer's
`/airspace.json` route has to be pointed at them, and until it is, that route
serves the consumer's own reading beside this package's text.

**What it costs, stated.** `vm-mavo` gains two destinations on the address
Cloudflare blocked once (`docs/DEPLOYMENT.md`), and one more failure domain: a
producer outage now blanks the Polish layers too, as `null` rather than as a
quiet sky. The plan is 382,154 bytes per read `[reported: the consumer's
module docstring, measured there on vm-site 2026-09-14]`, which at one read
per 300 s is about 110 MB a day inbound - 382,154 × 288, which is 105 MiB
`[inference from that one body]`. The first revision of this entry copied the
consumer's "110 MiB", which is the same product in the wrong unit.

**What the outlines cost a reader, measured before they were put in the
contract.** `state.json` is pushed to `vm-site` every thirty seconds over the
internal address and is not what a reader's browser fetches: the page refreshes
over `/fragment/` and `/events`, and the only JSON the page embeds about the
airspace is `_airspace_summary`, which carries a count and a stamp and no
geometry `[measured, mavo-site 4.76.0.0 render.py and server.py]`. So
`features` costs the push and the server's read of the file, and reaches a
browser only from the route the consumer chooses to serve it on, as
`/airspace.json` is served today. D-024's argument about what `state.json`
costs a phone was about a browser polling the file, and no browser does.

**Reopen if:** RSO's XML is withdrawn in favour of CAP (the reader changes, this
decision does not); a Polish layer needs data per reader rather than per host;
or this host's egress address becomes the bottleneck for the destinations it
now carries.

## D-054. What an endpoint served is recorded as an ordered list, when the list changes
Date: 2026-09-16. Status: adopted

**Decision.** A recorded table, `feed_snapshots`, holds one row per change in
what one address served: the read's time, the feed, the address, and the
ordered list of the digests of the records on that page. A read whose list
equals the newest one held for the same address writes nothing here; the read
itself is still logged in `feed_attempts`. Airspace structures are recorded in
`airspace_zones`, keyed on content, with their outlines in
`airspace_geometries`, keyed on the outline's own digest.

**Reasoning.** `communiques` records when a row was first ingested and nothing
about when the feed stopped serving it. A communique with no end, recorded once,
would therefore be in force for ever when composed from the store, where the
consumer showed it only while the feed still listed it. What a page served at a
moment is the fact both the map and the scrubber need, and it was not recorded
anywhere. Writing the whole body per read was the alternative and it is priced
out by the plan alone, at about 110 MB a day `[inference, D-053]` into a store
that was 35,614,720 bytes at its last copy `[measured 2026-09-09,
docs/DEPLOYMENT.md]`.

**Why the change rule is against the newest row and not a key on the list.** A
plan that goes A, then B, then back to A is three states; a primary key on the
list digest would keep the first A and drop the return, and a scrubber would
paint B until the end of the window. The table is therefore append-only with no
key on `digest`, and `record_snapshot` compares against the newest row for the
same address.

**Why this reconstructs a past moment exactly, and what else it needs.** The
state at a moment is the newest list at or before it, *provided* reads happened
between that row and the moment, and that proviso is `feed_attempts`, which
records every read and refusal. A stretch with no read is not a stretch with no
change, and a scrubber built on this table must draw it as unmeasured.

**What this does not decide.** How history reaches a reader - a day file, one
bounded payload, a range query - is the scrubber's open question and is not
answered here; nothing in the contract carries history yet. D-058 answers it
(2026-09-27): one bounded file of intervals. Retention is not
set: growth is owed as a measurement from the host (T85) before a policy is
written.

**Reopen if:** the table grows faster than the event store it sits in, or the
scrubber needs a question answered that one indexed read of this table cannot
answer.

## D-065. RCB's air alerts are read where the publisher now puts them, and a walk that cannot vouch it read the whole feed vouches for no list

Date: 2026-10-23. Status: adopted. Amends D-053 (the map scope) and D-054
(what a read row vouches for). Defect: F203.

**What happened.** RSO's portal build of 2026-10-21 opened a sixth category,
`atak-z-powietrza`, and RCB's air-attack communiques left `ogolne` for it. The
walk of five known addresses read every one of them without a failure for two
days; the store recorded no air communique after 2026-10-21 02:46:21 UTC
`[measured on vm-mavo, 2026-10-23]`, while RCB raised and called off alerts in
lubelskie and podkarpackie on the evening of 2026-10-21 and the night of
2026-10-23 `[reported: press]`. The map painted nothing, and the
forty-eight-hour register told its readers RCB had raised no alert. The
operator noticed it by eye. The new address answered 200 with communique
23441746, an RCB all-clear for podkarpackie no other category held
`[measured 2026-10-23]`.

**Decision.**

1. **The walk reads six categories** (`rso.CATEGORIES`).
2. **The communiques that may paint are two lists joined**:
   `poland.WARNINGS_URLS`, `ogolne` and `atak-z-powietrza`, from
   `poland.AIR_URL_SINCE` and `ogolne` alone before it. The joined list is as
   current as its stalest address (`joined_read`) and does not exist while an
   address the moment needs has no list (`joined_members`), so such a moment
   is `null` live and unread on the slider and in the register. The live
   cycle, the slider, the register and the recorder read the scope through
   these two functions, so the four cannot disagree. Both lists rather than
   the new one alone, because nothing measured says every air communique
   moved; an exercise notice still arrived in `ogolne` on 2026-10-23.
3. **`AIR_URL_SINCE` is 2026-10-21 02:46:22 UTC, the earliest instant the
   record cannot rule out**: the moment after the last air communique
   `ogolne` gave the store. The portal's footer dates its build to 11:01 UTC
   and the first missed alert went out about 19:00 UTC. Which of these the
   category opened at is `[nieustalone]`, so the stretch from the first to
   the install reads as unread: too long by up to eight hours, never quiet for
   any of them. No reading can recover what was not recorded; the register
   says so instead of saying nothing happened.
4. **Every walk is checked against the publisher's partial scope.**
   `wszystkie/wszystkie` is read first as a canary, never as a list, and
   `rso.unwalked` names every communique it lists that no category returned.
   When it names any, or the comparison cannot be made because the canary or
   a category was refused, no address of the run gets a read row; each gets
   a refusal carrying `[UNKNOWN-CATEGORY]` or `[UNVOUCHED]`, the lists and
   rows are still written, and the run exits 3. A read row is what vouches a
   list current (D-054, F176), and this run cannot vouch its lists are the
   feed. `--url` and `--category` read one address on request and skip it,
   and so does a walk of a later page.
5. **A list is shown under the read that vouched for it and no other.** Each
   address's list is the newest at or before that address's own newest read,
   in `warnings_blocks` and in `timeline.WarningsRecord`. Taken at the moment,
   as one address's list was before, a rejected walk's lists were painted
   under the previous walk's read, and the walk that says "cannot vouch"
   published what it could not `[measured by the release's review, its D1]`.

**What it costs.** Two requests more per run, the sixth category and the canary, 2,880 a day at the host's 60 s. (Said as one and 1,440 until 0.63.0.0, the count before the canary; corrected by the review of 2026-10-25.)
A refusal of any one address now withholds every read of its run, where
before it withheld its own: one run's lists go unvouched, which ages nothing
past the hour ceiling or the register's 30-minute threshold unless it
repeats. A communique edited out of the feed between the canary's read and
its category's lands in `unwalked` and costs one run the same way; that error
is in the safe direction. **The live map goes `null` an hour after a drift
starts, not at once**: it keeps the last vouched list, the read rows stop and
the hour ceiling does the rest, as for a dead feed, while the register marks
the stretch after 30 minutes. The slider costs about twice what it did, 0.3 to
0.5 s for a week `[measured on the review's synthetic stores]`.

**Rejected.** *Adding the category and nothing else*: the next category is
the same two days. *Reading `/kategorie` every run*: it names categories, not
contents, and answered this project with a client error on 2026-10-23
`[measured once, from outside the host]`. *Painting from the new category
alone*: see 2. *A gap window entered by hand*: the unread stretch follows from
the reads the store holds, so nothing is pinned that a later reading could
contradict.

**Residual.** `wszystkie` leaves out `stany-wod`, and a category it also
left out would pass the canary unseen. Nothing measured says one exists.

**Reopen if:** the publisher's partial scope stops listing a category the
walk reads, which turns every walk into `[UNKNOWN-CATEGORY]` or hides one; a
category opens that `wszystkie` does not list; or the CAP feed MSWiA issued
credentials for (thread DOLiZK-ZK.052.49.2026(2)) replaces this reading,
which makes the category question the publisher's schema rather than a page
walk.


## D-066. A gap licenses a clear dated by the first read after it

Date: 2026-10-25. Status: adopted. Amends D-040 (the snapshot and its ceiling)
and D-041 (what `reconcile` closes). Defect: F204, the review's P-1.

**What happened.** A snapshot older than `SNAPSHOT_MAX_AGE_S` withholds the
diff, because a gap in observation is not an all-clear. The run then saved the
list it had just read, so the next diff was taken against the shorter list,
and an alarm that ended inside the gap was in neither: nothing ever closed it.
`compose` folds with no age ceiling and `reconcile` closed channel ghosts
only, so the alarm stood in the store, and on the map under `feed=ok`, until
the same area's next alarm of the same kind ended. Reproduced end to end
through the command on 0.60.0.0 and again on 0.62.0.0, three reviews running;
the 0.52.0.0 install's nineteen-minute gap `[measured, DEPLOYMENT]` was this
shape, and any API alarm that ended inside it was never closed.

**The rule.** The rule before said a gap licenses nothing. It licenses one
thing: the read after it is an observation, and an alarm that read does not
list is not alerting now. So after a `missing`, `corrupt` or `stale` snapshot,
`collect-api` closes every alarm whose newest stored row is an API ACTIVE (the
collector's or `reconcile`'s unmasking row) and which its own read does not
list. The clear is dated by that read, never by anything inside the gap,
because the record cannot say when between the two observations the alarm
ended; `provenance` is INFERENCE and `raw_fields` names the reason and the
snapshot state. A row ingested after the read began is not touched. `reconcile`
closes an API ghost a fresh snapshot omits when the row was stored before the
snapshot was taken, which is how the phantoms already on record are found.

**What it costs.** One replay of the store per gap, about a second at the
production store's size `[measured, the analysis unit's replay]`; gaps are
rare. An alarm that ended early inside a long gap is drawn until the read
after it, which is the honest end of what was observed.

**Rejected.** An age ceiling in `compose`: it would end an alarm by the clock,
and silence is not an all-clear on either side. A clear dated by the snapshot's
`saved_at`: it claims the alarm ended at the last moment it was seen standing.

**Reopen if:** an API alarm stands in the store that the API has not listed
across two fresh reads; or the API starts to publish ends.

## D-067. An all-clear's body term is a sentence the publisher wrote, never a bare verb

Date: 2026-10-25. Status: adopted. Amends D-055 (what ends an RCB air alert).
Defect: F204, the review's P-5.

**What happened.** `ALL_CLEAR_BODY_TERMS` held the measured sentence
`zakończył się atak` and the bare verb `zakończono`. "Atak powietrzny.
Zakończono ewakuację szkół." classified as an all-clear: it painted nothing
and ended every earlier threat on its voivodeships, and the forty-eight-hour
register published it as an all-clear and ended the standing alert with RCB's
own clock `[measured on constructed text, 0.62.0.0]`. Whether RCB writes such
a sentence is `[not established]`; that the term would read it so is measured.

**The rule.** The bare verb is gone; the measured sentence stays. A new body
term is admitted with a sentence the publisher measurably wrote and with a
positive and a negative fixture.

**Not decided here.** The review's P-9 and P-10 (an exclusion that wins over
the whole text; a clearance written only in the body) need the wording RCB
uses when it edits a lubelskie record in place, read from `communiques` on the
host, before any term is chosen.

**Reopen if:** RCB is measured ending an alert with a body sentence no term
recognises, or raising one with a sentence a term reads as an end.
## D-064. Weeks set against weeks: one file computes every choice the analysis page offers, and a minute the record did not see counts nowhere

Date: 2026-10-18. Status: adopted. The consumer's D-S97 draws it.

**Decision.** A fifth file, `analysis.json`, at its own version (`v: 1`),
holds thirteen Warsaw calendar weeks of the record: the week running and the
twelve before it, at most 91 days, the operator's ninety rounded out to whole
weeks. `mavo analysis --store --out` writes it once per run, atomically
(`report.write_analysis`); `mavo-analysis.timer` runs it every hour, and the
push sends it to the site with the other four. The operator asked on
2026-10-18 for a page that sets the last weeks of the alarm record beside the
weeks before them, the reader choosing how many of each, and shows what was
happening in Ukraine whenever RCB raised an air alert in Poland, and approved
its mockup the same day. The live files cannot answer that: `state.json` is a
moment, `timeline.json` is a week, and a week has nothing to be compared with.

**Every figure the page prints is computed here**, and so is every choice
between two sentences that a comparison of figures would decide. Each choice
the page offers, one to four recent usable weeks (`n`) against at least two
usable weeks before them (`m`), arrives as its own `comparisons[]` block
naming two `groups`; the page selects a block, words it and draws it. A choice
the file does not carry is a choice the page cannot make. The price is a file
of 422,682 bytes, 46,856 gzipped, written once an hour `[measured on the
production export of 2026-10-18]`, against a second implementation of a median
in another repository.

**What is counted.**

* **The band**: the 26 raions of the area table whose nearer edge lies within
  150 km of the border, five of them touching it, read from the table so that
  a quiet raion is a raion without an alarm rather than a missing one. A rate
  summed over raions would measure how finely an oblast is cut (F76), so the
  band is counted whole: an *episode* starts when the band goes from no raion
  under alarm to one.
* **Per observed minute.** A minute the record did not see is in neither the
  numerator nor the denominator. Unseen is the union of four things: before
  the window's first change; a pipe's coverage gap by the live rule
  (`timeline.feed_coverage`); a stretch of 180 minutes or more with no change
  anywhere in Ukraine, outside gaps, which is a source saying nothing; and a
  minute in which a raion of the band stood in a state that is not a reading.
  The longest quiet stretch outside gaps and silences in the record of
  2026-08-11 to 2026-10-18 is 135 minutes `[measured on the production
  export]`, so the threshold sits above anything the record produced while it
  was speaking.
* **One instrument at a time**: the channel until D-040's switch, the API
  after it. An onset never straddles the switch, and every week names the
  instrument that measured most of it, so a background reaching into August
  says it mixes the two (F155).
* **Calendar weeks**, Monday to Sunday in Warsaw, the current one cut at the
  file's last whole minute. A week with less than half of itself observed is
  not usable and is never compared.

**Six measures, and a verdict that is a position, not a test.** Episodes per
observed day, band hours under alarm per day, the mean episode, raions under
alarm at once, border-raion hours per day, and RCB alerts per week of read
time. Each recent week is placed against the range of the background weeks:
`all_above`, `some_above`, `in_range`, `some_below`, `all_below`. Three more
words say a comparison was not made: `thin`, fewer than two background weeks
carry the measure; `not_computable`, a recent week cannot carry it (no episode
to average, the list not read); `not_assessed`, weekly RCB counts read at two
cadences. The episode verdict is recomputed with breaks under 10, 30 and 60
minutes merged, so a verdict that hangs on how an episode is cut says so.
Nothing is called significant: thirteen weeks are not a sample a test could
rest on.

**RCB, from the register's own walk.** An alert is an alert of
`pl_rcb_recent` (D-062), read over the whole window. How often the list was
read is measured from the reads themselves: at most 120 s apart is fine, up to
the pipe's outage threshold coarse, past it a hole, and a run of one cadence
shorter than six hours is a hiccup inside another. A week with more than an
hour under coarse reads was read coarsely, and a comparison of weekly counts
that mixes the two is not assessed, because a short alert slips between reads
fifteen minutes apart and not between reads a minute apart. "Seen after" is
measured from the time the communique gives; an alert without one has none,
never zero. Around every alert the file carries the band from three hours
before it to two hours after, in five-minute steps, at observed minutes only;
the oblasts most often under alarm at each voivodeship's alerts, every oblast
tied at the top named; and simple rules held to the record, at least k raions
of the band under alarm at once for k from one to ten and an alarm in a border
raion, each with how often it fires per observed day, how many of its firings
no alert met, and the share of alerts it preceded.

**Silence is not calm, in each place a count could take it for calm** (the
release's review, F200). A rule's firing counts where the days are counted:
begun at an observed minute of the API's era after the RCB record began, with
the list read for every minute of it, since a firing the list was not read
through could not have been seen to be idle. Idle is judged against every alert of
the window, including one the band was not observed at, which is still an
alert. An episode is "without an RCB alert" only if the list was read for
every minute of it. A choice's coverage is over its own weeks' days and never
over a week left out between them. The run of long days closes the recent
weeks, walked back from their last day, so a Monday's week, not usable yet,
does not end every run. The window's weeks are the weeks of its last minute,
so a file written in a Monday's first minute holds thirteen weeks, and an
alert of a minute the window does not hold waits for the next file.

**What the file refuses to say.** No probability, no projection, no model of
the war fitted to thirteen weeks. The speed under `rings` is the apparent
speed at which areas east of the band declared alarms before it, fitted
through the rings up to 450 km and spread over 300 seeded resamples; it is
never the speed of anything flying.

**Not taken.** The comparison computed in the browser, or anywhere but here.
The two instruments pooled into one series. A significance test. The read
cadence taken from a unit file instead of the reads, which say what happened.

**D-057 is not amended.** It refuses every rate, trend and comparison between
windows over the Air Force's nightly figures, which are theirs to state and
ours only to arrange. Every figure here is this record's own: minutes it
observed and alarms it recorded.

**Held by** `tests/test_analysis.py`, whose expected figures are worked out
in the test from windows written by hand, one rule to a case. Sixty-six hand
mutants of the module, the review's sixty adapted to the repaired module and
six for its repairs: 63 killed, and of the three survivors two cannot change
the file from consistent inputs and one is reachable only through noisy
resamples `[measured 2026-10-18; listed in docs/reviews/0.61.0.0.md]`.
`tools/contract_check.py` (`check_analysis`) holds the shape a reader relies
on.

**Additive.** A new file at its own version: `state.json` stays at schema 3
and `timeline.json` at its own. A minor release under D-021, with its review.

**Reopening condition.** A reader's question the comparisons cannot answer
without a model; a constant the page states changing, which the consumer
refuses by name; the list read at a third cadence; or the hourly run on the
host costing more than its hour, which T94 measures at the install.

## D-063. The declared level reaches a reader: the source's word beside an open alarm, for as long as the source lists it

Date: 2026-10-01, rewritten 2026-10-04 before release. Status: adopted. D-050's
open half closes with it, on the reading the install takes first (below).

**Decision.** `state.json` carries the level the Ukrainian source declares for
an open alarm, and `timeline.json` carries it for every moment of the week.
Every entry of `areas[].kinds` gains `level`: `{"word", "declared_at"}` or
`null`. Every entry of `areas[]` gains `level`: the same two fields plus the
`kind` it was taken from, or `null`. A top-level `alert_levels` block,
`{"source", "recorded_since"}`, is present when the cycle read the stream and
absent when it did not. `timeline.json` carries the same fields on every area
interval, because an interval is an `areas[]` entry, and `areas.levels`
(`recorded_since`) beside the layer. The operator asked for it on 2026-10-01
and settled S-25, the consumer's open question, in the same exchange: the map
fills an alerted raion by the level, and the slider shows the level at past
moments in the same release.

**The rule.** A kind wears a level only when it is ACTIVE, and then the newest
declaration on its `(area_id, kind)` key that the source stamped at or before
the moment and whose newest listing is no older than the read in effect at the
moment (below): a declaration stands from its own stamp until a read asked
after its newest listing has its page in hand.
`mavo/levels.py` holds it; `report.area_picture` hands it ACTIVE kinds and
nothing else; `compose` asks it for the present and `timeline.area_layer` for
every instant its answer can change: a declaration's stamp, the moment a read
asked after its newest listing first had its page, and the opening of the
record. `tests/test_d063_levels.py` holds the two to one answer at every
interval edge and a tick either side, over generated alarms from two sources
and a level stream recorded the way `collect-api` records it, reverts, refused
polls and slow pages included.

**What the read listed, recorded.** The adapter hands over, on every poll, the
declaration the API lists as current for every open key: the newest
`createdAt` among the level records of every alert on it. `alert_levels` keys
a declaration on its word and its moment (D-050), so the same declaration seen
on a hundred polls is one row, and until this release that row could not say
whether the latest poll still listed it. Two columns now say so, `first_read`
and `last_read`, the first and the newest read that listed the declaration,
stamped as that read's `feed_attempts.started_at`. Observation, outside the
identity: the hash is unchanged. Additive under D-036, NULL on every earlier
row, and announced on the first opening of an older store by the two
`[STORE-MIGRATED] added alert_levels.…` lines F168 requires.

**Why presence and not bounds drawn from the alert rows.** The first design of
this release bounded a declaration by the newest all-clear on its key and, after
a first review, by the alarm's start less two minutes. A second review found
three roads to a wrong level, each from the row the bound was drawn from, and
reproduced the first on the week recorded from the production store: an alarm
re-asserted after a spurious all-clear is dated by its observation (D-044),
and two of the week's four re-assertions published no level, for 8 and for 70
minutes, while their own rows carried `api_level: Yellow` `[measured
2026-10-04 on tests/fixtures/store_week_2026-09-26.sqlite3.xz, whose level
stream was rebuilt from the api_level the alert rows carry; re-run by the
session from the reviewer's script]`. The second:
the channel writes rows on the same key as the API, because `AIR` maps to
`UNKNOWN` on both paths, so a channel row stamped after the API's start drew
the bound past the API's own declaration. The third needs no row at all: an
AIR and an URBAN_FIGHTS alert on one raion fold into one key, and when the
air alert ends the API lists the older alert's record as current again, a
record the table already holds, so the newest row on the key stayed the ended
alert's level for as long as the other alert stood. Presence answers all
three, and needs no bound at all: a declaration the read stopped listing is
gone at that read, whatever the rows say. F196 records the design and the
review.

**Which read is in effect.** A read speaks from the moment its page was in
hand, `started_at` plus `elapsed_s`, and not from the moment it asked; at a
moment, the read in effect is the newest by `started_at` among those whose
page was in hand by then. The all-clear a read derives is stamped when its
page arrived, between the two, so a read that spoke from its `started_at`
ended the level of every alarm it ended a second or two before the alarm
itself, and the week carried an open alarm the source "lists no level" for at
the end of every levelled alarm. A read asked later says something newer
whichever page arrives first, so a slow page never takes the place of a
faster later one. The presence record opens when the first read that
recorded its listing is in effect, and `recorded_since` is that moment. F198
records the defect.

**The order the collector writes in.** The level stream first, stamped with
the read, then the alert rows, then the read itself (`mavo/cli.py`,
`_cmd_collect_api`). Only a recorded read is ever in effect, so the read must
not be on record before what it listed is: recorded first, a report cycle
landing between the two would find a read that listed nothing and publish
every alarm without its level for a cycle. A failed append now leaves the read
unrecorded as well, which `newest_read_at` reads as the truth it is: the data
of that poll did not land.

**One replay, one horizon.** A report cycle replays the store for the alert
rows and then queries the declarations, and `collect-api` may write in
between. Every reader of the stream (the report loop, the one-shot report,
`timeline --out` and `timeline --at`) therefore takes the newest read on
record *before* its replay, `read_horizon`, and uses no read after it: a read
is recorded after its rows, so every read up to that one has its rows in the
replay. The declarations are queried after the replay, so every alarm the
replay holds finds its own listing. Taken after the replay, the newest read
could be one whose all-clears the replay lacked, and the alarm it ended was
published open without its level for a cycle (F198).

**Why only ACTIVE.** UNKNOWN is the source having told us nothing about the
alarm; the last word it said, shown as the current one, is silence rendered
as a colour. PARTIAL_CLEAR is the channel's, and the channel carries no level.

**The area's level is the loudest kind, not the headline.** The headline is
chosen by state and stamp, so an artillery alarm raised after a red air alert
names the area while carrying no level. `KNOWN_WORDS` orders the two words the
API has used, `Yellow` below `Red`, in the order of the Ukrainian resolution
of 2026-09-04 `[reported; the consumer's ROADMAP S7 cites it]`; a word outside
them ranks above both, so a new word reaches the loudest slot rather than
hiding behind a known colour, and the consumer renders it as an unrecognised
level and never as the nearest colour it knows (D-050). Ties go to the later
declaration, then to the kind's name.

**`null` and absent are two answers, and the record has a start.** `level:
null` is the source listing no level for this alarm at the read in effect; a
missing `alert_levels` is this producer not having read the stream that cycle,
and a failed read of it drops the key for one cycle, prints `[LEVELS-FAILED]`
and leaves the alerts alone; a week whose read failed is written without
`areas.levels`. `recorded_since` is the moment the first read that recorded
what it listed had its page, which is the first API poll after the install
that listed a level: before it every level is unrecorded, never absent, and
on a store that has not polled since the install it is `null`.

**Additive against schema 3**, for D-034's reason: an optional field does not
break a consumer that ignores it, so the version does not move under D-020. A
minor release under D-021.

**What this rule cannot see, stated.** `last_read` holds the newest listing,
not every one: a declaration listed, then not listed, then listed again while
its alarm stayed open reads as listed in between. That needs one declaration
to leave and return with no newer one listed meanwhile, which a key whose
alerts only gain records does not do. An alarm that ends and another that
begins on one key between two polls leaves no alert row, because the key never
left the list; the first alarm's level stops at the first read that no longer
lists it and the second's starts at its own stamp, but the area keeps the
first alarm's `since` (a property of the alert fold, older than this
release). And a payload that renames or moves `activeAlertLevels` empties
every listing: every alarm reads `null` while the unknown-key canary prints
the new name.

**Not taken.** `feed.json` and `history.json` read no level. Nothing
aggregates levels over a window, so D-050's split-off question, whether a
colour means the same thing one week as the next, has no claim here to
answer. Nor does the adapter date its all-clears by the read's `started_at`
to meet the level's clock: that would move every all-clear by its fetch time
and change what a row means for the sake of a field beside it. The legend
sentence D-050 promised to correct in the release that first shows a level
is the consumer's, and its D-S94 corrects it.

**The reading that closes D-050's open half.** D-050 set its condition on
content - at least 50 level changes inside open alarms across at least 15
keys - and named 2026-09-12 as the earliest reading; that reading was never
recorded (F195). It is the first step of this release's install, before
anything is tagged: `mavo level-reading`, whose module `mavo/level_reading.py`
(sha256 `bbc32eb75919e173393fdbafee2cd804e3fd6afdafd1bf29ce59cda9b223e321`)
imports nothing from this package, so the host's own python3 runs it from
stdin as the store's owner before the release is installed, read-only (D-038,
as `mavo/recorder.py`); its count, its thresholds and its verdict are pinned
by `tests/test_level_reading.py`. The install stops unless it prints
`D-050 condition: MET`; a reading that is not met leaves the host as it was
and the release waits for the next one. Its three figures - the changes and
their keys, the vocabulary, the age of the newest declaration on every key
the API holds active - are recorded with T93's after the install.

**Reopening condition.** The API renaming or moving `activeAlertLevels`, or
using a word outside `KNOWN_WORDS` (the unknown-key canary surfaces the first;
only the map's unrecognised level surfaces the second); a reading in which
alarms the source lists a level for publish `null` at a measured rate; or a
declaration that leaves the listing and returns while its alarm stays open,
which `last_read` cannot see.

## D-062. Two days of RCB alerts reach a reader per voivodeship: what painted from the week's own walk, why it stopped from the lists

Date: 2026-09-28. Status: adopted.

**Decision.** `state.json` carries `pl_rcb_recent`, the trailing forty-eight
hours of RCB air alerts: one row per voivodeship with an alert that painted or
an all-clear RCB announced in the window. An alert carries RCB's `valid_from`,
the stretches it painted, and `ended`, which says why its last stretch
stopped: a reason from a closed list of five, the moment, whose clock that
moment is on, and the communique that ended it where one did. An all-clear
carries RCB's stamp for it, the read that first listed it and the alerts
D-055 paired it with. The window lists `unread`, the stretches the reads could
not cover. The operator asked for it on 2026-09-28, for the areas page, in
those words: which voivodeships had RCB alerts in the last forty-eight hours.

**What painted is the composer's.** The window is walked by
`timeline.rcb_layer`, which asks `poland.warnings_verdict` at every instant
the verdict can change, so what this key calls painted at a moment is what the
map painted then and what the slider repaints there. The test asks
`warnings_blocks` directly at the first instant of every stretch, at its last
tick and at its end, and at a sample of window ends compares the alerts still
open with the list the composer paints; the two agree or the gate fails.

**Why it stopped is read off the lists, not off the verdict.** The verdict
drops a communique whose `valid_to` has passed, so from the verdict alone an
alert rewritten into an all-clear that had already expired by the next read,
or one whose `valid_to` RCB moved into the past, reads as withdrawn. The end
of a stretch is read instead off the list the store recorded at the read where
the painting stopped, version by version, with the composer's own readings of
a row: `classify` for threat or all-clear, `_issued_at` for the issue time,
`expiry_instant` for `valid_to`.

**Why five endings, and why each names its clock.** The week recorded from the
production store ends its eight alerts in four ways `[measured,
tests/fixtures/store_week_2026-09-26.sqlite3.xz]`: three rewritten in place
into their own all-clears, three past a `valid_to`, one swapped for a separate
all-clear at a single read, one taken off the list with no all-clear at all.
D-055's pairing, which needs the alert and its all-clear in one list, ends
none of them; the map was right each time anyway, because each alert stopped
painting on its own terms: rewritten into an all-clear, past its `valid_to`,
or gone from the list. A reader asking whether an alert was called off gets a
different answer from each, and the moment has a different owner, which
`clock` names: `rcb`
for a stamp RCB wrote, `read` for a read of this pipe, which only bounds the
change, from above for a rewrite or a withdrawal and from below for an end
nobody read. In order of preference, the publisher's own words first, then a
field running out, then an absence:

- `rewritten`: the same id listed as an all-clear. RCB keeps the alert's
  `valid_from` on the rewrite and moves `updated_at`: the three of the week
  carry stamps 3.7 to 9.5 minutes before the read that saw each `[measured]`,
  so `at` is that stamp, on RCB's clock, and the read, on its own, where the
  stamp does not convert.
- `all_clear`: an all-clear naming the voivodeship, issued after the alert,
  listed at the read where the alert stops painting. D-055's pairing is this
  case and so is the swap. The alert's issue time is its version in that list
  where it is still there, as D-055 compares them, so an alert whose
  `valid_from` RCB moved back to before a standing all-clear ends at that
  all-clear. `at` is RCB's stamp for that all-clear, the `announced` its own
  line carries, on RCB's clock, and the read where that stamp does not
  convert. Not its `valid_from`: an all-clear that was itself an alert
  rewritten keeps the moment that alert was raised.
- `expired`: the `valid_to` of the version last listed passed before the read;
  `at` is that `valid_to`, RCB's clock. At the instant of `valid_to` itself an
  alert still stands, as `poland.is_expired` has it, so one gone from a read
  taken at that instant was withdrawn.
- `withdrawn`: off the list, or no longer naming the voivodeship or the air,
  with none of the above; `at` is the read. The first read without the week's
  one case came 4.5 minutes before its `valid_to`, and the first reads without
  the three that expired came 2.7 to 14.8 minutes after theirs `[measured]`.
  A read only says a communique is gone, not when it went, so the withdrawal
  may be the feed's own early expiry rather than an act of RCB `[inference]`.
- `unread`: the communique block went `null`, and how the alert ended is not
  known; `at` is the last read before that, the last one that saw the alert.

**Which all-clears are the window's.** Every version the composer classifies
as an all-clear, in any list the window holds, per voivodeship it names, when
RCB announced it inside the window. `announced` is RCB's `updated_at` of the
first version that is an all-clear, which for a rewrite is the rewrite and not
the alert's `valid_from`. So an all-clear RCB announced before the window is
not one of its events, even when the window opens on a stretch that could not
be read; only one whose stamp does not convert falls back on the first read
that listed it.

**Why the window lists what it could not read, and at the pipe's threshold.**
The sentence a reader wants most is the one about the voivodeships the list
does not name, and it is only true across a window the reads covered.
`unread` joins three kinds of stretch: two reads of the list further apart
than the RSO pipe's own outage threshold, `silence_is_an_outage_s`, from the
last read before the gap to the next, and open at the end when the newest read
is older than that, each clipped to the window; the verdict's `null`
stretches; and the stretch before the first poll when the record starts inside
the window. The threshold is the one the `sources` block judges the pipe by,
taken from the same table, so the two use one number. They still count
different reads: `sources` every list the pipe fetches, this key only the
`ogolne` list the air communiques are in. The first draft of this
decision used the verdict's hour-old ceiling alone, on the argument that the
key describes the map; the review of the release found that an empty `unread`
then vouched for up to an hour without a read, and the pipe's threshold
replaced it. Even empty, `unread` speaks of the reads and not of RCB: an alert
raised and taken off the list between two reads is never seen. In the week,
every alert stayed listed for more than an hour and a half, and the
shortest-lived air communique, an all-clear, was on the list at reads fifteen
minutes apart and gone within half an hour of the first `[measured]`; the
reads are a quarter of an hour apart while the pipe delivers. So a consumer
may say that the reads found no alert elsewhere when `unread` is empty, must
name the gaps when it is not, and may not say that RCB raised nothing.

**Why beside the live list and not inside it.** D-057's reason: `pl_warnings`
is what paints now, and a walk over two days of lists has more ways to fail
than one read of one list. The key has its own guard in the report loop and
goes `null` alone, `[RCB-RECENT-FAILED]` on stderr. Absent is what it is for
`pl_warnings`: this producer never polled RSO. The walk reads the store apart
from the live key's read, so a poll written between the two can make them
disagree for one cycle, and the next cycle reads both again.

**What stays out.** The communique's text, which the live key carries for what
is standing; two days of bodies on every push would buy a paragraph nobody
asked the list to hold. Any count: the lists are the counts, and one number is
one fewer place to disagree. `title` stays for whoever reads the contract and
needs to tell two alerts apart without the text.

**Not this decision.** The register of RCB alerts over 7, 30 and 90 days the
operator committed to on 2026-09-24 answers another question and remains its
own key; `summarise` takes any window, so it can walk longer ones when that
key is built. And the recorded week meets one of D-055's reopen conditions:
RCB moves `valid_to` while a communique stands, later (23362967 went from 23:59
to 02:00) and earlier (the all-clear 23364006 went from 23:59 to 06:00). That
is T86's to act on, and nothing here changes D-055.

**Cost.** About an eighth of a second a cycle over the recorded two days,
2,705 B compact, and 3,913 B added to `state.json` as the contract writer
indents it `[measured in the session's container]`. The host's figure is
T92's.

**Reopen if:** T86 finds an end these five words do not name, or a rewrite
whose `updated_at` does not move; the page needs a window other than
forty-eight hours; or the cycle's cost on the host asks for the key to be
composed less often than the contract is written.

## D-058. The past week reaches a reader as one file of intervals, each layer on the clock its data has

Date: 2026-09-27. Status: adopted. Answers: the question D-054 left open.

**Decision.** `mavo report --timeline PATH` writes `timeline.json` from the
same replay and at the same moment as the other files: the trailing seven
days, as half-open intervals `[from, to)` of what the live contract said or
would have said, per layer, and per pipe the stretches in which the record is
incomplete. Areas are intervals per area carrying the contract's own area item,
the place written once under `places`. The communique keys are intervals of
the exact `pl_warnings` and `pl_all_clear` values. The airspace is intervals
per drawn zone, each outline written once under `geometries`. Coverage lists,
per pipe, the stretches after its first poll in which the live `sources` rule
would not have said `delivering`. The operator chose one interval file over
day files and over a range query on the site host on 2026-09-27, with the
plan's reasons: day files cost seven fetches to scrub one week and cut every
night at midnight; a range query costs a request per slider move from a phone
that may have one bar, and a store read on the host that must not fail, which
is D-018's line.

**Two clocks, one per layer, each the only one its data has.** The picture of
an area at a moment is `compose` over every event the source stamped at or
before it: what the store knows today about that moment, rows that reached it
later, after an outage, included. The other reading, the rows ingested by that
moment, would replay what the page said then, blindness included, as if it
were the sky; the blindness has a layer of its own. The Polish lists have no
clock but the read that saw them, so their picture at a moment is the newest
list read at or before it, and a change reaches the file up to one poll late:
RSO is read every 900 s plus up to 60, PAŻP every 300 s plus up to 30
(`docs/DEPLOYMENT.md`).

**One rule, two implementations, and the test that holds them together.**
Nothing in `mavo/timeline.py` decides what a moment looked like. An area is
named by `report.area_picture`, the rule `compose` applies; the communique keys
by `poland.warnings_verdict`, the rule `warnings_blocks` applies; a zone by
`poland.airspace_reading` and `poland.drawn`; a pipe by the threshold
`liveness.measure_feed` applies. The module's own work is finding every instant
at which one of those answers can change, and asking there. The test takes the
file's picture of a moment, built by selection alone, and the live rules asked
about the same moment directly, at random instants and at every boundary a tick
either side; the two must be equal. `mavo timeline --store --at` and
`--file --at` print both sides in one shape, so the same comparison is a `diff`
on the host.

**What the file refuses to say.** A cycle whose replay failed writes no file,
because a week folded from an empty log is a week without alerts. A moment
outside the window is refused rather than answered with nothing. Before a
pipe's first poll the file says where its record starts and never draws an
empty layer there. A stretch without reads is a gap, not a stretch without
change (D-054).

**Stamps at microseconds.** A communique valid until 23:59:00 is valid at
23:59:00 and not one tick later, so the interval ends a microsecond after it.
Rounded to the second, the file and the rules it is checked against would
disagree by a tick at every such edge.

**The slider's step is not the file's.** The consumer steps in fifteen minutes
(the operator's decision of 2026-09-27, against five); the file carries
intervals, which no step rounds. A state shorter than the step is in the file
and may fall on no stop of the slider, and saying so is the consumer's work
(D-S92).

**Deployment order, D-048's.** The consumer's `timeline` target and
`/timeline.json` route first, then the push unit's third file, then the flag,
because the forced command refuses a target it does not know and the other
order fails every push in a journal nobody reads. Before the flag enters the
unit, T90 measures the file and the cycle on the host, and `--timeline-every`
lets the unit pay the cost less often without a release if the figure asks for
it.

**Cost, measured on a recorded week and not yet on the host.** For the week
ending 2026-09-26, recorded from `vm-mavo` by `mavo record-week`, the file is
1,143,022 B as written and 113,149 B gzipped; nine tenths of it are the 3,753
area intervals, beside 26 communique intervals, 174 zone intervals and 8 gaps,
all eight on the channel `[measured in the session's container]`. Written every
thirty seconds that is about 3.3 GB a day through the push unit `[inference]`.
The cycle's cost on the host, with the whole log replayed, is T90's,
measured on the installed release before the flag goes into the unit, and
`--timeline-every` is the answer if the figure asks for one.

**On the host from 2026-09-28.** T90 measured the week there at 1,097,908 B
and its build at 5.2 s on the installed release, and the report unit writes it
on every tenth cycle, so the push carries it about every five minutes rather
than every thirty seconds. `docs/DEPLOYMENT.md` holds the reading.

**Reopen if:** the file outgrows a push every thirty seconds at the measured
size; the consumer needs a question that choosing intervals cannot answer; or a
live rule starts to depend on the moment in a way this module does not know as
a change point, which the agreement test is the place to see first.

## D-057. The nights are published as a series, and clause 8 of D-056 is amended

Date: 2026-09-24. Status: adopted. Amends: D-056 clause 8 and its one-sentence
exclusion list.

**What D-056 said, and what it was protecting.** Clause 8 kept the nights
before the last one internal, on the ground that a series of nights is a trend
and this project does not publish trends about somebody else's war. The
sentence below it ruled out "an interception rate, a series, a figure nobody
published". The thing worth protecting there was never the second word. It was
the third and the first: a figure nobody published, and a claim of ours wearing
the Air Force's name.

**What is decided now.** `state.json` carries a second key, `strike_history`,
holding one point per night for ninety nights and three windows over them, and
the page draws those points as a column each. Each column is a figure the Air
Force published for that night, standing beside the others. Nothing is
interpolated, smoothed, averaged or extended.

**Why the amendment rather than a new rule beside the old one.** A single night
cannot be read. `Zestrzelone: 186` tells a reader on the Polish side of the
border nothing at all unless they already know whether 186 is an ordinary night
or the worst of the quarter, and that is precisely the question the block was
built to answer. Withholding the comparison does not stop a reader making it;
it sends them to make it somewhere that computes rates from figures with no
provenance at all. Publishing the nights side by side is the cheaper honesty.

**What stays ruled out, and this list is the decision's real content.** A rate
of any kind, an interception percentage, a moving average, a mean per night, a
trend line, a projection, and any sentence comparing one window with another.
The page states sums and a peak, both of them additions over figures the Air
Force printed, and says nothing about direction. The difference the amendment
turns on: putting their numbers next to each other is arrangement, while
dividing one by another is an argument.

**The one new piece of arithmetic, and the guard on it.** A window sum adds
figures across nights, which D-056 had not allowed. It ships with the count of
nights that went into it and a completeness flag, so the page writes `co
najmniej` whenever the count falls short of the window, and a night with no
figure is drawn as a gap. A sum over 89 of 90 nights presented as the total for
ninety would be exactly the claim this project refuses, one aggregation up.

**The series is dense, and that is the second guard.** One entry per calendar
night of the longest window, read or not. A series carrying only the nights it
has readings for would draw four columns spread evenly across seven days, and
the three dead days would not be missing from the picture - they would be
invisible in it, which is worse, because the chart would look complete. A night
nobody read and a night read that gave no figure are both blanks and are told
apart by `read`, because they are different claims about us.

**Anchored on the clock, not on the newest row.** The last seven days is seven
days of the calendar. A window ending at the newest night in the store would
slide backwards with a dead pipe and keep reporting a full week, which is the
shape of F85 one window out. One exception, and it is data rather than a
threshold: the night in progress has no summary until morning, so a window ends
on today's Kyiv date when a reading for it is held and on yesterday's when it is
not. A clock-hour cutoff would be a number to defend at every change of time.

**Cost.** 9,906 B added to `state.json` in the writer's own formatting, 1,048 B
compressed `[measured, the recorded corpus folded at ninety nights]`. The
windows are the same triple as `history.json` and the constant is imported
rather than written again. **Amended by D-070 (0.63.2.0):** the windows are 7, 30,
90 and 180 days and the whole record, and the constant is the strike tally's
own.

**Reopen if:** a reader is measured reading the chart as a forecast; or the
window sums start being quoted outside the page without the coverage count
beside them; or the series is asked to carry a figure the Air Force did not
publish for that night.

## D-056. The strike tally publishes the Air Force's own figures, and one night at a time
Date: 2026-09-22. Status: adopted

**Decision.** MAVO reads the Ukrainian Air Force's morning summaries from the
public channel `@kpszsu` and publishes what they state about one night. Ten
questions were put and answered together, and they are the whole decision:

1. The block a reader sees is headed `Bilans nalotu`, with a fixed attribution
   line naming the Air Force and the channel wherever a figure renders.
2. No border cut in version one. Splitting launches or impacts by distance to
   the Polish border waits on the map layer it belongs to.
3. No language model anywhere in the path. The figures are read by rules that
   can be pointed at, and a rule that misreads a night can be shown the night.
4. The backfill comes from the channel itself, already harvested on the
   operator's machine. Kaggle is a reconciliation oracle, consulted by a person
   and never at runtime.
5. Numbers only: what was launched, what was downed. Geography waits on 2.
6. No live in-attack counter in version one. It would be a claim about the
   present made from a source that speaks in the morning.
7. Day tallies are read and stored, and are not published. They cover hours a
   night tally also covers, and which of the two a reader should see is not
   settled. **Amended by D-070 (0.63.2.0):** both, as two keys, never added.
8. A reader sees the last night. The nights before it stay internal, because a
   series of nights is a trend and this project does not publish trends about
   somebody else's war. **Amended by D-057 (0.57.0.0):** ninety nights are
   published as a series of their own published figures, with rates, averages
   and comparisons between windows still refused.
9. A launched total is published only when the Air Force published one, or when
   the launched list is non-empty and every item in it carries a count. The
   non-empty condition is the amendment: `all(...)` is true of an empty list,
   and the first wording would have rendered a night we failed to read as a
   total of zero.
10. Their sentence saying some weapons did not reach their targets is stored
    verbatim and never computed with. It stands in 22 of 97 summaries
    `[measured, the corpus of 2026-09-22]`, and it is their category, not a
    residue of ours.

**What this rules out, in one sentence.** An interception rate, a series, a
figure nobody published, and a count filled in for an item the Air Force left
unnumbered. A count they did not give is unknown and renders as not given.
(`A series` was struck by D-057; the rate, the unpublished figure and the
filled-in count stand.)

**The one piece of arithmetic allowed** is on their own figures: a single
unnumbered item closed by their own total, marked as derived. Two unnumbered
items stay unknown, because the split between them is not theirs to infer and
certainly not ours.

**Cost, and it is the reason the reader came before the wiring.** Eighteen
summaries were read by hand and every expected figure written down before the
reader ran on them. That order found four defects the 98-message corpus could
not have shown, because 86 of the 91 nights publish no launched total to check
a reading against. A corpus run over a reader written against the same corpus
is agreement, not evidence.

**Reversible?** The store rows are, and cheaply: every row carries the reader
version that produced it, so a rule change re-reads the raw text a row keeps
and the two readings sit side by side. What is not reversible is a figure
published under the Air Force's name, which is why the flagged state publishes
their headline alone.

**Built at 0.56.0.0, with four readings of the specification made concrete.**
(1) On a flagged night the contract carries `downed_total` from their headline
and nothing else: `downed`, `launched`, `launched_total` and `launched_sum` are
all `null`, the inventory included, because the check that flags an inventory
cannot tell a misread inventory from misread items. (2) `downed_total` never
adds up items, even where the reader may: `mavo/strike.py`'s `headline_total`
reads their total or their two headline figures and stops. (3) The key has no
empty state; a store with no readable night publishes `null`. (4) The catch-up's
unbridged remainder is written as `skipped_before=<id>` in the attempt's
`detail`, because `feed_attempts` has no `skipped` column and the gap is
already derivable from `first_id` against the newest `last_id`, as it is for
the alert channel; a first poll on an empty store reads one page. The backfill
of decision 4 is `mavo kpszsu --from-file`, which reads the harvested file and
reaches no network.


## D-055. An RCB all-clear ends the alert it names; `valid_to` is the publisher's day, not the threat's end
Date: 2026-09-16; the meaning of `voivodeship` settled 2026-09-19, before release. Status: adopted

**Decision.** A communique is classified as a threat or an all-clear
(`mavo/poland.py`, `classify`). An all-clear issued at T and naming voivodeship
V ends every threat naming V that was issued before T, on V only. `pl_warnings`
carries live, unended threats and nothing else; a new key, `pl_all_clear`,
carries each all-clear with the ids it ended, per voivodeship. `valid_to` stays
as a ceiling. Every row of both keys names its voivodeship twice: `slug`, the
publisher's slug, which the pairing and any join use, and `voivodeship`, the
feed's name as 0.55.0.0 composed it, which is what a reader is shown.

**What was measured, and it is one pair.** On 2026-09-16 the `ogolne` category
held "Alert RCB" issued 07:05 and "ALERT RCB- ODWOŁANIE ZAGROŻENIA" issued
07:36, both with `valid_to` 23:59 the same day, both about a Russian air attack
on Ukraine `[measured on vm-site from the consumer's rendered payload, and in
the page fetched from the operator's machine at 23:42 - 40 records, both ids
present]`. That page is `tests/fixtures/rso_ogolne_2026-09-16.xml`, and the
pair in it names one voivodeship, `lubelskie` `[measured 2026-09-19]`, so the
clearance of part of an alert's area that the rule below provides for has no
recorded row. Both match `powietrzn`. The consumer at 4.76.0.0 and the producer at
0.55.0.0, which ported the consumer's rule unchanged, painted every voivodeship
the alert named as under an air alert from 07:05 until midnight, about sixteen
hours after the publisher had cleared it. The map claimed a threat the
publisher had ended, which is the wrong colour, for most of a day.

**Why pairing and not an exclusion.** Excluding the all-clear term would take
the clearance off the map and leave the alert painted until midnight, which is
strictly worse than the state that was found: the card at least showed both.
The publisher ends an alert by a second communique, so the reader of the feed
has to do the same.

**The rule, and where each part comes from.** An all-clear must match an air
term and one of `odwołan` (title) or `zakończył się atak` / `zakończono`
(body); the body terms are the publisher's own sentence from the pair.
`brak zagrożenia` is not a term, because a notice that raises an alert will one
day say "na razie brak zagrożenia" and an all-clear read out of a reassurance
would end an alert on the strength of it. Pairing is per voivodeship because a
clearance for two of an alert's three voivodeships is what the publisher said
about two of them. A threat issued after an all-clear is a new threat. A
communique whose `valid_from` cannot be read takes the side that keeps a
warning on the map: a threat with no readable stamp is never ended, an
all-clear with none ends nothing. Every part of this rests on one pair, and
T86 is the reading that confirms or reshapes it over the week T85 records.

**Why a third key.** `mavo-site` 4.76.0.0 paints every row of `pl_warnings`
`[measured, map.py foldWarnings]`, so a clearance published inside that list
would paint. Publishing it beside the list gives the consumer the right colour
today with no release, and a card that says "odwołano" once a consumer release
renders the new key. Both keys come from one reading and share one verdict: what
makes `pl_warnings` `null` makes `pl_all_clear` `null`.

**Two smaller changes carried by the same reading.** Each row gains `slug`:
all 40 provinces on the page carry one `[measured, n=40]` and this parser keeps
no province without one, so the pairing no longer rests on a fold of the name.
`voivodeship` keeps the name, because the consumer prints that field verbatim
as the name in its RCB block, and in the page recorded 2026-09-16 name and slug
differ for four of the eleven voivodeships it names, `śląskie` against
`slaskie` `[measured 2026-09-19, the operator's terminal, on that page and on
the consumer tree]`. The consumer joins its geometry on its own fold of
`voivodeship`, which maps all nine Polish letters, and a slug folds to itself,
so what it paints is the same under either field `[inference from the
consumer's code]`. **Rejected: `voivodeship` as the slug**, which this
decision carried as first built. It would have shown `slaskie` where the feed
wrote `śląskie` until a consumer release mapped slug to name, and so would
have needed that release first; the added field changes nothing a reader sees
and asks for no order. And the lead sentence the feed repeats inside
`<content>` is not concatenated twice `[measured, both rows of the pair]`.

**Reopen if:** T86 finds a threat the publisher ended without a communique this
rule recognises, or an all-clear that names voivodeships the alert did not; or
the publisher's `valid_to` starts to move with the threat.

## D-068. The week's RCB record is checked against RCB's own list

Date: 2026-11-01. Status: adopted. Defect: F205.

**What happened.** F203 (55 hours unread, 2026-10-21..23) was noticed by eye
two days late: no control compared the store with what RCB published. On
2026-11-01 the operator could not tell from the site whether an empty RCB layer
was the publisher's state or a fault, and two hours of diagnosis from the host
were needed to show it was the publisher's.

**The rule.** `mavo rcb-audit`, run every three days, compares the Warsaw days
on which gov.pl/web/rcb/komunikaty lists an air-threat alert with the days on
which the store holds an air-threat record, over the seven days before the
run, so each day is checked two or three times and gov.pl's lag is covered. A
day gov.pl lists and the store lacks exits 3; a day the store holds and gov.pl
lists not is reported only, because gov.pl folds per-voivodeship dispatches
into one entry a day and does not list notices from other issuers (the
Military Police's lost-drone notice for pomorskie of 2026-10-27 is one, and it
is shown, by the operator's ruling); a page with no "Alert RCB" title at all is
refused, never read as a quiet week.

**Rejected.** Comparing counts: gov.pl lists one entry per day and kind while
RSO carries one record per voivodeship and dispatch (lubelskie issued four on
2026-10-19), so the only unit the two share is the day. Requiring "RCB" in a
communique before it paints: proposed in this release and withdrawn, because a
non-RCB air notice such as the Military Police's is information the reader
wants.

**Reopen if:** gov.pl starts listing one entry per dispatch, or the audit's
first host run finds the list page shaped differently from its fixture.

## D-069. A reservation announced by an AIP supplement or a NOTAM is drawn

Date: 2026-11-01. Status: adopted on the operator's decision. Amends D-054's
airspace predicate (consumer D-S82, decision A). Consumer side: D-S99.

**What happened.** On 2026-11-01 UUP held 113 PLANNED and 0 ACTIVATED
reservations while TSA EPTS551 stood over lubelskie under SUP32/26 until
07:00 on 2 November `[measured on vm-mavo]`. Every day since 2026-10-01 with no
ACTIVATED status in any snapshot (10-11, 10-24, 10-31, 11-01) was a day off,
so the layer was empty exactly when the duty office was not marking
activations `[measured: max ACTIVATED per day from feed_snapshots]`.

**The rule.** `poland.basis` reads a reservation as switched on when it is
ACTIVATED, or PLANNED with `SUP` or `NOT.` in its remarks; the latter is drawn
with `basis: "published"` in its properties, a key carried only on that case so
every shape recorded before reads byte for byte as it did. The timeline's
change instants follow the same predicate.

**Reopen if:** PAŻP starts marking SUP reservations ACTIVATED on days off, or a
SUP reservation is shown withdrawn while it stays in the plan.

## D-070. Day summaries are published beside the nights, and both series run to half a year and to the start of the record

Date: 2026-11-22. Status: adopted on the operator's decision. Amends D-056
clause 7 and D-057's windows. Consumer side: D-S104.

**What the operator asked for.** A day tally beside the night tally, and both
with five spans: 7, 30, 90 and 180 days, and the whole record.

**Clause 7 is settled, and in the only way that keeps it true.** It held day
tallies back because they "cover hours a night tally also covers, and which of
the two a reader should see is not settled". The answer is both, never added:
`strike_day_tally` and `strike_day_history` are keys of their own, shaped like
`strike_tally` and `strike_history` with the date called a day, and a day
carries the hours its own sentence names (`period`, Kyiv time, read and never
assumed: 06:30-18:00, 06:30-19:00 and 07:00-19:00 all stand in the corpus).
The night of the same date begins at 18:00 of the day before and runs into the
morning, so about two hours of every day are also inside a night `[measured
on the texts]`; a sum of the two would count them twice.

**What a day may print.** A day summary has no headline, so every figure on it
is our reading of their sentences. `downed_total` is their downed items added
up, only when every item carries a count, which is decision 9's rule on the
downed side (`kpszsu.downed_sum`). **A flagged day prints no figure at all**:
on a flagged night their headline stands, and a day has no figure of theirs
that is not also ours. A day is checked against itself: something launched
and something downed is read, no class is shot down in greater numbers than it
was launched, and a downed item lacks a count only where their word made it an
estimate. Until reader 6 a day had no check (F206).

**A missing day is the ordinary case and says so.** The Air Force publishes a
day summary on some days only: 6 of the 91 days to 2026-09-22, all from 27
August `[measured, the recorded corpus]`. The series is dense for the reason
D-057 gave, and a day with no summary is `read: false`, which on a day means
only that none is held.

**The windows.** 7, 30, 90 and 180 days of the calendar, then one from the
first date held to the same end (`since_start`). They are no longer the triple
of `history.json`, which keeps its own: the reason D-057 gave for importing it
was the sentences on the page, and the page now names five. The series is
dense over the whole record and `record_start` is published beside it. A
window that starts before the record carries `in_record`, the number of its
dates the record reaches, and its sum stays incomplete: the 89 nights before
24 June in a 180-day window on 22 September are not nights we failed to read, and the
total for that calendar span is not known. D-057's refusals stand unchanged:
no rate, average, trend, projection or comparison between windows.

**Cost.** The series grows a point a day per kind. `strike_history` was 8,702 B
at 90 nights `[measured 2026-10-18, Appendix A]`; on the recorded corpus it is
9,537 B at 91 nights in the writer's formatting `[measured]`, so about 105 B a
night, about 38 kB a year per kind `[inference]`.

**Reopen if:** the Air Force starts publishing a day summary every day, which
would make the blank day a claim about us again; or a day's hours stop being
stated in its text; or the series outgrows the contract's budget.

## D-071. An all-clear RCB writes in the body alone is read by both sentences RCB ends an alert with

Date: 2026-12-04. Status: adopted. Amends D-067, the rule D-055's terms
follow; settles the review's P-10 for every sentence measured so far. Defect:
F209. T86 named this case as the one that reopens D-055.

**What happened.** RCB raised an air alert for lubelskie at 21:03 Warsaw
(23571701), rewrote the record in place into its all-clear at 21:43:14 and
edited it once more at 21:45:19, adding the powiats. The title stayed "ALERT
RCB" and `valid_to` stayed 23:59; the body became "UWAGA! Odwołano zagrożenie
atakiem z powietrza. Brak zagrożenia na terenie Polski." `[measured: the
store's three versions, read 2026-12-04 22:06 UTC, and RSO's
`atak-z-powietrza` list at 22:10 Warsaw]`. No all-clear term read the sentence
and `z powietrza` did, so `classify` called it a threat: `pl_warnings` carried
it, `pl_all_clear` was empty, and `pl_rcb_recent` showed the alert painted
from 21:06:12 with no end `[measured, mavo.org.pl's state.json at 22:10]`.
Left alone, it paints until `valid_to`.

**Why the old terms missed it, and since when.** RCB ends a lubelskie alert
with one of two sentences. "UWAGA! Zakończył się atak powietrzny na Ukrainę.
Brak zagrożenia na terenie Polski." is every all-clear of the week the store
recorded first (2026-09-19 to 26): five records, three of them read first as
the alert and then rewritten, one of those with its title and shortcut
unchanged and the sentence in the content alone `[measured, the recorded
week]`; `zakończył się atak` reads it, 59 stored versions to 2026-12-04.
"UWAGA! Odwołano zagrożenie atakiem z powietrza. Brak zagrożenia na terenie
Polski." is in the store from 2026-10-16: four lubelskie records, five
versions, and one podkarpackie record whose title said `ODWOŁANIE ZAGROŻENIA`
as well `[measured, a read-only pass over all 565,353 stored communiques on
2026-12-04]`. On 2026-10-16 one record carries both, in order: the alert, its
escalation to "Zagrożenie atakiem z powietrza. Znajdź bezpieczne miejsce",
"Odwołano zagrożenie…" at 01:28:13 and "Zakończył się atak…" at 01:55:28, so
the first sentence ends the threat to Poland and the second the attack on
Ukraine `[inference, one record]`. Both say there is no threat in Poland,
which is what this layer paints. The sentence P-10 waited for was stored on
2026-10-16, before D-067 deferred P-10 for want of it on 2026-10-25.

**The rule.** `odwołano zagrożenie` joins `zakończył się atak` among the body
terms. It is the publisher's sentence cut to its verb and object, admitted as
D-067 requires: the positive fixture is RSO's body byte for byte
(`tests/fixtures/rso_atak-z-powietrza_2026-12-04.xml`), the negative fixtures
are an alert that calls off something else ("Odwołano zajęcia w szkołach") and
the negated sentence. Attacks A30 and A31 guard the two sides, each with a
mutation the harness kills.

**Rejected.** The bare verb `odwołano`, for D-067's reason: it reads an alert
that calls off a school day as the alert's end. The whole clause with its
`atakiem z powietrza`: it is no safer, since an air term must match anyway,
and it misses the same sentence with another object. `brak zagrożenia na
terenie polski`, the second sentence both wordings share: D-055 refused
`brak zagrożenia` because a notice that raises an alert may say it of Poland
while Ukraine is under attack, and the longer form is that very sentence.

**Not decided here.** P-9 (an exclusion that wins over the whole text) stays
open. The pass over the store this decision asked for before the tag ran after
the install, at 22:06 UTC, and its own stop line could not fail (F210). Read
by hand instead: all six stored versions carrying the term are all-clears, and
no stored threat says "brak zagrożenia" or carries "odwoł" `[measured]`.

**Reopen if:** RCB ends an alert in a sentence no term reads, which paints the
ended alert until its `valid_to` again; or a notice that raises an alert is
measured carrying `odwołano zagrożenie`, which would end the alert it raises;
or the CAP channel MSWiA opened to this project is measured marking these
rewrites `msgType` Cancel with `references`, which states outright what this
rule infers from prose.

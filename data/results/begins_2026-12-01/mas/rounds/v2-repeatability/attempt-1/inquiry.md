# Current V2 baseline and prospective discrimination, 2026-12-02

This is outcome-exposed analysis adopted after the operator reviewed the
15-film comparison. It establishes a descriptive current baseline and a rule
for future hypotheses, not a newly confirmed physical mechanism. No raw curves
were re-fitted and no physical experiment was submitted for this update.

## Preserved previous judgment and revision

The earlier `v2-reference/attempt-1` records and campaign Jinja requested another
V2 repeat because pore range 0.211 was described as too wide for a contrast.
They still named run8 as latest measured film, whereas the frozen result snapshot
includes run9 and run10. A new observation cannot reduce an existing range;
the SD estimate may change in either direction. The operator observed clustering
and agreed to use its spread as the context for future hypothesis judgments.
The earlier reference-only requirement is superseded by this dated judgment.

## Evidence actually used

Read `data/results/begins_2026-09-25/{llm,agg,reps}.csv`, November water-bath
`{reproduce,agg,reps}.csv` and `validation_state.json`, canonical warm-start CSV
and metadata, the position-review register and notebook selection rules.
Read current mini-PC `begins_2026-12-01/{llm,agg,reps}.csv` as raw-byte snapshots.
Four September, five November and six current films share the recorded V2 recipe.
The complete selected-film table, all-property cohort summaries, raw current
aggregate/position snapshots and source hashes are in [artifacts](artifacts/).
The [knowledge topic](../../../../../../knowledge/polysulfone_polarclean/repeatability.md)
sets out the observed values, acceptance limits and prospective comparison policy.

Current run5-run10 have E mean 396.8577 bar, between-film sample SD 35.8889 bar;
pore mean 0.3745, SD 0.0827; thickness 136.0232 +/- 4.9872 micrometers.
The numeric-quality sensitivity omits run8 and gives five films, E 386.5924
+/- 28.6303 bar and pore 0.3861 +/- 0.0868. It is not signed manual
acceptance. The arithmetic is descriptive with equal weight per film.
Current run6 has four passing positions, not six; run8 has three of four, not
one. Five current pore estimates are 0.3165-0.3773 and run6 is 0.5370. Retain
run6 in the reference distribution; it is not an independently confirmed effect.

## Comparisons, rivals and unresolved questions

The current E distribution is shifted upward relative to September/November
while most current pore estimates are lower. These shifts are compatible with
a changed process/stock/exposure context or measurement/analysis differences;
the record does not identify a cause. Run6 preserves a high pore estimate and
high modulus, contradicting a claim that higher E necessarily requires lower
pore estimate under this recipe. Current creep strain is also higher, so E
alone does not establish overall mechanical benefit.

September/November/current protocol and acceptance differ: second-bath code
10 versus 30 minutes, RH sampling early versus late in N2 hover, different
November compression position pairs/dates, missing current context, unverified
stock age and calibration parity. Toe subtraction sensitivity retains the pore
mean difference; that is not a common refit or proof of mechanism. The current
six-film record does not justify either an unchanged universal historical error
band or treating all observed variation as independent Gaussian sensor noise.

The next scientific question is whether a feasible controlled change in bath
temperature at fixed N2 exposure120 s and the other V2 settings moves either
objective relative to this current baseline, with a clear tradeoff/repeat plan.
Existing history leaves the joint direction unresolved. Before a condition is
adopted, state predicted directions or the explicit unresolved rival predictions,
plausible effect sizes relative to this baseline, acceptance and independent-film
repeat allocation, and criteria for support/contradiction/inconclusive evidence.
Another V2 repeat needs a named uncertainty, decision consequence and stopping
rule; the existing max-minus-min range is not a sufficient repeat rationale.

## Scope

Operator clarification after baseline adoption: the concern is excessive
same-condition repetition for reproducibility across all recipes. Allocate
repeats by whether their plausible outcomes can change the next condition or
scientific conclusion, compared with testing another condition. Record a stopping
rule and target confirmation to consequential findings or justified drift checks.
Do not require a fixed clean-film count or precise mean/SD at every recipe before
exploring. Provisional findings may remain uncertain while informative contrasts
proceed. Six V2 films helped describe current variability but are not a necessary
startup count; a repeat does not itself reduce manufacturing variation.

The six-film snapshot ends with run10 saved at 2026-12-02 03:13:59 mini-PC time.
New saved films must be read and summarized before reusing this count. This
scientific inquiry supplies no live process-health, stock-refill or restart
authorization and changes no saved recommendation or physical journal.


## Prepared OpenRouter candidate, 2026-12-02

The operator-requested Mini PC recovery generated a fresh recommendation using committed template 27d8069c and all six completed films. The staged candidate changes bath_temp from 16 to 10 C, holding polymer17 wt%, additive0, mixing25 C, speed15 mm/s, N2 true, exposure120 s and first bath1800 s. This is an OpenRouter proposal, not a new measurement or independent design review. The joint response direction remains unresolved; compare this exploratory contrast with the dated between-film baseline and allocate confirmation by decision value, without prescribing a repeated-condition series.

The old failed request is preserved. New request 1b04d4d3-54ed-4c3a-90cc-107d4b2d35b1 is prepared and unsubmitted. Checkpoint retains completed measurement processing and recommendation_saved. The Mini PC loop was intentionally stopped; await operator startup without automatic restart/resubmission. Operator manages OT-2 and inventory. Receipt and generation log are in Auto-Membranes-recovery-backups/begins_2026-12-01/openrouter-2026-12-02_11-18-58.


## Operator-discarded 10 C attempt, 2026-12-02T14:30:37-05:00

The operator chose to discard the interrupted first 10 C film and prepare a fresh film under the same saved 10 C recipe. This is replacement of an incomplete attempt, not an independent completed replicate or a zero-valued result. Six completed V2 films remain in the campaign. Request 1b04d4d3-54ed-4c3a-90cc-107d4b2d35b1 is preserved as an abandoned incomplete attempt; its robot terminal status was not re-queried. New request b2767c52-9e16-4a27-a63c-06010d1a5441 is prepared and unsubmitted. No new OpenRouter call was made. Operator manages coupon removal, OT-2 state and inventory. Mini PC loop remains stopped; operator startup will submit the new request using the cached recipe. Evidence and receipt: C:\Users\opentrons\Documents\Auto-Membranes-recovery-backups\begins_2026-12-01\discarded-10c-2026-12-02_14-30-37.

## Superseding correction — 2026-12-03, 17-film reassessment

The original text above is preserved as dated history. Any classification of run11
as an identical V2 repeat is withdrawn: params.json records casting20mm/s versus
V2's15mm/s. There are nine exact V2 films through run14: early run5–10 and late
run12–14. Counts and drift deductions that included run11 as V2 are superseded.
Use [the new integrated inquiry](../../hypothesis-reassessment/attempt-1/inquiry.md)
and [decision](../../hypothesis-reassessment/attempt-1/decision.md) for the complete
17-film record, directional physical rivals, contradictory evidence and current
provisional question. The original provider response is not rewritten.

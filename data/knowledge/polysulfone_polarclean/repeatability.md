# V2 repeatability and prospective effect assessment

Current judgment: the **2026-12-03 retrospective 17-film amendment below**
and its [integrated inquiry](../../results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/inquiry.md) supersede conflicting older claims.

The intervening earlier text is retained as dated history, not a current
instruction to use an invariant six-film baseline.

## Preserved earlier record

Updated 2026-12-02 after the operator reviewed the complete same-recipe
comparison and agreed to use the observed spread when judging future hypotheses.
This is an adopted descriptive baseline, not an independently reviewed causal
explanation or a certified instrument error specification.

## Evidence and applicable conditions

The comparison covers 15 distinct films: four September V2 films, five November
recasts and six completed films (run5 through run10) in `begins_2026-12-01`.
Multiple processing rows and punches do not increase the independent-film count.
There are 50 recorded positions, 48 with passing finite paired objectives.

All have the same eight recorded controls: polymer 17 wt%, additive 0,
mixing setpoint 25 C, bath 16 C, casting 15 mm/s, nitrogen enabled, prebath
wait 120 s and first-bath residence 1800 s. The material/bath records specify
Polysulfone/PolarClean, no cosolvent and water with 0 wt% casting solvent.
Undiluted stock bypasses separate mixing/heating in the current preparation path.

Means and sample SD below weight each fabricated film equally (ddof=1).
They are variation between film means, not within-film punch SD, standard error,
confidence intervals, future-observation prediction intervals or pure sensor error.

| Cohort | Films | Modulus, bar | Compression-derived pore fraction | Thickness, micrometers |
| --- | ---: | ---: | ---: | ---: |
| September | 4 | 279.54 +/- 23.74 | 0.5848 +/- 0.1463 | 147.29 +/- 3.18 |
| November | 5 | 246.70 +/- 73.09 | 0.4583 +/- 0.0817 | 134.33 +/- 8.91 |
| Current, all saved films | 6 | 396.86 +/- 35.89 | 0.3745 +/- 0.0827 | 136.02 +/- 4.99 |
| Current, numeric-quality sensitivity | 5 | 386.59 +/- 28.63 | 0.3861 +/- 0.0868 | 134.68 +/- 4.19 |

The numeric sensitivity requires at least two archived Good Fit=True finite
positive-modulus/pore-in-[0,1] positions and pre-discard curve CV <=0.15.
It excludes current run8; applying it to November also excludes rep1. It is not
the canonical signed manual acceptance workflow. Report the all-film summary
alongside this sensitivity. Do not choose the subset that makes a proposal look
best, or delete measurements. Current run6 remains included in both summaries.

## What the current clustering supports

Current between-film modulus CV is about 9.0%. Five of six pore estimates lie
between 0.3165 and 0.3773; run6 is 0.5370. Run6 has four passing positions,
modulus 377.36 bar and pore estimate 0.5370, exceeding both endpoints of each
November film. One such film does not establish repeatability of that joint
outcome. It is an observation to explain, not an outlier to remove for clustering.

Run8 has three passing fits out of four, not one. Its passing-position modulus
spans 238.53-597.57 bar and measured thickness spans 126.83-184.45 micrometers.
Its pre/post-discard curve CV is 0.3222/0.3320. Run7 has three passing positions;
the fourth failed fit includes a negative fitted pore value and is not a physical
negative porosity measurement. Run6 has four positions, not six. All these
counts come from `reps.csv`, not narrative reports or average-fit log entries.

The six current films supply a provisional current-setup reference for controlled
contrasts. The observed spread does not require indefinite V2 repetition before
any new condition can be informative. An additional observation cannot reduce
the existing max-minus-min range, although estimated SD can increase or decrease.
State which uncertainty another repeat resolves and its stopping rule in advance.

## Repeat allocation for every condition

Operator clarification, 2026-12-02: this principle applies to every recipe,
not only additional V2 references. Reproducibility is assessed throughout
exploration and during targeted confirmation; it is not a universal readiness
gate that every condition must pass before another condition can be explored.
The six V2 films estimate the current baseline, but six films are not a required
startup count or a default allocation for future conditions.

Before choosing a same-condition repeat, state the unresolved question, plausible
outcomes, how each outcome could change the next experiment or conclusion, and
the stopping rule. Compare that decision value with testing a different
condition using the limited experiment budget. Favor targeted repeats for a
promising improvement, a consequential unexpected outcome, or reference drift
after stock/protocol changes. Lower the priority of a repeat whose plausible
outcomes would leave the next choice unchanged. Independent repeats improve
estimation of means and variance; they do not themselves reduce intrinsic
manufacturing variation.

## 2026-12-03 retrospective 17-film reassessment

This amendment supersedes conflicting undated/current claims above while preserving
their dated meanings. New explanations are outcome-exposed hypotheses, not original
prospective predictions. See the [integrated inquiry](../../results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/inquiry.md), its original numerical
artifacts and actual independent review. The prospective choice and criteria are in
[decision.md](../../results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/decision.md). No physical experiment was run
for this reassessment.

**Corrected units and dated regimes:**17 films contain nine exact V2 films:
run5-10 early(n6) and run12-14 late(n3). run11 is speed20 and must never increase
the identical-recipe count. Early equal-film E396.86+/-35.89/F0.37452+/-0.08268
contrasts with late E234.94+/-43.92/F0.51808+/-0.00779. Late CV<=0.15 retains
only run12; do not claim tight precision from the three-film F SD or replace
the measured other films with missing/zero values. No-toe sensitivities still
differ: early n5 E386.59/F0.38611; late n2 E252.48/F0.51451.

**Effective-nitrogen confounder.** The nitrogen cylinder was found empty by the
operator. Effective dry-N2 delivery is not established by the nitrogen=True
recipe flag. Of the early six V2 films, only run5-7 had low coupon RH
(3.78-3.83%, inferred effective dry exposure). Run8-10 had missing RH
(unknown effective treatment). Late V2 run12-14 had high coupon RH
(33.71-37.41%) and are inferred to have ineffective dry-N2 treatment.
The early six V2 films are therefore NOT six certified gas-supplied controls:
three are low-RH-observed and three are unknown. The early/late E shift
(396.86 versus 234.94 bar) cannot be interpreted purely as ordinary same-effective-condition
reproducibility. Effective nitrogen delivery is a visible confounder of the
temperature, speed, exposure-time and bath-residence comparisons.

The older table's 'current six' is a dated early snapshot, not the entire current
campaign. November's five recasts E246.70+/-73.09 overlap the later current E
range, so the shift does not by itself establish equipment failure. Do not pool
all periods as one immutable error band or declare a unique drift cause from
one modulus bin. Repeats estimate variation; they do not shrink manufacturing
variability or guarantee convergence.

**Data tests of simple physical rivals:** Reported thickness changes136.02->132.98um
cannot alone explain E396.86->234.94. Mean E/thickness changes2.9195->1.7630,
and F*thickness50.9488->68.8840um. Mean densification-slope/E changes1.3085->3.0802,
remaining1.3548->2.9278 without toe-subtracted films. Thus one vertical stress
scale or reported thickness scale alone does not describe the curves. These
dependent descriptors do not verify a morphology, sensor or solvent mechanism;
combined processing and physical accounts remain possible.

Logged couponRH changes with period, whereas pooled historical RH/E association
is weak(r~=-0.019 across water records). Treat current RH as an applicability
clue, not a universal humidity direction. No new SEM, independent porosimetry,
calibration or common raw-curve refit was performed. State unresolved state changes
and review actual context before using initial-film comparisons as causal effects.
The next question is a bounded new-temperature screen, not another default V2
repeat or an attempt to force E back into360-430bar.

## Traceable evidence

The current adopted [inquiry](../../results/begins_2026-12-01/mas/rounds/v2-repeatability/attempt-1/inquiry.md)
and [decision](../../results/begins_2026-12-01/mas/rounds/v2-repeatability/attempt-1/decision.md)
retain the previous reference-only judgment and explain its revision.
[Film table](../../results/begins_2026-12-01/mas/rounds/v2-repeatability/attempt-1/artifacts/films.csv),
[cohort summaries](../../results/begins_2026-12-01/mas/rounds/v2-repeatability/attempt-1/artifacts/cohort_summary.csv)
and [provenance](../../results/begins_2026-12-01/mas/rounds/v2-repeatability/attempt-1/artifacts/provenance.json)
contain the numerical evidence and input hashes. Raw-byte current `agg.csv` and
`reps.csv` snapshots are retained in that artifact directory. This dated snapshot
ends at run10; later saved films must be read before later decisions are made.

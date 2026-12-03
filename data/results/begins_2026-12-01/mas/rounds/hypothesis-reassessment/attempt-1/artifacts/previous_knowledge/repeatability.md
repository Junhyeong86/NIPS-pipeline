# V2 repeatability and prospective effect assessment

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
outcomes, how each outcome could change the next experiment or conclusion,
and the stopping rule. Compare that decision value with testing a different
condition using the limited experiment budget. Favor targeted repeats for a
promising improvement, a consequential unexpected outcome, or reference drift
after stock/protocol changes. Lower the priority of a repeat whose plausible
outcomes would leave the next choice unchanged.

Exploratory observations can remain provisional while other conditions are
tested. Do not require a precise mean/SD or fixed number of clean films at every
recipe, insist on shrinking an observed range, or require confirmation of every
small difference. Independent repeats improve uncertainty estimates and evidence
about variability; they do not themselves reduce intrinsic manufacturing spread.
Reserve confirmation effort for claims or choices where that evidence matters.

## Requirements for future hypotheses and comparisons

1. Identify the changed factor, fixed controls, current reference cohort and
   applicable stock/protocol/environment context. State the predicted direction
   and plausible effect size for both objectives before looking at the outcome.
   If the direction is genuinely unresolved, record that uncertainty and which
   rival predictions the contrast can distinguish; do not invent a forecast.
2. Compare the expected shift with the current between-film spread. A 10-bar
   single-film difference is small beside the observed roughly 29-36-bar modulus
   SD and by itself supplies weak evidence of improvement. These SDs are
   descriptive scales, not universal +/-SD pass/fail thresholds or estimates of
   each new recipe's variance. Pore variation is based on a small sample with a
   high-pore observation; a normal single-population error model is unverified.
3. Specify an independent-film assessment plan, fit acceptance, which cohort is
   used, and criteria for support, contradiction or inconclusive evidence before
   interpreting a contrast. More punches improve within-film characterization;
   they do not replace independent fabrication repeats. When uncertainty in a
   mean difference is needed, account for both groups' independent-film counts
   and variability, not just one baseline SD or punch count. The plan may defer
   confirmation during exploration when another condition has greater decision
   value; record the provisional claim and what would trigger confirmation.
4. Judge the two objectives separately and jointly, with units and uncertainty.
   Modulus gain with pore loss is a tradeoff. Lower between-film variability can
   be a useful outcome even without a higher mean. Creep and other available
   mechanical endpoints may change differently; current mean creep strain
   0.1212 exceeds September 0.0732 and November 0.0863.
5. Preserve the prospective forecast and adverse outcomes in inquiry/decision.
   Use unchanged reference replicates when justified by drift, a new stock or
   changed protocol; do not pool all historical campaigns into one fixed error
   band. New recipes may have different variance. Re-estimate the appropriate
   current reference as independent results accumulate; retain previous dated
   summaries, identities and quality sensitivities when updating it.

## Limits and competing explanations

The common recorded recipe does not establish identical physical conditions.
September code (`8b244256`) has a 10-minute second bath; November/current code
has 30 minutes. Execution revision is not bound to every historical film.
Second-bath duration is distinct from the 1800-second first-bath setting.
Coupon RH sampling moved from early N2 supply to the end of cap hover in
October (`6ee5dfdf`), so September/current values have different timing.
Current ambient RH exists for only one of six films, coupon RH for three.
November reps1-3 use test2/4 and reps4-5 test1/3 on different dates. Current
stock age/batch and calibration parity are not established. Physical process,
stock, spatial response and analysis remain rival explanations of cohort shifts.

The canonical warm-start includes only the first September V2 film. September
run2/run3/run4 have signed KEEP positions and passing archived fits but are
excluded by the notebook's unknown-discard-count gate for suffixed aggregates
without discard reasons. Preserve these additional archived observations and
their selection limitation. The canonical warm-start excludes November recasts.

All cohorts report legacy toe fitting/masked-only shift policy. Toe subtraction
applies to detected positions. Before that subtraction the cohort pore means are
September 0.5888, November 0.4892 and current 0.3864; the current lower mean
persists in both saved conventions. No common raw-curve refit, new manual curve
acceptance, morphology measurement or independent porosimetry was performed.
Pipeline post-discard thickness/strain-at-50 retain all measured positions;
other fitted endpoints use passing positions. Curve CV describes aligned
within-film curve consistency; it is not residual fit error or between-film CV.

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

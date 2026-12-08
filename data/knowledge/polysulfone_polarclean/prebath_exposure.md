# Casting and prebath exposure

Current judgment: the **2026-12-03 retrospective 17-film amendment below**
and its [integrated inquiry](../../results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/inquiry.md) supersede conflicting older claims.

The intervening earlier text is retained as dated history, not a current
instruction to use an invariant six-film baseline.

## Preserved earlier record

Current comparison policy (2026-12-02): apply [repeatability](repeatability.md)
when forecasting and evaluating exposure effects. Coupon RH acquisition moved
from early N2 supply to the end of cap hover in October; historical/current RH
values are not equivalent-time measurements. State this provenance limit before
attributing a response shift to humidity, nitrogen or drying.

Updated 2026-11-30 from the exposed historical review. The current additive
concentration is locked at zero. Casting speed, nitrogen state and the time
between casting and immersion remain coupled candidate variables.

The 103 selected water-bath films show casting speed correlations of +0.193
with modulus and -0.351 with fitted pore fraction. Exposure time gives +0.025
and +0.226. Campaign-specific speed correlations change sign. These selected
observations help locate questions and do not isolate speed or nitrogen effects.

Possible explanations involve casting thickness and shear, surface solvent/water
exchange during exposure, and nitrogen's effect on humidity near the film.
The effect depends on the starting solution, exposure conditions and temperature.
There is no morphology measurement here that establishes a skin or pore pathway.
Record ambient/coupon humidity and film thickness and test competing explanations
against actual measured changes.

Water-bath V1 and V2 both use 17 wt% polymer, 25 C mixing, 15 mm/s casting,
nitrogen and 1800 s bath residence. V1 uses 13 C bath and 100 s prebath wait;
V2 uses 16 C and 120 s. Their recipe comparison changes two variables, with
different passing-punch counts and variable recast outcomes. Treat it as a
combined-recipe contrast. For a future exposure comparison, keep bath temperature
and the other process controls fixed and state which response would change the
next recommendation.

The [inquiry](../../results/begins_2026-11-30/mas/rounds/restart/attempt-1/inquiry.md)
and [association table](../../results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/warm_start_associations.csv)
provide the actual evidence. Keep a stable reference recipe when evaluating
whether apparent exposure gains exceed film-to-film variability.

## 2026-12-03 retrospective 17-film reassessment

This amendment supersedes conflicting undated/current claims above while preserving
their dated meanings. New explanations are outcome-exposed hypotheses, not original
prospective predictions. See the [integrated inquiry](../../results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/inquiry.md), its original numerical
artifacts and actual independent review. The prospective choice and criteria are in
[decision.md](../../results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/decision.md). No physical experiment was run
for this reassessment.

**Effective-nitrogen confounding.** The nitrogen cylinder was found empty by the
operator. Effective dry-N2 delivery is not established by the nitrogen=True
recipe flag. Early V2 run5-7 logged couponRH 3.78-3.83% (inferred effective
dry exposure). Late V2 run12-14 logged couponRH 33.71/35.70/37.41% despite
N2=true, and are inferred to have ineffective dry-N2 treatment. Run8-10 had
missing RH (unknown effective treatment). Therefore any prebath exposure effect
attributed to nitrogen or humidity across periods must retain the effective
treatment classification and its uncertainty. Missing RH must remain missing;
it cannot be converted into a False inference.

**Physical hypothesis: prebath moisture changes the solidification starting state.**
Water uptake can move the PSf/PolarClean/water composition toward demixing before
immersion. In the branch where it reduces initial solid-path connectivity and
increases collapsible space, predict E down/F up and densification-slope/E up.
The last direction distinguishes redistributed collapse resistance from uniform
stress softening; F-up needs the stated collapse-space assumption. Humidity/N2
alone does not establish the branch or F sign. Actual platform literature
[Wang et al., sections3.3-3.6](https://arxiv.org/html/2508.10973v1) supports humidity
sensitivity but not a universal humidity-F law or the present120-s effect size.

EarlyV2 run5-7 logged couponRH3.78-3.83%; lateV2 run12-14 logged33.71/35.70/37.41%
despite N2=true. These records prioritize context assessment, not a diagnosis of
gas failure or measurement of film water content. Timing/location parity, stock
age and actual gas exposure are unresolved; missing RH must remain missing.

N2-off E217.42/F0.44872 is lower-E/higher-F than earlyV2 but lower-E/lower-F than
lateV2's mean. Exposure60 E219.91/F0.44542 and300 E196.56/F0.46614 are single
films made in different contexts; they do not establish an optimum at120s.
PolarClean is low-volatility (bp278-282C); rapid room-temperature solvent
evaporation is not an adopted dominant explanation for the exposure response.

**Casting correction:** run11 was speed20mm/s, NOT a V2 repeat. E250.46/F0.56896
is a tradeoff versus earlyV2, not 'worse on both'. Final thickness137.95um is
close to earlyV2 mean136.02um, so faster->thinner->lowerE is not established.
For unchanged load/displacement response a thickness estimate multiplied by a
scales E by a and strain-coordinate F by1/a. Current differences exceed what
the reported small thickness change alone predicts, but independent thickness,
wet-film geometry, shear and contact effects remain unresolved. A speed sign is
not deduced merely by restating this one observed E/F contrast.

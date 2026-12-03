# Polysulfone / PolarClean concentration

Current comparison policy (2026-12-02): the current V2 baseline is documented in
[repeatability](repeatability.md). The November spread below is historical;
compare new concentration hypotheses with the appropriate current cohort, state
expected effect sizes and repeat criteria, and record dilution/mixing changes.

Updated 2026-11-30 from an exposed retrospective review. The current operator
setting is 17 wt% polymer stock, zero additive and a water bath containing
0 wt% casting solvent. These settings bound the current experiment choices.

In the selected 119-film history, polymer concentration has descriptive Pearson
correlations of +0.478 with modulus and -0.534 with fitted pore fraction. The
103 water-bath rows show +0.482 and -0.553. These aggregate associations suggest
a tradeoff worth testing. The October 15 subset gives -0.102 and -0.282,
so the apparent modulus benefit is unstable across campaigns and jointly
varying process conditions. A monotonic improvement rule is unjustified.

A possible explanation is that changing the polymer solids changes both the
load-bearing polymer fraction and the exchange/solidification process.
Film thickness, stock age, casting and exposure also change the measured
compression response. These are competing process explanations requiring
controlled comparisons; the data contain no direct pore-structure observation.

November water-bath V2 at 17 wt% has five independent recasts with finite
objectives and two archived passing punches per film. Their mean modulus is
246.70 bar with between-film sample SD 73.09 bar, and mean fitted pore fraction
0.458 with SD 0.082. V5 at 14.5 wt% has two such films with means 196.21 bar
and 0.778, and modulus SD 107.19 bar. Several other conditions differ between
the recipes. This contrast motivates a reproducibility/reference step before
attributing the difference to concentration or pursuing the largest pore value.

Use the [restart inquiry](../../results/begins_2026-11-30/mas/rounds/restart/attempt-1/inquiry.md)
and its [numeric summary](../../results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/evidence_summary.json)
for source identities and limitations. The recast passing-punch sensitivity
uses archived Good Fit flags and lacks the signed manual position review used
for the canonical warm-start. A new film's punch SD and CV describe that film;
future independent recasts test synthesis reproducibility. A concentration
comparison should hold bath, casting, exposure and residence fixed and record
the different dilution/mixing operation. At the undiluted 17 wt% stock,
`mixing_temp=25` is operationally required.

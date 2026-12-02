# Polysulfone / PolarClean V2 reference inquiry, 2026-12-01

> Superseded current judgment, 2026-12-02: see the [V2 repeatability inquiry](../../v2-repeatability/attempt-1/inquiry.md). The earlier observations, repeat rationale and operational notes below are preserved as history; they do not describe current execution state or impose a new repeat requirement.

This inquiry documents the evidence for establishing a current V2 reference under
the December 1 campaign and the question that follows it. Operator binding:
Polysulfone in PolarClean, polymer stock 17 wt%, additive locked to 0 wt%,
bath containing 0 wt% casting solvent. No experiment, provider call or device
contact was performed for this inquiry beyond the already-saved films.

## Current campaign observations (V2, bath_temp=16 C, mixing_temp=25 C,
speed=15 mm/s, nitrogen=True, coupon_to_bath_wait_time=120 s,
nips_bath_wait_time=1800 s, polymer_wt=17, additive_wt=0)

| Film | Date (EST) | Modulus mean (bar) | Modulus SD (bar) | Pore fraction mean | Pore fraction SD | Punches | Good Fit | Image |
|---|---|---|---|---|---|---|---|---|
| run5 | 2026-12-01 14:12:55 | 430.19 | 77.31 | 0.32615 | 0.02560 | 4 | True | top-edge vertical coverage gap |
| run6 | 2026-12-01 16:14:47 | 377.36 | 21.80 | 0.53703 | 0.04148 | 6 | True | top-edge vertical coverage gap |
| run7 | 2026-12-01 18:22:37 | 365.08 | 23.42 | 0.37730 | 0.0556 | 3 passing, 1 discarded | True | complete vertical coverage, no gap |
| run8 | 2026-12-01 20:19:09 | 448.18* | 152.65 | 0.31655 | 0.01304 | 4 (3 passing, 1 failed fit) | mixed | full vertical coverage, no gap |

*run8 film-level mean driven by one very high punch (597.6 bar); unreliable as a
reference due to CV 0.332 (>0.15 limit) and rep3 failed fit (missing evidence,
not zero).

run8 partial per-punch evidence: rep1 263.8 bar / pore 0.4167 (Good Fit True,
score 93); rep2 238.5 bar / pore 0.29998 (Good Fit True, score 83); rep3 failed
fit with no modulus/pore fraction values (Good Fit False, score 0); rep4 597.6
bar / pore 0.32217 (Good Fit True, score 90). The extreme between-punch spread
(238.5-597.6 bar) and failed fit make run8 unreliable as a reference film, but
its full-coverage image is a positive quality signal.

Ambient/coupon context: run5 had NaN air temp/humidity; coupon 24.44 C / 3.83%.
Run6 had air 24.85 C / 18.22%, coupon 24.41 C / 3.81%. Run7 coupon temp/humidity
and run8 air/coupon values were null (unknown, not zero).

## What the disagreement means

run5, run6, and run7 are all passing-quality films made under the same recorded
V2 recipe. They disagree substantially:

- Modulus: 430.19 (run5) vs 377.36 (run6) vs 365.08 (run7) bar. run6 and run7
  are close (~3% difference), run5 is higher (~12-18% above run6/run7).
- Pore fraction: 0.326 (run5) vs 0.537 (run6) vs 0.377 (run7). run7 is
  intermediate, closer to run5. run6 is the outlier at high pore fraction.

All run5 and run6 punches passed quality. run7 had 3 passing punches and 1
discarded punch (missing evidence, not a zero measurement). run8's failed fit is
also missing evidence. The shared top-edge vertical coverage gap across run5 and
run6 indicated a consistent placement/coating issue; run7's image shows no gap,
suggesting the defect may have been transient or run7-specific -- a positive
quality signal but not by itself a converged reference.

Between-film spread across the three usable films (run5, run6, run7) remains
large:

- Modulus range: 365-430 bar (65 bar, ~18% relative)
- Pore fraction range: 0.326-0.537 (0.211, ~65% relative)

This spread is still too large to interpret a bath-temperature contrast
reliably, particularly for pore fraction where two of three films cluster at low
values (0.326, 0.377) and one is high (0.537).

run8 is unreliable as a reference film: between-punch modulus spread is extreme
(238.5-597.6 bar), film CV is 0.332 (well above 0.15), and rep3 has a failed
fit. Its film-level mean (448.18 bar) is driven by one very high punch (597.6
bar) and should not be treated as a stable measurement. run8's full-coverage
image is a positive quality signal but does not compensate for poor measurement
quality.

## What would consistent repeat results support

If another V2 film produces modulus near 365-377 bar and pore fraction near
0.326-0.377 (consistent with run6/run7 or run5/run7 clustering), it narrows
the between-film dispersion and strengthens the case that V2 under the current
setup yields a reproducible but broadly distributed reference. Four independent
films with passing fits would provide a more stable estimate of current
between-film variability and make a controlled bath-temperature comparison more
interpretable.

## When the bath-temperature comparison should follow

Once a current V2 reference is inspected with at least three to four
independent passing films so the baseline spread is known, a controlled
bath-temperature comparison may follow at fixed nitrogen exposure 120 s and all
other V2 settings. Historical evidence leaves the joint direction uncertain:
water-history bath-temperature correlation is only +0.047 modulus / -0.159
pore fraction, and local single-film contrasts are smaller than V2 between-film
spread. Do not automatically prescribe V2 forever because it was the initial
recipe. State the exact comparison temperature and repeat allocation
prospectively in the campaign inquiry and decision records before submission.

## What disagreement or poor measurement quality would require checking

If a repeat film disagrees with run5, run6, and run7, or shows poor fit
quality, curve CV above the canonical 0.15 limit, or a failed punch, check
fit/curve inspection, film placement (top-edge gap), ambient/coupon context,
stock batch, and mini-PC protocol parity (30-minute vs 45-minute second bath)
before treating the V2 reference as established. A failed fit is missing
evidence, not a zero measurement or automatic refutation.

## When another independent repeat is justified

Another V2 repeat is justified when the current between-film spread is too
large to interpret a bath-temperature contrast. Across three usable films, the
pore fraction spread (0.211) is large enough that another independent V2 repeat
would help determine whether run6's high pore fraction (0.537) is a systematic
shift or ordinary variability, and whether run7's resolved image defect is
reproducible. Another repeat does not by itself establish synthesis
reproducibility; that requires multiple independent films under identical
recorded settings.

## Open questions

- Is the current three-film disagreement within expected V2 between-film
  variability for this setup/stock batch?
- Does a fourth V2 film converge toward run6/run7 on modulus (~365-377 bar)
  and toward run5/run7 on pore fraction (~0.326-0.377), or does it disagree
  with all three? This determines whether the V2 reference is stable enough
  for a controlled bath-temperature comparison at fixed nitrogen exposure 120 s.
- What bath-temperature contrast (holding exposure 120 s and all other V2
  settings fixed) would change the next recommendation?

## Operational state

OpenRouter prescribed a fourth V2 repeat (run9) at 20:26:54 EST under
identical recorded settings: mixing_temp=25, bath_temp=16, pullcast_speed=15,
nitrogen=True, coupon_to_bath_wait_time=120, nips_bath_wait_time=1800,
polymer_wt=17, additive_wt=0. The LLM result was saved to
data/llm_results/llm_result_17-0add-16deg-cosolv-none-bathSolv-none-0wt-120s-N2-1800s_run8.json.
The Mini PC exhausted its health checks at 20:53:40 EST after five connection
timeouts (WinError 10060). The run8 checkpoint ends at `recommendation_saved`,
and the log confirms the Mini PC sent no experiment command for run9. Resume
from that checkpoint with the saved V2 repeat. Run8 remains the latest measured
film at 20:19:09 EST.

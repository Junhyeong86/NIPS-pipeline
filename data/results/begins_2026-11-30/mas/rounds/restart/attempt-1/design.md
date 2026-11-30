# Provisional restart reference experiment

Prepared 2026-11-30 for Polysulfone in PolarClean. Main selected the question
of current-batch transfer and synthesis reproducibility at the water-bath V2
reference before a bath-temperature comparison at fixed prebath exposure.
This design is a provisional recommendation for OpenRouter and independent
design review. The campaign operator controls physical execution.

## Why begin with this reference

The [inquiry](inquiry.md) and [recast table](artifacts/recast_films.csv) show five
independently fabricated V2 films, each with two archived `Good Fit=True`
punches and finite paired objectives. Their mean modulus is 246.70 bar with
between-film sample SD 73.09 bar. Mean compression-estimated pore fraction is
0.4583 with sample SD 0.0817. Individual modulus values span 158.44 to
354.94 bar and pore fractions span 0.3228 to 0.5257. These are historical
dispersion observations and provide neither a target interval nor a prediction
for the next film.

The November sensitivity has less review than the discovery cohort's signed
position screening. V2 rep1 has curve CV 0.1734, above the historical
warm-start cutoff 0.15. Thus five films meeting the two-passing-punch sensitivity
are not five films accepted under the full canonical warm-start selection.
Retain the CV, original fit evidence and measurement-method qualifications.

The exact historical comparator names are
`psf-reproducibility-2026-11-16_psf-water_V2_rep1` through `V2_rep5` in
`data/results/begins_psf-reproducibility-2026-11-16/psf-water/reproduce.csv`.
Their punch originals are in the same directory's `reps.csv`; recorded job
conditions are in `validation_state.json`. The selected historical source film
for V2 in the canonical warm-start had 273.47 bar and fitted pore fraction
0.5186. It contributes one historical film, rather than an additional recast.

V2 is a feasible, documented recipe to establish a current reference. V1 changes
both bath temperature and nitrogen exposure relative to V2. V4 and V5 change
several process settings and formulation. Their comparison would leave the
temperature question confounded. V5 also has broad modulus dispersion and fewer
films meeting the archived passing-punch sensitivity. This first choice is a
reference-transfer question with both performance objectives retained.

## Exact provisional next condition

| Request field | Value | Unit |
|---|---:|---|
| `mixing_temp` | 25 | degrees C |
| `bath_temp` | 16 | degrees C |
| `pullcast_speed` | 15 | mm/s |
| `nitrogen` | true | Boolean |
| `coupon_to_bath_wait_time` | 120 | s of nitrogen exposure |
| `nips_bath_wait_time` | 1800 | s in the first bath |
| `polymer_wt` | 17 | wt% of final casting solution |
| `additive_wt` | 0 | wt% of final casting solution |

The operator binding is `polymer_type=Polysulfone`, `solvent_type=PolarClean`,
`cosolvent_type=none`, `nips_bath_solvent=none` and
`nips_bath_solvent_wt_percent=0.0`. The confirmed polymer stock is 17 wt% and
additive is locked at zero. The point is the pure polymer-stock vertex of the
current two-bottle composition polygon. Its mixing temperature is 25 C under
the undiluted-stock rule. Bath 16 C lies in 5–25 C, speed 15 mm/s in 1–20 mm/s,
prebath wait 120 s in 0–600 s and first-bath residence 1800 s in 1200–1800 s.
All eight values satisfy the current source bounds and lock together.

This condition preserves the eight V2 recipe setpoints. Stock batch, stock age,
apparatus state and ambient/coupon conditions can differ from November and
must accompany its interpretation. Preserve the configured second-bath protocol
and sample handling, and record their actual settings with the run. The
1800 s request is the first-bath residence. A recorded temperature setpoint is
distinct from an actual measured bath or coupon temperature.

## What the next result changes

Obtain one newly fabricated film as an initial current reference, using the
existing compression and quality pipeline. Evaluate its accepted punch curves,
fit/discard reasons, CV, thickness and paired objectives. Preserve a failed or
missing measurement as unavailable evidence and inspect its actual failure.
Several punches from this film remain one synthesis observation.

A usable result within the broad historical range is compatible with recipe
transfer. It supplies a current reference observation while leaving independent
current-batch variability open. A substantial discrepancy motivates checking
batch age, recorded controls, fit/conditioning and apparatus context and then
repeating the reference before assigning a process effect. An apparent gain
in both objectives motivates independent recast confirmation. A gain in one
and loss in the other is a candidate tradeoff. One film cannot establish an
improvement, reject a physical mechanism, or determine a stable process mean.
The historical SDs are context for scale, not fixed pass/fail thresholds.

After a usable current reference exists, main can select a lower bath-temperature
condition while retaining polymer 17 wt%, additive zero, mixing 25 C, speed
15 mm/s, nitrogen exposure 120 s and first-bath residence 1800 s. The exact
temperature and allocation of independent reference/comparison recasts remain a
subsequent reviewed design. Balance or interleave reference and comparison
films when feasible to reduce confusion with run order and stock aging.
Evaluate both endpoints, usable-film yield and film-to-film variability under
the same processing/quality definition. No joint improvement direction is
established by the present inquiry. A controlled temperature difference can
address a process response; microscopic skin and pore pathways remain open.

## Review and evidence state

This design uses the recast evidence verified by the independent inquiry
reviewer and the current operator binding. Inquiry QA was still resolving a
separate concentration-history paragraph at drafting time; that paragraph is
outside this design's evidence chain. Main must link the completed inquiry and
independent design review before adopting the proposal into its final decision.
No provider or physical invocation was performed while preparing this document.

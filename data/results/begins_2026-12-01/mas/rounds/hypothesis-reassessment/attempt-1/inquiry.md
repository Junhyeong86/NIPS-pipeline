# Integrated inquiry: 17-film hypothesis reassessment

## Operator constraint: nitrogen=False until supply restored

Retrospective update dated 2026-12-03. Candidate prepared for independent scientific
review; the actual review is recorded in [inquiry-review.md](inquiry-review.md).
All new hypotheses were developed after outcome exposure. Preserve their
retrospective origin; later measurements may test newly recorded predictions.

The operator found the nitrogen cylinder empty on 2026-12-03. Until the operator
confirms supply restored, **all future experiment recommendations must require
nitrogen=False**. This is an active operator constraint, not a recommendation to
rewrite historical measurements. Previously commanded nitrogen=True flags are
preserved unchanged; they denote the requested protocol branch, not verified dry
nitrogen delivery.

### Effective-nitrogen treatment classification (18 films)

| Ordinal | Condition | N2 commanded | Coupon RH % | Effective treatment | Basis |
| ---: | --- | --- | --- | --- | --- |
| 1 | V2 run5 | True | 3.83 | True (inferred) | low coupon RH, effective dry exposure |
| 2 | V2 run6 | True | 3.81 | True (inferred) | low coupon RH, effective dry exposure |
| 3 | V2 run7 | True | 3.78 | True (inferred) | low coupon RH, effective dry exposure |
| 4 | V2 run8 | True | missing | unknown | missing RH; not imputed |
| 5 | V2 run9 | True | missing | unknown | missing RH; not imputed |
| 6 | V2 run10 | True | missing | unknown | missing RH; not imputed |
| 7 | bath10 run2 | True | missing | unknown | missing RH; not imputed |
| 8 | bath10 run3 | True | missing | unknown | missing RH; not imputed |
| 9 | speed20 run11 | True | missing | unknown | missing RH; not imputed |
| 10 | exposure300 | True | 30.39 | False (inferred) | high coupon RH near/above ambient + empty cylinder |
| 11 | N2 off | False | 29.80 | False (protocol) | commanded no-nitrogen branch |
| 12 | first bath1200 | True | 31.81 | False (inferred) | high coupon RH near/above ambient + empty cylinder |
| 13 | exposure60 | True | 31.80 | False (inferred) | high coupon RH near/above ambient + empty cylinder |
| 14 | V2 run12 | True | 33.71 | False (inferred) | high coupon RH near/above ambient + empty cylinder |
| 15 | bath5 | True | 33.74 | False (inferred) | high coupon RH near/above ambient + empty cylinder |
| 16 | V2 run13 | True | 35.70 | False (inferred) | high coupon RH near/above ambient + empty cylinder |
| 17 | V2 run14 | True | 37.41 | False (inferred) | high coupon RH near/above ambient + empty cylinder |
| 18 | bath20 run2 | True | missing | unknown | missing RH; not imputed |

Missing RH values are not zero and do not establish nitrogen failure. Film 11's
explicitly commanded nitrogen=False follows a different cap-handling branch than
the cap-on/empty-supply nitrogen=True films; they are not mechanically identical.
Film 18 (bath20) effective nitrogen state remains unknown unless operator
confirms supply state; do not pool it silently with either low-RH or high-RH
films.

### Evidence boundary and reproducibility

The Mini-PC snapshot was captured at 2026-12-03 16:34 EST, HEAD
`4b59bfb013f8a5400d833aaa0488b60825166091`: 17 completed films, 17 raw
condition directories, 136 original Newton CSVs, 34 photos, and their original
params/checkpoints. All 280 captured files were SHA-256 verified on the Mac.
[Manifest](artifacts/snapshot_manifest.json) identifies exact source bytes.
Original data, saved provider responses and runtime checkpoints are not repaired
to match this narrative. The original active Jinja and topic documents are
preserved under `artifacts/previous_dynamic_prompt.jinja` and `previous_knowledge/`.

The exact calculation inputs are frozen under [source_evidence](artifacts/source_evidence/).
Reproduce on the Mac from repository root without hardware or provider access:

```bash
uv run --no-sync python data/results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/artifacts/analyze.py --source data/results/begins_2026-12-01/mas/rounds/hypothesis-reassessment/attempt-1/artifacts/source_evidence
```

One film is one completed synthesis record. Punches and pre/post-discard rows are
not new syntheses. All 17 saved E/F means reproduce from the corresponding
passing positions; no measurements were replaced. Passing fits do not establish
physical homogeneity or sensor accuracy. Film 18 (bath20 run2) is complete:
E=163.29 bar, F=0.5130, coupon RH missing, ambient RH missing. It is tested,
not untested; do not treat it as untested or automatically recommend repeating
it. The late CVs are 0.1205/0.2034/0.1526; the CV<=0.15 sensitivity retains only one
late film. This is a sensitivity, not a command to discard the other films or
manufacture a fixed clean-film quota.

E is in bar. F is a fitted strain-coordinate plateau/densification descriptor,
not independent volumetric porosity, surface porosity, SEM or filtration data.
Thickness and other curve slopes are also derived from the compression workflow.
Coverage photos do not measure cross-sectional pores.

## Complete current-campaign inventory

V2 fixes polymer17/additive0/mixing25/bath16/speed15/N2true/exposure120/
first-bath1800, with Polysulfone/PolarClean, no cosolvent, water0wt% casting
solvent. Folder names omit speed; classify using params.json and CSV fields.

**Effective-nitrogen confounder.** Of the early six V2 films, only run5-7 had
low coupon RH (3.78-3.83%, inferred effective dry exposure). Run8-10 had missing
RH (unknown effective treatment). Late V2 run12-14 had high coupon RH
(33.71-37.41%) and are inferred to have ineffective dry-N2 treatment. The early
six V2 films are therefore NOT six certified gas-supplied controls: three are
low-RH-observed and three are unknown.

| Film ordinal | Recorded condition/change from V2 | E, bar | Compression F | CV | Passing positions |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | V2 run5 | 430.19 | 0.32615 | 0.0563 | 4/4 |
| 2 | V2 run6 | 377.36 | 0.53703 | 0.0871 | 4/4 |
| 3 | V2 run7 | 365.08 | 0.37730 | 0.0954 | 3/4 |
| 4 | V2 run8 | 448.18 | 0.31655 | 0.3320 | 3/4 |
| 5 | V2 run9 | 399.50 | 0.35783 | 0.0970 | 4/4 |
| 6 | V2 run10 | 360.83 | 0.33225 | 0.0558 | 4/4 |
| 7 | bath10 run2 | 251.69 | 0.41846 | 0.1412 | 4/4 |
| 8 | bath10 run3 | 348.25 | 0.41600 | 0.0852 | 4/4 |
| 9 | speed20 run11 (NOT V2) | 250.46 | 0.56896 | 0.0382 | 4/4 |
| 18 | bath20 run2 | 163.29 | 0.5130 | unknown | 4/4 |
| 10 | exposure300 | 196.56 | 0.46614 | 0.0352 | 4/4 |
| 11 | N2 off | 217.42 | 0.44872 | 0.0723 | 4/4 |
| 12 | first bath1200 | 262.88 | 0.46537 | 0.1178 | 4/4 |
| 13 | exposure60 | 219.91 | 0.44542 | 0.2182 | 4/4 |
| 14 | V2 run12 | 220.75 | 0.51922 | 0.1205 | 4/4 |
| 15 | bath5 | 313.56 | 0.46383 | 0.1306 | 4/4 |
| 16 | V2 run13 | 284.20 | 0.50979 | 0.2034 | 4/4 |
| 17 | V2 run14 | 199.87 | 0.52524 | 0.1526 | 4/4 |

## What the evidence actually changed

The first six recorded films are exact V2 controls (17 wt%, additive 0,
mixing 25 C, bath 16 C, speed 15 mm/s, nitrogen true, prebath 120 s, first
bath 1800 s). Their equal-film E mean is 396.86 bar with sample SD 35.89;
compression-F mean is 0.3745. Late exact V2 controls are run12, run13 and
run14, with E 220.75, 284.20 and 199.87 bar, and F 0.5192, 0.5098 and
0.5252. These repeated lower-E/higher-F observations justify a dated reference
comparison, not a declaration that a unique causal drift mechanism is proved.
Because effective nitrogen delivery differs between periods, this shift cannot
be interpreted purely as ordinary same-effective-condition reproducibility.

**run11 is not V2:** its recorded speed is 20 mm/s. Its E 250.46 and F
0.5690 remain valid speed-contrast observations; neither value is discarded.
The earlier Jinja's seventh-V2 classification and derived drift count are
withdrawn as factual errors while the original provider text is preserved.

Main's reproducible [analysis](artifacts/analysis.json) and
[script](artifacts/analyze.py) reproduce position means without mismatches
for all 17 films. Late V2 equal-film mean is E 234.94 +/-43.92 bar and F
0.51808 +/-0.00779 (sample SDs, n=3). A CV<=0.15 sensitivity retains only
run12 from the late group, so no tight late-condition precision claim follows.
The no-toe subset still shows the early/late contrast: E386.59/F0.38611
(early n5) versus E252.48/F0.51451 (late n2). The shift is not solely the
single run14 toe correction; effective nitrogen delivery is a visible confounder
and no unique drift cause is declared.

The early/late E shift (396.86 versus 234.94 bar) cannot be interpreted purely
as ordinary same-effective-condition reproducibility. Early V2 run5-7 had low
coupon RH (inferred effective dry exposure); run8-10 had missing RH (unknown).
Late V2 run12-14 had high coupon RH (inferred ineffective dry N2). Temperature,
speed, exposure-time and bath-residence comparisons across periods are confounded
by uncertain nitrogen delivery.

### Effects reassessed under effective-nitrogen uncertainty

**Temperature:** Bath5 E313.56/F0.46383 is below-E/above-F versus early V2
E396.86/F0.37452, but above-E/below-F versus late V2 run12 (220.75/0.51922) and
run13 (284.20/0.50979). Bath10 produced E251.69 and 348.25/F0.41846 and 0.41600;
no monotonic cooling response follows. Bath20 run2 E163.29/F0.5130 has unknown
effective nitrogen. These are context-sensitive associations with effective
treatment as a visible confounder.

**Casting speed:** run11 speed20 E250.46/F0.56896 remains a speed contrast.
Final thickness137.95um is close to early V2 mean136.02um, so faster->thinner->
lowerE is not established. Under fixed load/displacement response, scaling
thickness by `a` scales E by `a` and strain-coordinate F by `1/a`. Current
differences exceed what the small thickness change alone predicts; no universal
speed sign is deduced.

**Exposure time:** Exposure300 E196.56/F0.46614 and exposure60 E219.91/F0.44542
are single films in different contexts; they do not establish an optimum at 120s.

**Bath residence:** First-bath1200 E262.88/F0.46537 is lower than early 1800s
cohort but higher than late 1800s mean234.94; the apparent time effect depends
on reference context. Effective nitrogen treatment differs between periods.

**Nitrogen:** N2 off (film11) E217.42/F0.44872 is lower-E/lower-F than late V2
mean but lower-E/higher-F than early V2 mean. It is one commanded no-nitrogen
film, not a validation that cap-on/empty-supply films had identical handling.

## What cannot be completed from the available data

SEM identity, water uptake and residual-solvent contents were not supplied.
Pressure-curve slopes, images of coverage and RH logger values cannot substitute
for them. The targeted available-data checks can still reject simplistic scaling,
demonstrate comparator sensitivity and improve a next process question. They
cannot choose uniquely among combined moisture/geometry/extraction causes.
These causal questions remain unresolved with explicit predictions, rather than
being declared complete merely because a feasible next experiment exists.

## Whole-history check and proposed prospective interpretation

Main's analysis covers the selected 119-film/459-position warm-start: 103
water-bath rows and 16 solvent-bath rows. The water-only concentration
associations are E r=+0.4825 and F r=-0.5533; the October water-only stratum
(38 rows) gives +0.4554 and -0.2943. The old October E sign-reversal statement
used a different mixed-bath stratum and must not be repeated as a water-only
counterexample. Water-only bath-temperature E associations differ by campaign
(August +0.2466, September21 -0.4420, September25 +0.1298, October +0.2657);
these co-varied histories do not identify a universal temperature effect.
Historical coupon-RH/E r is -0.0187 across water rows, so the new temporal RH
signal is a context-specific clue, not a general response law. November's five
independent V2 recasts have E246.70+/-73.09/F0.4583+/-0.0817; the late current
E range is not automatically evidence of a broken apparatus or failed material.

Concentration remains a scientifically grounded later alternative: raising
solids can increase polymer-rich-phase viscosity, suppress large voids and
improve solid-path continuity, predicting E up/F down in the branch observed
in the platform study. Decreasing solids could explore the opposite tradeoff.
This prediction is conditional on the morphology branch and is not established
by adding polymer mass alone. The present campaign held 17 wt%, so its 17 films
cannot independently validate a concentration direction. Existing warm-start
support makes this an alternative question; changing concentration simultaneously
with bath, speed and exposure would not identify which factor produced a gain.

Under the nitrogen=False operator constraint, the provisional next question is
reframed: **at nitrogen=False, does changing bath temperature from current16
toward bath20 (with mixing25/speed15/exposure120/first-bath1800/polymer17/
additive0 fixed) favor solvent-extraction-associated stiffness recovery (E up)
or the lower-E response expected under the conditional morphology/kinetic
branch? What happens to F?** This is a bounded process response screen under
the active constraint; no nitrogen-on proposal is made.

- E down/F up would be compatible with C's increased-collapse-space branch.
- E down/F down would agree with the selected historical pair and challenge
  that branch's F prediction; do not rescue it by silently changing the sign.
- E up with F unchanged/down would favor a strengthening/extraction response
  over C's simple E-down extension, without proving residual solvent.
- E up/F up would motivate targeted confirmation of a potentially useful
  two-objective gain and another explanation check.
- Changes small relative to reference/context/fit uncertainty remain inconclusive;
  no fixed SD or old V2 band is an automatic acceptance rule.

The operational guidance should predict E conditionally downward for the kinetic
branch and upward for the extraction branch, while keeping the selected test's
actual F direction **unidentified**. The historical pair is an explicit reason
for this limit. One observation screens the extension; no automatic second20,
V2-repeat quota or SEM/residual-solvent acquisition is prescribed. Repeat only
if its plausible outcomes can alter the next selection, for example to confirm a
promising gain or consequential contrary response.

All settings remain operator supplied. Stock17 is not automatically a lower-bound
polymer lock; changing polymer concentration through permitted dilution would be
a distinct scientifically justified question. At undiluted17/additive0, mixing25
is a bypass setting, not a measured mixing duration or an independent thermal
history. First-bath time and fixed second-bath protocol remain separate.

Under nitrogen=False, distinguish future experiments from historical nitrogen=True
films performed with an apparently depleted supply: their cap handling differs.
Preserve original historical settings and measurements.
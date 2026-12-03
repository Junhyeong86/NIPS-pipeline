# Integrated inquiry: 17-film hypothesis reassessment

Retrospective update dated 2026-12-03. Candidate prepared for independent scientific
review; the actual review is recorded in [inquiry-review.md](inquiry-review.md).
All new hypotheses were developed after outcome exposure. Preserve their
retrospective origin; later measurements may test newly recorded predictions.

## Evidence boundary and reproducibility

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
physical homogeneity or sensor accuracy. The late CVs are 0.1205/0.2034/0.1526;
the CV<=0.15 sensitivity retains only one late film. This is a sensitivity,
not a command to discard the other films or manufacture a fixed clean-film quota.

E is in bar. F is a fitted strain-coordinate plateau/densification descriptor,
not independent volumetric porosity, surface porosity, SEM or filtration data.
Thickness and other curve slopes are also derived from the compression workflow.
Coverage photos do not measure cross-sectional pores.

## Complete current-campaign inventory

V2 fixes polymer17/additive0/mixing25/bath16/speed15/N2true/exposure120/
first-bath1800, with Polysulfone/PolarClean, no cosolvent, water0wt% casting
solvent. Folder names omit speed; classify using params.json and CSV fields.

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
single run14 toe correction.

Contemporaneous reference choice changes several signs. Bath 5 C yielded
E 313.56/F 0.4638: below-E/above-F relative to the early V2 mean, but above-E/
below-F relative to the late V2 observations. The early baseline is not an
invariant counterfactual for every later treatment. Bath 10 C returned E
251.69 and 348.25 with F 0.4185 and 0.4160; this is not a demonstrated
monotonic cooling curve. The exposure-60 and exposure-300 single films do
not establish an optimum at 120 s. The no-N2 film has E 217.42/F 0.4487;
the F contrast reverses when compared with late instead of early V2. The
1200-s first-bath film has E 262.88/F 0.4654; it does not establish that
longer residence universally raises stiffness.

Useful context: early V2 run5–7 recorded coupon RH about 3.8%, whereas late
V2 run12–14 recorded 33.71/35.70/37.41% despite nominal nitrogen=true.
These are logger values, not certified film water content or proof of failed
N2 delivery. Measurement timing/location and operator/batch history require
their actual provenance. Missing intermediate RH values cannot be imputed.

## Sources actually read and their transfer limits

- [Wang et al., automated PSf/PolarClean platform, arXiv:2508.10973v1](https://arxiv.org/html/2508.10973v1),
  sections 3.2–3.6: compression-F is a fitted plateau/densification
  intersection. Humidity/N2 changed membrane morphology; the broader data
  did not establish a clear humidity–F relation. Its ten-minute exposure
  comparisons do not supply the present 120-s effect size or a universal
  dry-N2 direction.
- [Dong et al., Membranes 2018, 8, 23](https://pmc.ncbi.nlm.nih.gov/articles/PMC6026890/),
  Table 1 and PSf membrane results: PolarClean is water-miscible and has
  boiling point 278–282 C. The paper reports preparation-dependent structures
  and mechanical collapse during filtration, not the present compression-E
  forecast. Short room-temperature exposure cannot simply be assumed to
  remove much PolarClean.
- [Impact of Additives on ABS membrane formation, Membranes 2025, 15, 181](https://www.mdpi.com/2077-0375/15/6/181),
  sections 3.5–3.6: residual PolarClean was quantified, and humidity-induced
  demixing and residual-solvent plasticization were proposed. This is ABS
  and tensile testing; it motivates rivals, not a PSf compression prediction.

## Directional hypotheses with distinct commitments

### A. A changed prebath water/solidification state redistributes collapse resistance

**Question:** Can the late E/F shift reflect a redistribution between initial
load-bearing structure and later pore-collapse/densification resistance, rather
than one scalar material softening?

**Physical chain and assumptions:** water is a nonsolvent for the PSf solution.
Different prebath uptake can move the ternary composition toward precipitation
before immersion, changing how an initial surface region and internal porous
support form. If the later regime reduces the continuous structure resisting
initial compression while increasing deformable void space, **E decreases and
F increases**. Because compacted polymer/substrate engagement can remain stiff,
**densification slope/E increases**, rather than every stress slope decreasing
by the same factor. F's direction requires the stated increased-collapse-space
branch; humidity alone does not supply it.

**Supporting observations:** late same-recipe E is lower and F higher; logged
RH is higher. Large changes in densification/elastic slope ratio are a useful
existing-data discriminator from uniform stress scaling. Main's reproducible
equal-film diagnostics give mean D/E 1.3085 early versus 3.0802 late; the
no-toe subsets remain 1.3548 versus 2.9278. Plateau/E changes much less
(0.4447 to 0.4164). Thus a single multiplicative stress scale does not
describe all curve regions. These are dependent fitted curve descriptors,
not independent morphological measurements.

**Contrary/limiting evidence:** humidity, calendar time and several possible
operator changes co-vary; there is no target SEM, film-water-content measurement
or certified under-cap RH series. Prior platform work also shows that wet and
dry exposures can generate different structures without a universal E/F sign.
The causal water-to-geometry link remains proposed, not supported merely because
the measured direction matches it.

**Rival and distinguishing prediction:** if only the polymer's intrinsic modulus
is uniformly reduced by plasticization, elastic, plateau and densification
stress slopes should approximately scale together, their ratios should stay
similar, and a strain-coordinate intersection F should stay similar. A large
F increase plus changed slope ratios challenges that *uniform-only* account;
it does not exclude plasticization combined with changed geometry or fitting.

**A later process test:** an N2 boolean or exposure contrast can test a bounded
prebath process effect under matched present context. Predict an E/F sign only
for an explicitly selected branch. These API settings do not certify humidity,
flow or a moisture mechanism. Wet/dry gas mixing or added humidity sensors are
separate operator proposals, not newly authorized requirements.

### B. Finite solvent extraction lowers E; uniform softening alone does not predict F up

**Physical chain:** PolarClean must exchange into water. At fixed structure,
diffusion length and partitioning, lower temperature or shorter extraction time
can leave more solvent in the polymer-rich phase. If this residual solvent
plasticizes the load-bearing polymer, **E decreases**. Increasing extraction
time/temperature or a separately authorized washing treatment should then
**increase E**, with the largest recovery in originally extraction-limited films.

**Endpoint discipline:** uniform softening by itself predicts approximately
unchanged strain-coordinate F, not automatically a higher true porosity or F.
An F increase needs an added geometry, relaxation, thickness or fit mechanism.
The former assistant's automatic chain “residual solvent -> E down and F up”
was overcommitted and is not adopted as a supported two-objective forecast.

**Evidence against dominance:** the 5-C film is stiffer than late 16-C V2,
and the 1200-s film is not softer than the late 1800-s group. Both oppose the
simplest extraction-dominant sign if those late references are applicable.
Every film then experiences a separate second bath, so a first-bath extraction
difference must persist through that step to explain final testing. No residual
solvent assay establishes that persistence.

**Disposition:** retain as a physically grounded rival, weak as the sole account
of current temporal and temperature responses. A future extra-wash comparison
would be informative only if authorized and handling/morphology changes are
also considered; it is not an available eight-tunable action now. A temperature
or residence screen can test its process prediction but cannot alone identify
residual-solvent content.

### C. Temperature controls demixing morphology and reverses the extraction prediction

**Conditional branch:** assume cooling in this particular composition/conditioning
regime slows mass exchange enough to suppress large, easily collapsing voids and
produce a more connected sponge-like load-bearing structure. At otherwise
matched present conditions, **cooling predicts E up and F down**; warming
predicts **E down and F up**. This is the opposite E prediction to B.

**Why the directions follow:** a better-connected solid path resists initial
compression; reduced collapsible void capacity reaches densification at smaller
strain. Both links require the stated morphology branch. Cooling also changes
thermodynamic affinity and interfacial solidification, so transport arguments
alone do not establish the branch or its temperature range. This is a testable
conditional hypothesis, not the generic rule “cold makes stronger membranes.”

**Current assessment:** the 5-C result compared with late 16-C V2 is compatible;
the original early-reference comparison points oppositely, and 10-C duplicates
show substantial E separation. The branch is motivated but not identified.
Do not declare it supported by changing reference after observing the outcome;
retain both comparisons and their dates prospectively for later use.

The actual warm-start contains a controls-matched September 25 pair:
bath16 E273.47075/F0.518576 and bath20 E251.39864/F0.419556. Both E and
F decrease on warming in this historical pair. That is direct contrary
evidence to C's simple warming F-up prediction, and contrary to B's simple
warming E-up prediction. The older protocol/context differs and one pair is
not a law, but it cannot be omitted to make a signed forecast look stronger.
Therefore C's F-up branch stays a conditional rival only; the next temperature
screen must leave the actual F direction open and evaluate F-down as a serious
prospective outcome, not a failed fit or an excuse to redefine the claim.

**Discrimination and limit:** another single-factor temperature contrast under
the present context could distinguish the opposing E signs of B and C. For
example, a warmer bath within existing limits is an untested process extension;
   under C expect E down/F up versus current 16 C, whereas extraction-dominant B
expects E up and leaves F's sign unidentified. Property agreement favors a
bounded response branch; it does not prove sponge/macrovoid geometry. No
mandatory SEM acquisition or arbitrary percentage gain follows.

### D. Casting acts through geometry or measurement, not speed as a material property

**Geometry hypothesis:** increasing speed changes deposited thickness, shear and
surface renewal; only if these change the solvent-exchange path or solid-network
geometry should normalized E or F change. “Faster -> thinner -> lower E” is not
a complete mechanism because E is normalized by thickness.

**Specific falsifiable measurement rival:** with unchanged load-displacement
response, underestimating thickness by factor a gives **estimated E multiplied
by a** and strain-coordinate **F divided by a**. It can mimic E-down/F-up.
If thickness alone explains the observations, E/F transformations and the full
curve coordinates should follow that reciprocal relation.

**Existing check:** run11's reported final thickness 137.95 um is close to the
early V2 mean (~136 um); no measured thinning establishes its E loss. Late V2
thicknesses 128.60/137.21/133.15 um are not a factor-of-two decrease. Reported
thickness change alone cannot explain E falling roughly from 397 to 235 bar.
This does not independently validate the thickness measurement or rule out
speed-dependent wet thickness, contact/blank matching, or true architecture.

**Disposition:** run11 remains a valuable speed20 candidate with a real
modulus/pore tradeoff against early V2, not an automatic “worse on both” exclusion.
A speed contrast may be revisited for a current-context Pareto question, but
its sign is not presently deduced from thinning, and one speed20 film is not a
confirmed speed law.

## Priority for Main's decision

1. Correct the factual run11 identity and all dependent counts/comparisons.
   Preserve exact archived statements as evidence, with explicit supersession.
2. Use all nine exact V2 films in dated groups (early six, late three); do not
   pool them as one invariant baseline or require further V2 convergence before
   exploration. Keep high-CV late films visible with position-level sensitivity.
3. Adopt A/B/D as genuinely competing explanations and C as a conditional process
   extension. Existing slope/thickness/processing diagnostics can reject simple
   accounts now. Record what remains unresolved instead of attaching a universal
   sign to N2, cooling, residence or exposure.
4. My recommended *question* is a controlled temperature response under the
   present state, comparing morphology-dominant cooling/warming predictions with
   extraction-dominant E predictions. A warmer single-factor extension offers
   new information without another unspecified V2 repeat. Main should weigh it
   against targeted confirmation of the single 5-C result and a current-context
   speed20 Pareto comparison using its numeric diagnostics and actual constraints.
5. Do not adopt the last cached multivariable bath8/speed6/wait200 suggestion as
   a mechanism test. Its explanation mentioned polymer15 but its JSON used17;
   its logged robot acceptance survives Mini-PC checkpoint reset. Cancellation
   is unverified. No document or hypothesis publication resolves physical state.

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

I support a **bounded bath20-versus-current16 process screen** as Main's
provisional next question, conditional on operator release, not a claim that
either detailed mechanism has been identified. It offers an untested current
warm direction with opposite conditional E predictions, while bath5 already
has one observation bracketed by late controls and speed20 lacks a simple
thickness-derived sign. This priority is learning-oriented; no source justifies
promising a joint gain or a specific effect size.

- E down/F up would be compatible with C's increased-collapse-space branch.
- E down/F down would agree with the selected historical pair and challenge
  that branch's F prediction; do not rescue it by silently changing the sign.
- E up with F unchanged/down would favor an extraction or strengthening
  response over C's simple E-down extension, without proving residual solvent.
- E up/F up would motivate targeted confirmation of a potentially useful
  two-objective gain and another explanation check.
- Changes small relative to reference/context/fit uncertainty remain inconclusive;
  no fixed SD or old V2 band is an automatic acceptance rule.

The operational guidance should predict E conditionally downward for the
kinetic branch and upward for the extraction branch, while keeping the selected
test's actual F direction **unidentified**. The historical pair is an explicit
reason for this limit. One observation screens the extension; no automatic
second20, V2-repeat quota or SEM/residual-solvent acquisition is prescribed.
Repeat only if its plausible outcomes can alter the next selection, for example
to confirm a promising gain or consequential contrary response.

All settings remain operator supplied. Stock17 is not automatically a lower-bound
polymer lock; changing polymer concentration through permitted dilution would be
a distinct scientifically justified question. At undiluted17/additive0, mixing25
is a bypass setting, not a measured mixing duration or an independent thermal
history. First-bath time and fixed second-bath protocol remain separate.

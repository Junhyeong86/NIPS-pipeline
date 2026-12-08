# Provisional decision after 17-film reassessment

Date: 2026-12-03. Scientific recommendation for a future operator-authorized
restart only. This work does not run the loop, call OpenRouter, contact OT-2,
change stocks, perform washing, or submit an experiment.

## Active operator constraint: nitrogen=False until supply restored

The operator found the nitrogen cylinder empty on 2026-12-03. Until the operator
confirms supply restored, **all future experiment recommendations must require
nitrogen=False**. Previously commanded nitrogen=True flags are preserved unchanged;
they denote the requested protocol branch, not verified dry nitrogen delivery.

## Adopted understanding and corrected history

Use the [integrated inquiry](inquiry.md), [numerical artifacts](artifacts/analysis.json),
and actual [scientific review](inquiry-review.md). The independent exact-test
review is [design-review.md](design-review.md). Reviews accept only their stated
reasoning/use, not mechanism truth or physical release.

There are 17 completed films and nine true V2 films: early run5-run10 (six) and
late run12-run14 (three). run11 used speed20 and is a separate speed contrast.
Early E396.86+/-35.89/F0.37452+/-0.08268 and late E234.94+/-43.92/
F0.51808+/-0.00779 are dated equal-film mean/sample-SD summaries, not one pooled
error model. Numeric-quality late n=1 and unknown actual context prevent precision
or unique-cause claims. Do not repeat V2 until a numeric bin is reached.

Measured curve shape and logged humidity changed with time. Uniform stress
scaling or reported thickness change alone cannot explain all E/F/slope changes.
This prioritizes conditional process comparisons while prebath-state, morphology,
solvent extraction and measurement alternatives remain unresolved. RH logs are
not verification of water content or N2 delivery. Historical and current results
do not establish an optimum at120s, a universal cooling benefit, N2 direction,
or a monotonic first-bath effect. Lower E/higher F is a tradeoff, not 'worse on both'.

## Selected next question and why

**Question:** At nitrogen=False (per the active operator constraint), does
changing bath temperature from current16 toward bath20 favor solvent-extraction-
associated stiffness recovery (E up) or the lower-E response expected under the
conditional morphology/kinetic branch? What happens to F?

This question must be answered under nitrogen=False. The former bath20-vs-16
preference that assumed nitrogen=True is weakened by effective-nitrogen
confounding: historical nitrogen=True films with high coupon RH may not have
received effective dry-N2 delivery. Do not treat bath20 as already performed
under effective dry nitrogen.

Choose a bounded bath20-versus-recent16 process screen. Change bath temperature
alone; all seven other V2 controls remain fixed. The kinetic branch predicts
warming E down and, only under its increased-collapse-space assumption, F up.
The extraction-dominant branch predicts warming E up, with F direction not
identified. A controls-matched historical September16->20 pair gave E273.47->251.40
and F0.51858->0.41956; this contradicts a confident F-up forecast. Therefore the
selected test has competing conditional E predictions and an **unsigned F forecast**.
No trustworthy numerical effect size or guaranteed joint gain is available.

This is a current-condition process response test; property signs alone cannot
identify sponge morphology, residual solvent or humidity as the cause.

Alternatives considered:
- Another unspecified V2 repeat adds little before explicit context review and
  can restart the old convergence trap. Nine dated V2 records already locate the
  reference problem; more repeats do not reduce intrinsic variation.
- A targeted5C confirmation is reasonable later if its modulus/pore tradeoff or
  surprising near-period result changes the next selection. One5C film exists;
  it is not a confirmed optimum or a mandatory prerequisite to another contrast.
- A speed20 confirmation may assess its high-F tradeoff; it cannot be justified
  as a thinner-film test because measured final thickness was near the reference.
- Permitted dilution could test a concentration tradeoff, but also changes the
  preparation/mixing branch. Defer it here to isolate temperature; stock17 is not
  an invented lower bound or a general polymer17 lock.
- Additional washing, SEM, gas humidification or new sensors are separate
  operator proposals if later decision-critical; none is required or authorized now.

## Exact provisional conditions (not a submission file)

| Tunable | Proposed value |
| --- | ---: |
| mixing_temp | 25 C |
| bath_temp | 20 C |
| pullcast_speed | 15 mm/s |
| nitrogen | false |
| coupon_to_bath_wait_time | 120 s |
| nips_bath_wait_time | 1800 s (first bath) |
| polymer_wt | 17 wt% |
| additive_wt | 0 wt% |

Unchanged operator context: Polysulfone/PolarClean; no cosolvent; water bath
with0wt% casting solvent; current stock17wt%. Undiluted stock requires mixing25
and bypasses separate mixing/heating.

**Constraint carried forward:** nitrogen=False in all future recommendations
until the operator confirms supply restored. Do not propose nitrogen-on
experiments. Distinguish future nitrogen=False experiments from historical
nitrogen=True films performed with an apparently depleted supply, whose cap
handling differs.

Preserve the fixed second-bath protocol; it is not nips_bath_wait_time. Do not
silently change stock, bath composition, blade gap, gas supply, washing or
calibration. Actual physical context is not certified by a software bounds check.

## Prospective reading of outcomes and repeat allocation

Use recent V2 run12/13/14 individually and their dated summary, with early and
historical references retained as sensitivities. A different-period comparator
does not become a matched causal control. Inspect original positions, shape,
thickness, toe handling and recorded environment before interpreting differences.

- E down/F up is compatible with the selected kinetic/greater-collapse branch;
  it is not proof of its structure.
- E down/F down is a serious contrary outcome for that branch's F sign and agrees
  with the selected historical pair. Revise or park the branch visibly.
- E up/F unchanged or down favors a strengthening/extraction-compatible response
  over the E-down extension; it does not measure residual solvent.
- E up/F up is a candidate joint gain worth targeted independent confirmation,
  not an established improvement from one film.
- Small, conflicting, high-uncertainty or context-mismatched changes remain
  inconclusive. SDs provide scale, not fixed acceptance bins. An invalid fit or
  unavailable F is missing endpoint evidence, not a zero or physical refutation.

One film initially screens the new region under nitrogen=False. No automatic second20 or V2 repeat is
prescribed. Repeat only when stated plausible outcomes alter the next decision,
particularly a promising gain or consequential surprise; otherwise retain the
uncertainty and select a more informative contrast. Do not force every recipe
through a clean-film quota or a narrow mean/SD before exploration.

## Execution state is separate from scientific choice

At the16:30 Mini-PC check the run_loop/listener were stopped (log stop16:26:20).
run14 input/analysis/results stages remain, but recommendation_saved,
submission_started, next_run_submitted and submission_request_id were removed;
the cached next recommendation JSON is absent. Old provider prose remains evidence.

The original log nevertheless records request
`0d366471-7218-44cb-b0be-1ea8a949bfb6` acknowledged16:25:13 for
bath8/speed6/exposure200/polymer17. Checkpoint reset does not cancel that request.
Its robot-side cancellation/physical state was not verified in this work.
Its prose proposed polymer15 but its JSON used17 and changed multiple controls;
it is not adopted as the current hypothesis test. Preserve the history.

Before any future operator restart, reconcile that accepted request and actual
physical state. The scientific documents cannot enforce a hardware hold or
authorize execution. The updated Jinja affects only a later recommendation call;
it does not alter an already accepted experiment or cached historical response.

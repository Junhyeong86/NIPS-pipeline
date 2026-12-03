# Adopted reference-spread policy, 2026-12-02

The operator agreed to treat the clustering of current V2 films as an empirical
baseline for judging future hypotheses and requested a knowledge update.
This supersedes the earlier open-ended reference-only repetition rationale;
the previous judgment is retained in `v2-reference/attempt-1` and the new
[inquiry](inquiry.md) explains the revision. This is a policy adoption, not an
independent scientific review, a causal finding or approval of an exact recipe.

Use both the all-six current summary (E 396.86 +/- 35.89 bar; pore estimate
0.3745 +/- 0.0827) and the five-film numeric-quality sensitivity (E 386.59
+/- 28.63 bar; pore 0.3861 +/- 0.0868, run8 omitted by the existing CV gate).
These are between-film sample SDs, not instrument tolerances or pass/fail bands.
Keep run6's high-pore result and run8's failed/variable positions visible.

The provisional next experimental direction is the previously motivated
controlled bath-temperature question, with exposure120 s and other V2 settings
fixed under the current operator binding: stock17 wt%, additive0, bath0 wt%
casting solvent, Polysulfone/PolarClean. At undiluted17/0, mixing_temp=25.
Select a feasible temperature using Python's current bounds. No exact changed
temperature or repeat allocation is approved in this record. A proposal must
state its expected effect or unresolved competing directions, scale versus
current scatter, independent-film assessment plan and what each outcome changes.

The operator further clarified that repeat allocation must follow decision
value for every condition, not only V2. Assess reproducibility during exploration
and targeted confirmation instead of requiring each recipe to pass a fixed-repeat
readiness gate. The six V2 films are a descriptive baseline, not a necessary
startup count or a default number of repeats for new conditions.

Before a repeat, state its question, plausible outcomes, how each could change
the next condition or conclusion, and its stopping rule. Compare that value with
testing another condition under the available budget. Target confirmation to
promising gains, consequential surprises or justified drift/stock/protocol checks;
deprioritize repeats whose outcomes would not change the next choice. Exploratory
findings can stay provisional while informative contrasts proceed. Independent
repeats improve estimation, not intrinsic manufacturing variability. Do not
require every small difference to be confirmed or keep moving a clean-film
count. Compare group shifts with uncertainty when making consequential claims;
variance reduction and two-objective tradeoffs remain explicit. Update the dated
baseline as results accumulate or context changes.

The [repeatability topic](../../../../../../knowledge/polysulfone_polarclean/repeatability.md)
and campaign Jinja must carry this reasoning into the next recommendation.
Jinja changes affect future recommendation calls only; saved suggestions,
checkpoints and robot request identities retain their existing semantics.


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

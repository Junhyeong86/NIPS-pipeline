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

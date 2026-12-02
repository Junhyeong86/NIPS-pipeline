# Polysulfone / PolarClean campaign restart

## Current scientific judgment, 2026-12-02

The active campaign is `data/results/begins_2026-12-01/`. Its six saved V2 films
(run5-run10 in the dated evidence snapshot) supply a provisional current-setup
reference. Use [repeatability and prospective effect assessment](../../data/knowledge/polysulfone_polarclean/repeatability.md),
the current [inquiry](../../data/results/begins_2026-12-01/mas/rounds/v2-repeatability/attempt-1/inquiry.md)
and [decision](../../data/results/begins_2026-12-01/mas/rounds/v2-repeatability/attempt-1/decision.md).
The [active campaign Jinja](../../data/results/begins_2026-12-01/dynamic_prompt.jinja)
carries the same reference-spread policy directly into future recommendations.
Read any subsequently completed films before adopting a later recommendation.

The between-film spread combines fabrication and measurement variability; it
is not pure instrument error or a fixed +/-SD acceptance band. State expected
effect size/direction, independent-repeat allocation and support/contradiction/
inconclusive criteria for new hypotheses. Retain the all-film and numeric-quality
summaries, run6's high-pore observation and run8's quality caveat. For every
condition, allocate repeats by their decision value relative to testing another
condition. State the question, plausible outcomes, resulting next choices and
stopping rule. Reproducibility is assessed during exploration and targeted
confirmation, not a fixed-repeat readiness gate. Provisional findings may remain
uncertain while informative contrasts are run; six V2 films are not a default
repeat allocation. This update supersedes
the reference-only scientific judgment in the November30 preparation below,
which remains historical. It does not change saved suggestions, checkpoints,
physical journals, stock settings or operator control of server startup.

Prepared on 2026-11-30 for `data/results/begins_2026-11-30/`. The campaign
supervisor maintains the scientific records and the Jinja guidance while Python
assembles observations, requests conditions from OpenRouter and manages the
physical submission journal. The existing NVIDIA/Nemotron CLI setup is the
intended supervisor. Python retains its configured OpenRouter recommendation
model.

## Operator-confirmed settings

The operator confirmed Polysulfone in PolarClean, polymer stock 17 wt%,
additive concentration locked at 0 wt%, and a bath containing 0 wt% casting
solvent. The last bath correction supersedes the earlier 10 wt% reply.
`nips_bath_solvent` is `none` and `nips_bath_solvent_wt_percent` is `0.0`.
The existing two-bottle layout is retained. Its additive stock remains outside
the additive-free campaign choices. Record a physical stock/bath change before
adapting the campaign context. At undiluted 17 wt% polymer with zero additive,
the pipeline requires `mixing_temp=25` because the stock is used without mixing.

## Evidence to read at the start

- [Canonical warm-start CSV](../../data/warm_start/polysulfone_polarclean.csv)
  and [selection metadata](../../data/warm_start/polysulfone_polarclean.json)
  contain 119 selected films and 459 retained punch positions from August
  through October 15. Bath solvent is 0 wt% for 103 rows and 10 wt% for 16.
  Means and sample SDs are recalculated from reviewed passing positions.
- [November 16 water-bath recasts](../../data/results/begins_psf-reproducibility-2026-11-16/psf-water/)
  contain 22 aggregate processing rows for 18 independently recast films.
  [November 16 10 wt% bath recasts](../../data/results/begins_psf-reproducibility-2026-11-16/psf-bath-10wt/)
  contain 10 processing rows for five films. Each directory contains `agg.csv`, `reps.csv`, `reproduce.csv`
  and a completed `validation_state.json`. Completion records job execution.
  Fit and position quality must be evaluated for each scientific comparison.
- [The position review register](../../EVALUATE/campaign_position_review.csv)
  supplies the latest per-position decisions used in the analysis notebooks.
  The warm-start metadata describes its actual screening rule.

The canonical warm-start excludes the November recasts. Python reads its
configured CSV as historical observations. The supervisor must read the separate
recasts and put their applicable findings and limitations in the Jinja body.
Maintain both source sets and identify the measurement unit in comparisons.
The current tracked robot protocol uses 30 minutes in the second bath, while
earlier documentation recorded 45 minutes. Check the mini-PC protocol and
historical execution when judging transfer. `nips_bath_wait_time` controls the
first bath and is separate from this protocol constant.
Pore fraction is the compression-curve estimate. Modulus is in bar. Repeated
punch positions characterize a film; independent recasts characterize synthesis
repeatability. Historical inferred chemistry retains its recorded uncertainty.

## Records and recurring work

Read the four topics under `data/knowledge/polysulfone_polarclean/` and the
current [restart inquiry](../../data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/inquiry.md)
and [provisional decision](../../data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/decision.md).
This initialization uses observed historical outcomes and is retrospective.

For each newly saved experiment, read its recorded conditions, measurement
quality, values, units and original-source locations. Compare the result with
the question and expectations recorded before that experiment. Update the
current round inquiry and provisional decision with the observations, any
consequential revision, and the next comparison. Preserve the earlier judgment
and explain revisions. Use the specialist routing and independent scientific
review described in the scientific workflow when developing new explanations
or a consequential new experiment design.

Update applicable knowledge topics and copy the reasoning needed for the next
recommendation into
[dynamic_prompt.jinja](../../data/results/begins_2026-11-30/dynamic_prompt.jinja).
Include supporting and contrary evidence, rivals, applicability limits and the
provisional next question. A local file reference alone does not transmit its
contents to OpenRouter. Retain existing guidance when the result supplies no
reason to revise it. Revisit competing explanations when results disagree with
the expected response or when several variables changed together. Record that
unresolved comparison for a fresh scientific review.

Save the updated UTF-8 Jinja to a temporary file in the same campaign directory
and replace the target. When its content changes, stage and commit that template
with its literal path. Keep the inquiry and decision records consistent with
that revision. Python reads the saved file independently for each new request.
The template's commit, byte hash and actual rendered system message are recorded
with the recommendation. Git lookup failure or uncommitted content leaves the
commit value null while retaining the content hash.

## Starting and resuming

On the mini PC, inspect local changes before updating the checkout. Use the
merged main and prepare dependencies with `uv sync --locked --python 3.11`.
Check the mode, warm-start path, stock and material settings against the operator
confirmation above. Run the offline `test_dynamic_routing.py`,
`test_warm_start.py` and `test_network_recovery.py` tests through `uv run`.

The prepared source selects `dynamic`, the canonical polysulfone warm-start,
and `CONTINUE_CAMPAIGN=None`. A new launch on 2026-11-30 selects this campaign
folder. For a restart on a later date, set `CONTINUE_CAMPAIGN="2026-11-30"` to
keep the same campaign and its journal. Inspect the existing
`initial_suggestion.json`, condition checkpoints and request/journal identities
before resuming. A saved recommendation is reused even after the Jinja changes.

Launching `uv run --locked --no-sync python src/pipeline/run_loop.py` enters
the operational loop and can submit the first experiment. The operator controls
that launch. A scientific `decision.md` records reasoning; the current loop
uses Python checkpoints and its physical request journal for execution state.
Development preparation and offline tests provide software evidence. Record
actual mini-PC and physical execution outcomes in their own campaign records.

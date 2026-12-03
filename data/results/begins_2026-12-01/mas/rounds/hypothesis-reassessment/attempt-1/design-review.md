# Independent exact-design review — 17-film reassessment

Reviewer: explicitly dispatched `experiment-design-qa`, distinct from the
inquiry author, Main and unified scientific QA. Date: 2026-12-03.
MAS_SOURCE_ROOT: `/Users/junhyeong/research/nips-sdl/NIPS-pipeline`.

**Judgment: PASS for the stated report-only provisional process screen and
recommendation guidance.** This accepts neither microscopic mechanism
identification, a joint-improvement forecast, hardware readiness nor physical
execution. Broader causal explanation remains unresolved as recorded in the
inquiry. Main's adoption and the separate scientific review remain separate.

## Candidate and evidence independently inspected

- Current [decision](decision.md), [integrated inquiry](inquiry.md), and active
  campaign [Jinja](../../../../dynamic_prompt.jinja), including the corrected
  speed20 identity of run11, both endpoint objectives and the unsigned F forecast.
- Original latest-film parameters in
  `artifacts/source_evidence/data/raw/17-0add-16deg-cosolv-none-bathSolv-none-0wt-120s-N2-1800s_run14/params.json`;
  the original captured campaign `initial_suggestion.json` stock metadata;
  numerical [analysis](artifacts/analysis.json) and [film summary](artifacts/film_summary.csv).
- Repository `_BASE_RANGES` text, stock polygon/helper and undiluted-stock rule.
  `run_loop.py` and activeLearning modules were read as source, never imported
  or executed. The pure stock helper was used for a local geometry calculation.
- Independent calculations and literal stock metadata are retained in
  [design-review/feasibility.json](design-review/feasibility.json).

The reviewed tuple is exactly:

| Tunable | Value |
| --- | ---: |
| mixing_temp | 25 C |
| bath_temp | 20 C |
| pullcast_speed | 15 mm/s |
| nitrogen | true |
| coupon_to_bath_wait_time | 120 s |
| nips_bath_wait_time | 1800 s, first bath |
| polymer_wt | 17 wt% |
| additive_wt | 0 wt% |

Unchanged context is Polysulfone/PolarClean, cosolvent none, water bath with
0 wt% casting solvent. Captured stock metadata specifies two-bottle stocks
at (17,0), (17,4), plus the pure-solvent origin (0,0). The target (17,0) is
a polygon vertex and the helper returns it unchanged, with no projection.
It is undiluted polymer stock and therefore requires mixing25. All numerical
limits and the additive-zero lock pass. Comparing with the original run14
parameters confirms that bath16->20 is the only requested tunable change.
These checks establish software/captured-context feasibility, not actual
stock loading, bath temperature attainment or physical apparatus state.

## Scientific deduction and information value

The selected question is the current-state temperature response of E and
compression-derived F, with opposing conditional E predictions from a
kinetic/morphology branch and an extraction-dominant branch. The manuscript
does not claim that observing E alone identifies either internal pathway.

The physical premises and limitations are explicit: suppression of readily
collapsing void capacity supplies the kinetic branch's E-down/F-up warming
forecast; removal of plasticizing solvent supplies the extraction branch's
E-up forecast but does not independently identify F's sign. The September
controls-matched16->20 observation (both E and F down) is retained as contrary
evidence. Thus the chosen screen's overall F direction is correctly left
unsigned. A purely possible mechanism has not been promoted to a guaranteed
two-objective gain.

Recent V2 run12/13/14 are actual measured comparator records, not future
controls. The early-six and late-three grouping, quality sensitivity and
no-toe comparison make reference dependence visible. These records are not
perfectly contemporaneous matched controls: stock/environment/timing/processing
may still differ. A material change in actual context would limit attribution
to temperature. The design explicitly leaves context-mismatched or small
responses inconclusive rather than calling a numerical bin causal proof.

A 4-C warming step may produce a signal small relative to the observed late
between-film spread. No supplied evidence identifies its magnitude. This is
an honest limit of the bounded screen, not a reason to invent a percentage
gain, significance rule, exact mechanism or automatic repeat sequence.

The priority argument is adequate for this scope: bath20 is untested in this
current campaign; a5C observation already exists; a further generic V2 repeat
cannot by itself correct the contextual explanation; speed20 remains an
interesting tradeoff but has no established thinning-derived sign; concentration
would change the preparation/mixing branch as well. Targeted confirmation of
5C or speed20 remains available when its outcome would change the next choice.
The candidate does not claim these alternatives are scientifically exhausted.

## Prospective outcomes and stopping policy

The decision and Jinja preserve distinct interpretations:

- E down/F up is compatible with the conditional kinetic/collapse-space branch.
- E down/F down challenges that branch's F direction and resembles the actual
  historical pair; it is not automatically a fit failure.
- E up with F unchanged or down favors a strengthening response over the simple
  E-down extension, without measuring residual solvent.
- E up/F up is a candidate joint gain requiring targeted confirmation before
  a reproducible gain is claimed.
- Small, conflicting, missing-endpoint, high-uncertainty or context-mismatched
  evidence remains appropriately limited or inconclusive.

One initial film screens the extension; it is not independent confirmation of
a mechanism, an optimum or a universal variance estimate. There is no automatic
second20, V2 convergence requirement, clean-film quota or compulsory new assay.
Further repeats must state how possible outcomes change selection relative to
another test. Compression F, curve slopes and thickness are dependent acquisition
or processing descriptors; they are not independent porosity or SEM evidence.

## Execution boundary and remaining limits

The prior acknowledged request
`0d366471-7218-44cb-b0be-1ea8a949bfb6` (bath8/speed6/exposure200/polymer17)
is explicitly separate from this proposed tuple. Mini-PC checkpoint/cache reset
does not establish cancellation or a safe physical starting state. The review
does not resolve that request or authorize another submission. Its multivariable
recipe is not substituted for the reviewed single-factor comparison.

No device, robot, external service or SDK was contacted, no loop was started,
and no source, candidate, measurement, setting or Git state was changed by this
reviewer. Only this review and its assigned scratch artifact were written.
No material blocker remains for the report-only scope. Physical release and
the unresolved moisture/geometry/extraction causes are expressly outside PASS.

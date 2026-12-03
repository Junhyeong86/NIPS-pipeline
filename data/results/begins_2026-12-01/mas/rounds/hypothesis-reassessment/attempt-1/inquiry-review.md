# Independent scientific inquiry review — 17-film reassessment

**Judgment: PASS for retrospective scientific publication and bounded future
recommendation guidance.** This accepts the documented reasoning for that use;
it does not confirm any microscopic mechanism, establish an optimum, certify an
exact executable design or authorize physical release. Distinct design review
and the operator's actual request/device reconciliation remain separate.

Reviewer: `/root/psf17_science_qa`, 2026-12-03. The reviewer did not author the
candidate and has seen the current outcomes, author draft and earlier discussion.
This is an update review, not blind initialization or independent confirmation.
Only this review and `review/` scratch files were written by the reviewer. No
canonical repairs, Git publication, remote/device calls or experiments were made.

The final reviewed candidate bytes are identified in
[reviewed-candidate-hashes.json](review/reviewed-candidate-hashes.json).
The reviewed active Jinja SHA-256 is
`7120dd8a3fa7bb3b6c5a4f2d677406642d13d4376e5e027f989d75ecef0e185b`.
Main's nonsemantic typo repair and explicit historical-text notices were checked
before that capture.

## Candidate and evidence inspected

- The five amended topics in `data/knowledge/polysulfone_polarclean/`:
  concentration, prebath exposure, bath temperature, bath residence and repeatability.
- This attempt's actual [inquiry](inquiry.md) and [decision](decision.md), and
  campaign `dynamic_prompt.jinja`, not just the author's summary.
- The appended superseding correction in the prior v2-repeatability inquiry and
  decision, and the preserved prior Jinja/topic originals under `artifacts/`.
- Original frozen campaign `llm.csv`, `reps.csv`, `agg.csv`, all 17 original
  parameter files, the acquisition manifest, warm-start CSV/metadata and November
  reproduce CSVs. The main analysis script was read but not imported to produce
  the independent calculations.
- Actual numerical artifacts: `analysis.json`, `film_summary.csv` and
  `reference_sensitivity.csv`; the draft `drafts/author-assessment.md` was treated
  as an authored contribution, not independent corroboration.

## Independent checks and findings

1. **Source preservation and unit of analysis.** All 17 Mac raw directories
   contain eight Newton CSVs and two photos. The independently checked 207 core
   raw/result-file hashes match the acquisition manifest; details are in
   [import-verification.json](review/import-verification.json). Punches and
   processing variants are not counted as additional manufactured films.

2. **run11 correction is factual and consequential.** Original `params.json`
   and CSV controls agree: run11 used speed20, whereas exact V2 uses speed15.
   Exact V2 film ordinals are1–6,14,16,17 (nine total), split into six early
   and three late observations. Its E250.46/F0.56896 is preserved as a speed
   contrast rather than erased or counted as another same-condition drift check.

3. **Film and cohort arithmetic reproduces.** All 17 passing-position E/F means
   match the stored film means in a separately written calculation. Early V2
   E396.8577+/-35.8889/F0.3745169+/-0.0826836 and late V2
   E234.9442+/-43.9188/F0.5180841+/-0.0077872 reproduce with equal film weighting
   and sample SDs. These are not standard errors, instrument errors or acceptance
   bands. [Independent calculations](review/independent-checks.json) also reproduce
   the no-toe subsets and per-film mean D/E ratios1.3085 versus3.0802.

4. **Quality sensitivity is retained without hiding adverse films.** The late
   CVs0.1205,0.2034,0.1526 leave only run12 in the historical CV<=0.15 numerical
   sensitivity. The candidate keeps all three measured outcomes, labels the
   sensitivity and does not promote their small F SD to certified precision.
   No-toe subsets still differ, limiting a toe-only explanation without claiming
   a complete raw-curve or sensor validation.

5. **History was examined at the right strata.** Independently recomputed
  119 selected films/103 water-bath films/459 retained positions, October54
   mixed-bath versus38 water-only records, and the stated concentration
   correlations. The old October modulus-correlation reversal is correctly
   attributed to a different bath stratum. The controls-matched September
  16-to20C pair decreases both E and F and remains visible as adverse evidence.
   The November V2 context is not pooled into an invariant current error band.

6. **Reference sensitivity changes the scientific interpretation.** Bath5 is
   lower-E/higher-F versus the early reference but higher-E/lower-F versus
   adjacent late V2 observations. The candidate preserves both readings and
   does not present its retrospective reference reassessment as an originally
   predicted or causally matched result. It withdraws unsupported universal
   cooling, exposure-optimum, N2 and first-bath directions.

7. **The physical accounts contain commitments and meaningful limits.** The
   prebath-state account links water uptake to pre-immersion demixing and states
   the additional continuity/collapse-space assumptions needed for E-down/F-up.
   The extraction account predicts E recovery only in a finite-extraction,
   plasticization-dominant regime that persists through later processing. A
   changed D/E ratio challenges the *uniform-only stress-scaling* special case;
   it does not exclude combined solvent, geometry and fitting explanations.
   The thickness reciprocal-coordinate account is also conditional and does
   not claim an independently measured wet thickness. These distinctions are
   carried into the actual Jinja body, not merely linked by filename.

8. **Literature transfer is bounded.** Independently read the primary
   [platform paper](https://arxiv.org/html/2508.10973v1), especially sections3.3–3.6:
   it does not supply a universal humidity–F sign or a120-second effect size.
   Independently read [Dong et al., Table1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6026890/):
   PolarClean water miscibility and boiling point278–282C support questioning
   an evaporation-dominant story, without measuring present residual solvent.
   The cited [ABS study](https://www.mdpi.com/2077-0375/15/6/181) is correctly
   limited to external-polymer motivation rather than target-system confirmation.

9. **The selected question is useful at its stated scope.** A provisional
   bath20-versus-recent16 process screen offers opposing conditional E-response
   expectations under the kinetic and extraction branches; the actual F sign is
   explicitly unidentified because the historical paired F response opposes a
   confident warming-F-up prediction. Candidate outcomes include E-down/F-down
   as adverse to the selected collapse-space branch. A property sign can favor
   a bounded response account without uniquely identifying its intermediate.
   Priorities are compared with5C/speed20 confirmation, dilution and an unspecified
   reference repeat. No supported joint-gain magnitude is invented.

10. **Execution/history boundaries survive.** The old bath8/speed6/exposure200
    request acknowledgment is retained as history; checkpoint reset is not
    called cancellation. The candidate distinguishes stock17 from a final-polymer
    lock, keeps additive0 and bath composition fixed, separates first/second baths,
    and treats mixing25 at undiluted stock as a bypass setting. It neither
    launches a test nor treats a scientific document as an execution interlock.

## Remaining distinctions and prospective obligations

- The 17-film time sequence does not identify a unique moisture, stock, bath,
  residual-solvent, morphology or measurement cause. Logged RH is not verified
  film water content or N2-delivery failure. The causal explanations remain
  proposed; the microscopic portion of the broader inquiry remains unresolved.
- The available thickness, toe, shape and comparator checks materially improved
  understanding and rejected simple accounts. A flexible causal surface would
  not create missing crossed process-state controls; no such model is required
  for this bounded publication.
- Future comparison must retain actual late-reference identity, endpoint/position
  validity and context. If stock/protocol/environment or handling changes materially,
  do not assign the resulting difference to bath temperature. Weak, conflicting
  or context-mismatched evidence remains inconclusive; it must not become an
  automatic second20 or V2-convergence loop.
- Both objective directions remain preferences, distinct from uncertain forecasts.
  E-down/F-up is a tradeoff. A joint-gain candidate would motivate targeted
  independent confirmation, not immediate optimization success.
- This PASS is not an independent exact-design PASS, hardware safety assessment,
  authorization to contact OT-2, or permission to restart the stopped loop.

No scientific repair is required for the stated publication/guidance scope.
The final deployed-byte/source-drift check and template-only commit belong to
Main and do not change this scientific acceptance into a physical one.

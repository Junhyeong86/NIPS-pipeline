# Independent preliminary checks — final candidate pending

Reviewer: `/root/psf17_science_qa`, 2026-12-03. This is an observational update;
the reviewer has seen the current data and authored draft. No blind bootstrap
or independent confirmation is claimed.

- All 17 imported raw directories contain eight Newton CSVs and two photos.
  Independently recomputed SHA-256 hashes for 207 raw/result source files match
  the acquisition manifest; see `import-verification.json`.
- Independently joined recorded parameter rows to each original `params.json`.
  Exact V2 ordinals are 1–6, 14, 16 and 17 (nine films). Campaign ordinal 9,
  condition run11, uses speed20 and is not an exact V2 repeat.
- Independently recalculated passing-position E/F means for every film without
  importing the author's script; all match saved film means. Reviewed cohort
  statistics, no-toe sensitivity and mean per-film D/E ratios reproduce the
  author's numbers; see `independent-checks.json`.
- Recomputed warm-start counts:119 rows,103 water-bath rows,459 selected positions;
  October54 mixed-bath rows versus38 water-only rows. The apparent concentration
  modulus-correlation sign reversal is a stratum change, not a water-only reversal.
- The controls-matched September bath16/bath20 pair decreases both E and F
  on warming. It is consequential contrary evidence to either an unconditional
  warming-E-up or warming-F-up forecast and must remain visible.
- Read primary platform paper (arXiv:2508.10973v1, sections3.3–3.6): humidity
  and morphology effects do not establish a universal humidity-F sign. Read
  Dong et al. (Membranes2018,8,23), Table1: PolarClean water miscibility and
  bp278–282C support challenging a short-exposure evaporation-only story.
- Author draft distinguishes uniform-only stress scaling from combined
  plasticization/geometry/measurement accounts. Changed fitted-slope ratios
  challenge the uniform-only special case, not every residual-solvent cause.
- A conditional bath20-versus-current16 screen is potentially useful for
  opposite E-response predictions, with the actual F sign unresolved. It cannot
  identify a unique mechanism, promise an effect size/joint gain, or create
  physical readiness. A weak or context-confounded observation must remain
  inconclusive rather than lead to an automatic repeat quota.

No current numerical blocker identified. Formal acceptance awaits inspection
of the actual integrated canonical knowledge, inquiry, decision and Jinja.

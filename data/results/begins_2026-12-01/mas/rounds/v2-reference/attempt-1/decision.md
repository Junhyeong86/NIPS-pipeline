# Provisional restart decision, 2026-12-01

> Superseded current judgment, 2026-12-02: see the [V2 repeatability decision](../../v2-repeatability/attempt-1/decision.md). The earlier observations, repeat rationale and operational notes below are preserved as history; they do not describe current execution state or impose a new repeat requirement.

Prepared 2026-12-01 from the exposed V2 reference inquiry and operator confirmation.
The scientific priority is a current-batch V2 reference, followed by a controlled
bath-temperature question with nitrogen exposure fixed at 120 s. The objective
is reproducible modulus and compression-estimated pore fraction, considering
both endpoints and their tradeoff.

## Provisional choice

The provisional recipe for OpenRouter review is the historical water-bath V2
reference, repeated as a fourth independent film:

- mixing_temp=25 C (required at undiluted 17 wt% stock with additive_wt=0)
- bath_temp=16 C
- polymer_wt=17 wt%
- additive_wt=0 wt%
- pullcast_speed=15 mm/s
- nitrogen=True
- coupon_to_bath_wait_time=120 s
- nips_bath_wait_time=1800 s
- cosolvent=none, nips_bath_solvent=none at 0 wt%

This uses the operator-confirmed 17 wt% stock without dilution and the
operator-confirmed water bath containing 0 wt% casting solvent.

## Reasoning

Three usable current V2 films (run5, run6, run7) disagree substantially:

- run5: modulus 430.19 bar, pore fraction 0.32615
- run6: modulus 377.36 bar, pore fraction 0.53703
- run7: modulus 365.08 bar, pore fraction 0.37730

run8 completed but is unreliable as a reference: film CV 0.332 (>0.15 limit),
extreme between-punch modulus spread (238.5-597.6 bar), and rep3 failed fit
(missing evidence, not zero). run8 does not substitute for a clean fourth film.

Between-film spread across the three usable films remains large:

- Modulus range: 365-430 bar (65 bar, ~18% relative)
- Pore fraction range: 0.326-0.537 (0.211, ~65% relative)

This spread is still too large to interpret a bath-temperature contrast reliably,
particularly for pore fraction where two of three films cluster at low values
(0.326, 0.377) and one is high (0.537).

A fourth independent V2 repeat narrows the reference spread and establishes the
current baseline before any bath-temperature comparison. This is consistent with
the guidance that a single favorable film cannot establish independent synthesis
reproducibility, and with not automatically prescribing V2 forever: if the
fourth film converges with run6/run7 on modulus (~365-377 bar) and with
run5/run7 on pore fraction (~0.326-0.377), the reference is usable and the
bath-temperature comparison can follow; if it disagrees with all three, fit/
curve, placement, ambient context, stock batch and protocol parity must be
checked before proceeding.

## When the bath-temperature comparison follows

Once a current V2 reference is inspected with at least three to four independent
passing films, a controlled bath-temperature comparison may follow at fixed
nitrogen exposure 120 s and all other V2 settings. Historical evidence leaves
the joint direction uncertain (water-history bath-temperature correlation
+0.047 modulus / -0.159 pore fraction). The exact comparison temperature and
repeat allocation are stated prospectively in this decision record before
submission.

## Constraints

- Polymer stock 17 wt%, additive locked at 0 wt%, bath 0 wt% casting solvent
  remain operator-locked; do not change them.
- At polymer_wt=17 and additive_wt=0, mixing_temp=25 C because the stock is
  undiluted. This overrides historical temperatures.
- Cosolvent identity and NIPS bath solvent identity/concentration are manually
  controlled semi-batch context and are not part of this recommendation.

## Operational state

OpenRouter recommended the next V2 repeat (run9) at 20:26:54 EST under identical
recorded settings. The Mini PC saved the recipe and exhausted its health checks
at 20:53:40 EST after five connection timeouts (WinError 10060). The run8
checkpoint ends at `recommendation_saved`, and the log confirms the Mini PC
sent no experiment command for run9. Resume from that checkpoint using the saved
recipe. Run8 remains the latest measured film in the campaign.

## Records

This decision is recorded in
data/results/begins_2026-12-01/mas/rounds/v2-reference/attempt-1/decision.md.
The corresponding inquiry is inquiry.md. The campaign Jinja at
data/results/begins_2026-12-01/dynamic_prompt.jinja carries this provisional
choice, the supporting and adverse evidence, and the next question into
OpenRouter. Python checkpoints and the physical request journal track
operational execution.

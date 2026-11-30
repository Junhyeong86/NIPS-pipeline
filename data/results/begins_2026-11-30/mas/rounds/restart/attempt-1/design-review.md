# Independent restart design review

Reviewed 2026-11-30 by the separately invoked experiment-design-qa.

Verdict PASS for the provisional V2 current-reference experiment. The accepted
scope is an initial observation of recipe transfer to the current material batch
and apparatus context. Subsequent bath-temperature comparison design remains
open. Physical execution and future performance require their own evidence.

## Candidate and source binding

The source repository is `/Users/junhyeong/research/nips-sdl/NIPS-pipeline`.
The reviewed candidate is [design.md](design.md), SHA-256
`473d5a70b969fe69ffe59456f96e49d76df259a22883d5176cd9ddbec1092379`.
I read the corrected inquiry, the independent inquiry review, original November
V2 reproduce.csv rows, the scientific topic documents, provisional decision,
campaign Jinja and restart guide. I independently checked the current stock
helper, parameter-range source, operator settings and tracked robot protocol.

The operator's latest confirmation binds Polysulfone/PolarClean, 17 wt% polymer
stock, additive locked at zero and a bath containing 0 wt% casting solvent.
The exact reviewed eight conditions are mixing temperature 25 C, bath
temperature 16 C, casting speed 15 mm/s, nitrogen true, prebath nitrogen exposure
120 s, first-bath residence 1800 s, polymer 17 wt% and additive 0 wt%.

## Independent numerical and feasibility checks

All five original water-bath V2 reproduce.csv rows have those eight setpoints.
Independent arithmetic gives mean modulus 246.69548 bar with between-film
sample SD 73.09292 bar, and mean pore fraction 0.4583117 with sample SD
0.0817060. The reported extrema 158.44 to 354.94 bar and 0.3228 to 0.5257
agree. V2 rep1 CV is 0.1733833 and exceeds the canonical warm-start selection's
0.15 limit. The candidate preserves this distinction and the absence of signed
manual position review for the November recasts. The five-film summary remains
a diagnostic based on archived passing punches rather than a claim that the
full canonical selection accepted these films.

A read-only calculation through `uv run --locked --no-sync python` imported
the pure stock helper and verified the active stock concentration is 17 wt%,
the proposed `(17, 0)` composition is exactly feasible, and it is undiluted
polymer stock. Mixing 25 C satisfies that rule. Bath 16 C, speed 15 mm/s,
prebath 120 s and first-bath 1800 s satisfy the current numeric bounds. Nitrogen
has Boolean type and additive zero satisfies the lock. The request keeps
operator material and bath identities outside the eight tunables.

## Information and outcome interpretation

The reference-first choice is supported by a traceable recipe and repeated
independent historical fabrication, together with substantial observed
dispersion. It provides a useful current reference before attributing a later
temperature contrast to a process change. This choice retains both objective
directions without manufacturing an improvement forecast or utility weights.

The design keeps different observation units explicit. Multiple punches remain
one new synthesis observation. A usable current film can be compatible with
transfer of the historical recipe while current-batch mean and variability
remain uncertain. An apparent joint gain needs independent recasts. An opposing
endpoint response is a tradeoff. A discrepancy prompts checks of stock age,
apparatus, handling and fit evidence before a causal interpretation. Failed
fits supply missing property evidence and a quality question. The design
does not convert historical SD or range into fixed pass/fail limits.

The later temperature question keeps exposure at 120 s and the other reference
settings fixed. Its exact contrast and repeat allocation are explicitly deferred.
The candidate acknowledges the unidentified joint response direction and limits
mechanistic interpretation to what the available measurements support.

## Source discrepancy resolved during review

The initial supporting residence topic and data contract repeated a 45-minute
second-bath snapshot. Independent inspection found the current tracked
`OT2_Server_2026-06-11/protocol-multithreaded.py` line 363 sets
`second_bath_time = 60 * 30`. I routed the discrepancy through main. Main
corrected the residence topic and data contract to the current 30-minute source
snapshot and retained the need to establish mini-PC protocol parity. The exact
design already keeps first-bath 1800 s distinct from the separately configured
second bath and requires actual protocol/handling context to be recorded.
Its eight conditions did not change during this correction.

No blocking scientific design finding remains for this initial reference scope.
The independent inquiry review is responsible for its corrected evidence
assessment. No provider, SDK, camera, robot or physical experiment was invoked
during this review. Main owns adoption and the campaign operator controls
physical execution.

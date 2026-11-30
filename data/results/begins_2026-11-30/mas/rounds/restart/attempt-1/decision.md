# Provisional restart decision

Prepared 2026-11-30 from the exposed historical inquiry and operator confirmation.
The scientific priority is a current-batch reference, followed by a controlled
bath-temperature question with nitrogen exposure fixed at 120 s. The objective
is reproducible modulus and compression-estimated pore fraction, considering
both endpoints and their tradeoff.

The first provisional recipe for OpenRouter review is the historical water-bath
V2 reference. Its mixing temperature is 25 C, bath temperature 16 C, polymer
17 wt%, additive 0 wt%, casting speed 15 mm/s, nitrogen enabled, prebath wait
120 s and bath residence 1800 s. It uses the operator's 17 wt% stock without
dilution. The operator-confirmed bath contains 0 wt% casting solvent.

The existing five independent V2 recasts had 246.70 ± 73.09 bar modulus and
0.4583 ± 0.0817 fitted pore fraction, with sample SD across films. Each had
two archived passing punches. That diagnostic does not supply the discovery
cohort's signed manual position acceptance. The substantial variation is part
of the reference evidence. A new current film provides an initial check of
transfer to the current setup and stock batch. It cannot establish reproducible
gain or isolate the cause of a difference from the historical distribution.

V2 rep1 has curve CV 0.1734, above the canonical selection's 0.15 threshold.
Keep that sensitivity distinct from a newly screened cohort. The tracked robot
protocol currently uses a 30-minute second bath and earlier documentation
recorded 45 minutes. Verify the actual mini-PC and historical exposure when
interpreting reference transfer.

Use the [inquiry](inquiry.md) and [design](design.md) for the evidence and controls.
After inspecting a current reference's quality, compare a bath-temperature change
while holding the other recipe settings fixed if it remains an informative
question. Choose the exact contrast and repeat allocation prospectively under
the current feasible bounds. The direction of joint improvement remains
unestablished. A rise in modulus with a fall in pore fraction is a tradeoff.
Inspect failed fits and their original curves before interpreting a property
change. Record missing properties as unknown.

The [campaign Jinja](../../../../dynamic_prompt.jinja) carries this provisional
choice, the supporting and adverse evidence, and the next question into
OpenRouter. OpenRouter supplies the actual next condition when the operator
starts the loop. No recommendation or physical request was made during this
preparation. This document records the scientific judgment; Python checkpoints
and the physical request journal track operational execution.

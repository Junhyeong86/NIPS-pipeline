# Experiment note — nitrogen depletion and effective-treatment reassessment

Date: 2026-12-03, America/Toronto. Campaign: `begins_2026-12-01`.
This is an operator observation and retrospective annotation, not a new experiment,
mechanism confirmation or authorization to operate equipment.

## Operator observation and evidence boundary

The operator visited the laboratory and reported that the nitrogen cylinder was
empty, noting unexpectedly high coupon-humidity records. The exact depletion
time, pressure/flow history and any intervening refill history were not supplied.
Do not invent them. The empty-cylinder observation is direct operator evidence
of the state at discovery; attribution to a particular earlier film is an inference.

At the live Mini-PC read on **2026-12-03 21:18:08 EST**, the campaign contained
18 completed films. Recorded RH fields were cross-checked against original raw
`params.json` coupon_air_data/air_data. Missing middle readings are also absent
in those original fields and preserved protocol logs; they are not measured zero RH.
The first17 Mac raw/result source bytes were already verified during the earlier
hypothesis reassessment. No original measurements, parameter flags, reports,
checkpoints or cached recommendations are edited by this note.

Evidence captured for this note:
- [Live observation extract](2026-12-03-nitrogen-observations.json), retaining source
  condition names, dates, original nitrogen fields and raw sensor objects.
- [Separate retrospective classification](2026-12-03-nitrogen-assessment.csv).
- Original Mini-PC source: `C:/Users/opentrons/Documents/Auto-Membranes/data/results/begins_2026-12-01/llm.csv`
  and each named condition's original `data/raw/<source_name>/params.json`.
- Earlier [17-film inquiry](../mas/rounds/hypothesis-reassessment/attempt-1/inquiry.md)
  and its frozen source evidence remain historical, not silently rewritten.

## Definitions: requested action and effective treatment

`nitrogen_commanded` preserves the original recipe boolean. It represents the
requested protocol branch, not a measured cylinder pressure, gas flow or verified
dry exposure. `nitrogen_effective_inferred` below is a SEPARATE retrospective
assessment of whether the expected dry-N2 treatment appears effective: true,
false or unknown, with the assessment basis retained. False here does not claim
that a flow meter measured exactly zero gas or identify the depletion timestamp.

Current protocol source requests the coupon SHT31 reading near the end of cap
hover before turning gas off; its nitrogen=False branch waits without that cap
operation. Therefore a cap-on/empty-supply film is not identical to the original
no-N2/cap-off treatment. Execution revision/timing parity for every historical
film is not certified merely by reading current source.

## Complete classification of the 18 saved films

| Ordinal | Condition | Result saved (EST) | N2 commanded | Coupon RH % | Ambient RH % | Effective treatment assessment |
| ---: | --- | --- | --- | ---: | ---: | --- |
| 1 | V2 run5 | 2026-12-01 14:12:55 | True | 3.83 | missing | True (inferred) |
| 2 | V2 run6 | 2026-12-01 16:14:47 | True | 3.81 | 18.22 | True (inferred) |
| 3 | V2 run7 | 2026-12-01 18:22:37 | True | 3.78 | missing | True (inferred) |
| 4 | V2 run8 | 2026-12-01 20:19:09 | True | missing | missing | unknown |
| 5 | V2 run9 | 2026-12-02 00:42:20 | True | missing | missing | unknown |
| 6 | V2 run10 | 2026-12-02 03:13:59 | True | missing | missing | unknown |
| 7 | bath10 run2 | 2026-12-02 16:52:21 | True | missing | missing | unknown |
| 8 | bath10 run3 | 2026-12-02 18:47:32 | True | missing | missing | unknown |
| 9 | speed20 run11 | 2026-12-02 21:12:45 | True | missing | missing | unknown |
| 10 | exposure300 | 2026-12-02 23:36:11 | True | 30.39 | 26.61 | False (inferred) |
| 11 | N2 off | 2026-12-03 01:42:49 | False | 29.8 | 26.69 | False (protocol) |
| 12 | first bath1200 | 2026-12-03 03:28:40 | True | 31.81 | 27.19 | False (inferred) |
| 13 | exposure60 | 2026-12-03 05:26:01 | True | 31.8 | 28.07 | False (inferred) |
| 14 | V2 run12 | 2026-12-03 10:14:56 | True | 33.71 | 30.05 | False (inferred) |
| 15 | bath5 | 2026-12-03 12:21:15 | True | 33.74 | 31.24 | False (inferred) |
| 16 | V2 run13 | 2026-12-03 14:28:47 | True | 35.7 | 32.47 | False (inferred) |
| 17 | V2 run14 | 2026-12-03 16:24:38 | True | 37.41 | 34.56 | False (inferred) |
| 18 | bath20 run2 | 2026-12-03 21:01:46 | True | missing | missing | unknown |

### What can be concluded

- Films1-3 have couponRH3.78-3.83%, compatible with effective dry exposure.
  Only film2 has an ambient reading(18.22%); low RH does not directly measure flow.
- Films4-9 have no usable RH, including the bath10 films and speed20 run11.
  Their supply state remains unknown; do not turn the missing values into False.
- Film10 already has couponRH30.39% despite N2=True and300s exposure, with
  ambient26.61%. Films12-17 remain near/above ambient(coupon31.80-37.41%).
  Together with the empty cylinder found by the operator, this strongly supports
  **inferred ineffective dry-N2 treatment** for these seven high-RH N2=True films.
- Film11 is the original N2=False condition(coupon29.80%, ambient26.69%). It is
  not an independent validation that all cap-on high-RH films had identical handling.
- Film18(bath20) has no RH in the saved CSV or original params. Operator confirmation
  that supply was absent during this film, or an uninterrupted no-refill history
  covering it, could justify a separately sourced False inference. It is unknown
  under the sensor-based rule now. Preserve this limitation rather than silently
  carrying the high-RH classification across missing observations.

The last low-RH film is run7(result saved December1 at18:22:37); the first
high-RH film is exposure300(result saved December2 at23:36:11). Actual exposure
occurred before those result timestamps. The intervening six missing-RH films
prevent a precise depletion boundary. Do not claim a calendar-hour shutdown
from these completion times or fabricate readings inside the gap.

## Consequences for scientific interpretation

The new operator observation strengthens the earlier prebath-state hypothesis,
without proving a unique humidity-to-morphology mechanism. The original boolean
is insufficient to define a physically matched nitrogen treatment. Treat effective
supply/exposure as a potential confounder of temperature, speed, time and period.

Initial V2 six films contain only three low-RH-observed films and three unknown
films; they are not six certified gas-supplied controls. Late V2 run12-14 are
high-RH/inferred-ineffective films. Their E shift(early mean396.86 versus late234.94)
cannot be interpreted purely as ordinary same-effective-condition reproducibility.
The all-film summaries remain valid descriptions of nominal settings.

Do not relabel all high-RH films as mechanically identical to the cap-off no-N2
film; cap/timing/ambient and operator contexts remain relevant. Previous temperature,
exposure, nitrogen and residence conclusions must be reassessed with the effective
classification and its uncertainty visible. Comparing old late16 and bath20 does
not establish a temperature mechanism when actual exposure states are unverified.

After gas replenishment or a delivery change, record a NEW operator-confirmed
process-state boundary, actual gas context and subsequent RH. Do not pool those
films silently with high-RH or unknown old observations. Replenishment was not
confirmed in this note; no action is requested or performed automatically.

## Handoff and preservation

The supervisor should read this note, inspect newer evidence if present, preserve
original commanded flags, and use the separate effective-treatment annotation for
sensitivity analyses and hypothesis judgments. Apply consequential corrections to
knowledge/inquiry/decision and put the adopted reasoning directly in Jinja, with
actual review coverage and a template-only commit when changed. Do not assume the
older bath20 preference remains justified without the new context assessment.

This note itself does not change the active Jinja, choose or submit another
experiment, modify runtime state, or initiate hardware recovery. Operator controls
gas handling, equipment cleanup and service startup.

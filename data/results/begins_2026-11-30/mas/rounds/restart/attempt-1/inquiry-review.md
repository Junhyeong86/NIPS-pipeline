# Independent restart inquiry review

Reviewed on 2026-11-30 by the separately invoked hypothesis-qa.

Verdict PASS for the exposed retrospective inquiry, the four topic summaries,
their scientific projection into the campaign Jinja, and the reference-first
priority. Exact experiment design approval and operational execution are separate.

## Evidence and independent checks

The source binding was the current NIPS-pipeline repository. I read the author
inquiry, calculation script, artifacts, canonical topic drafts, provisional
decision, Jinja and restart guide. I independently read the canonical warm-start
CSV and metadata, the November water and 10 wt% bath agg/reps tables, and the
position-screening implementation. I recalculated the association table with
pandas and checked the declared input hashes against the files read.

The 119 selected warm-start films and 459 retained positions, with 103 water-bath
and 16 10 wt% bath rows, agree with the sources. November water has 22 aggregate
processing rows for 18 films and 36 punches. The 10 wt% bath has ten aggregate
rows for five films and ten punches. The inquiry preserves processing variants
and selects one reproduce.csv row per film for film-level statistics.

Independent passing-punch calculations agree with the recast summary. Requiring
two archived Good Fit punches gives V1 three films at 215.91 ± 61.66 bar and
0.5181 ± 0.0378; V2 five at 246.70 ± 73.09 bar and 0.4583 ± 0.0817; V4 four
at 174.84 ± 51.06 bar and 0.5949 ± 0.0378; V5 two at 196.21 ± 107.19 bar and
0.7778 ± 0.0179. The displayed SDs are between-film sample SD. The 10 wt% series
has one archived passing punch in total and zero films with two.

The two historical temperature pairs trace to the September 25 17 wt% pair at
16/20 C and October 15 14.5 wt% pair at 6/9 C with the other listed tunables
matched. The claimed absence of same-campaign water-history groups differing
only in mixing temperature, casting speed, nitrogen, exposure or residence was
independently reproduced. Recorded controls do not guarantee randomization or
equivalent acquisition/conditioning histories.

## Finding and repair history

The first inquiry draft incorrectly placed the 14 versus 14.5 wt% local
concentration comparison in September 21. That campaign has no selected films
at either concentration. I returned the finding through main and the author.
The repaired inquiry places it in October 15, gives exact row identities,
adds local_condition_rows.csv and preserves the revision reason. I checked
those rows and their 183.03 bar/0.6510 and 208.97–269.49 bar/0.5923–0.6719
values against the canonical file. This blocker is resolved.

The final Jinja explicitly identifies V2 rep1 CV 0.1734 and V5 rep3 CV 0.3498.
Both exceed the historical 0.15 CV limit, even though they pass the diagnostic
archived-punch test. V5 rep3 is one of the two retained diagnostic films;
V5 rep1 has one passing punch. Thus passing-punch recast summaries retain their
stated narrower acceptance meaning. The November films have no signed manual
position review in the discovery register and were kept outside the canonical
warm-start.

## Reasoning and remaining scope

The operator's final context is 17 wt% polymer stock, additive zero and
0 wt% casting solvent in the bath. At undiluted stock, mixing25 C is required.
The reference-first priority responds to large observed film-to-film dispersion
and transfer to the present setup and stock batch. The later temperature question
has traceable historical comparisons but an unidentified joint improvement
direction. The inquiry avoids promoting V1/V2's two-variable recipe contrast to
an isolated temperature result or treating V5's selected high pore estimates as
a reproducible joint improvement.

Concentration, exposure/casting, bath temperature/composition and first-bath
residence have evidence summaries and explicitly tentative process explanations.
Compression-derived pore fraction and fit failure do not establish morphology.
The residence topic now distinguishes the first bath from the tracked
second-bath45-minute protocol snapshot and calls for mini-PC protocol parity.
No public literature was retrieved or represented as read.

The inquiry PASS supports a bounded current-reference and controlled-comparison
rationale. It certifies neither microscopic mechanism truth, a global optimum,
reproducible gain, exact future test design, provider connectivity nor physical
operation. New measurements and any consequential change of judgment require
their own recorded inquiry and affected review.

## Reviewed candidate identities

The following SHA-256 values identify the candidate bytes actually reviewed.

| File | SHA-256 |
| --- | --- |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/inquiry.md` | `aeb5149319267eadaa9b357692adcadf475c8bb3c5d3828497846106d99fd992` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/decision.md` | `092eedccc065cf67fa7c94338f3151382abe3a4da1e0449a2db611bd359657c8` |
| `data/results/begins_2026-11-30/dynamic_prompt.jinja` | `bbe0a4cdfcdd2798be7a73f65253e93279535e389de5f31b00b53c8dc2059647` |
| `data/knowledge/polysulfone_polarclean/concentration.md` | `6cdec2ca5efe04590ec15202e52e86a49ac7855f414ba4917c7dd5915433262b` |
| `data/knowledge/polysulfone_polarclean/prebath_exposure.md` | `c86837f52cdf1769d45418fdf9a99d8a62ff3bd50a527d5706c5aaaf90946fbd` |
| `data/knowledge/polysulfone_polarclean/bath_temperature.md` | `4534ddab8c9ae2bfcb9f83ebaefc4e661e79bd7d0e4e77945b33637d69243e08` |
| `data/knowledge/polysulfone_polarclean/bath_residence.md` | `1aa5750f53f9dbd6fd94b5345eaa1f5e7ce84962646314a91a61923f333d7847` |
| `docs/mas/polysulfone-polarclean-resume.md` | `26c98b09c1490f960683564fa16f5c1bdf9b560b37de0330897f4bfcffb117c6` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/evidence_summary.json` | `6a8e17a64bc8bcd5af678603a5a66f634f777cdf5feba5bedf58095f257ccd68` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/local_condition_rows.csv` | `cdfd3cc677bcd1b0f6b18ca831eec9533e538dbc9e6904a88cce579fb78d38a1` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/recast_films.csv` | `58789e1e6a084c4fab772ae754a908255cb65f047229ca9fabed91d9d0b35f1a` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/summarize_evidence.py` | `33131709e11cde8a25272f7e1b9a1f7c922f3cd1e8a518ac9bfc05ad119058f2` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/warm_start_associations.csv` | `956ac74051a8a117e5dcbadff9b577c1a1d780226d6ba3febd3efb528521eda1` |


## Protocol-source correction and current re-review

Current verdict PASS for the updated bounded inquiry and restart scientific
guidance. This addendum supersedes the earlier protocol-duration statement and
the affected candidate identities above. The original report and its findings
remain preserved above as review history.

Distinct design QA read the actual tracked robot protocol and found
second_bath_time = 60 * 30 at
OT2_Server_2026-06-11/protocol-multithreaded.py line363.
The earlier 45-minute statement in this review and topic was inherited from
stale documentation. I independently checked the executable source after that
finding. The request's first-bath parameter is read separately on line362.
The reviewed source snapshot is therefore 30 minutes in the second bath.
The actual mini-PC protocol and duration used for historical films remain
unverified, and neither value can be assigned to their physical execution from
this source snapshot alone.

Main corrected bath_residence.md, the restart guide and data-contract.md, and
carried the 30-minute source versus earlier 45-minute documentation discrepancy
and the actual-parity limitation into decision.md and dynamic_prompt.jinja.
I re-read those exact texts against the protocol. The reference-transfer
question retains meaning and the uncertainty about handling/conditioning stays
explicit. The provisional V2 first-bath residence remains 1800 seconds.
The decision now also explicitly notes V2 rep1 curve CV0.1734, retaining the
previous passing-punch sensitivity boundary.

The underlying inquiry calculations and historical temperature/concentration
comparisons remain as independently checked above. This current PASS accepts
the revised source statement and its limited scientific use. Exact experiment
design judgment stays with distinct design QA, and physical operation retains
its operator-controlled execution boundary.

### Current reviewed identities

The table below identifies the final candidate bytes for this re-review.

| File | SHA-256 |
| --- | --- |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/inquiry.md` | `aeb5149319267eadaa9b357692adcadf475c8bb3c5d3828497846106d99fd992` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/decision.md` | `dad7a39b252da294a095981d5f37662e65e9858d78c40dd93ec1e3c056139a4b` |
| `data/results/begins_2026-11-30/dynamic_prompt.jinja` | `8e7d239286e0eda46b3beae1db3f7ca24e767535921dba9665a3f176a1a4b3a0` |
| `data/knowledge/polysulfone_polarclean/concentration.md` | `6cdec2ca5efe04590ec15202e52e86a49ac7855f414ba4917c7dd5915433262b` |
| `data/knowledge/polysulfone_polarclean/prebath_exposure.md` | `c86837f52cdf1769d45418fdf9a99d8a62ff3bd50a527d5706c5aaaf90946fbd` |
| `data/knowledge/polysulfone_polarclean/bath_temperature.md` | `4534ddab8c9ae2bfcb9f83ebaefc4e661e79bd7d0e4e77945b33637d69243e08` |
| `data/knowledge/polysulfone_polarclean/bath_residence.md` | `31e994ab58ff0e014f61321eba76f9f4cd41e0936a8a3c88f8006d8c4a4b18bd` |
| `docs/mas/polysulfone-polarclean-resume.md` | `a23efb5a499ce014792f8ce4e43fa6129f8751bf2df5a8b694ccaae8cd59385a` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/evidence_summary.json` | `6a8e17a64bc8bcd5af678603a5a66f634f777cdf5feba5bedf58095f257ccd68` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/local_condition_rows.csv` | `cdfd3cc677bcd1b0f6b18ca831eec9533e538dbc9e6904a88cce579fb78d38a1` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/recast_films.csv` | `58789e1e6a084c4fab772ae754a908255cb65f047229ca9fabed91d9d0b35f1a` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/summarize_evidence.py` | `33131709e11cde8a25272f7e1b9a1f7c922f3cd1e8a518ac9bfc05ad119058f2` |
| `data/results/begins_2026-11-30/mas/rounds/restart/attempt-1/artifacts/warm_start_associations.csv` | `956ac74051a8a117e5dcbadff9b577c1a1d780226d6ba3febd3efb528521eda1` |
| `docs/mas/data-contract.md` | `a125567857e0e9bfcc6e8475d191730e208c806a15bbd4c729cb352d94127ac2` |
| `OT2_Server_2026-06-11/protocol-multithreaded.py` | `2ee9cd1bc0c825e214d8e37d87127af89113c409c7ee65119821065c1ae73c42` |

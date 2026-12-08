# Current archive status

The complete archive, including recordings, is preserved outside the Git checkout at:

`C:\Users\opentrons\Documents\Auto-Membranes-recovery-backups\begins_2026-12-01\2026-12-04-no-membrane-run2-run4`

See [linked cleanup](linked_cleanup/README.md) and its manifest for all retired paths.
The original CSV-only archive files below remain historical copies.

---

# Archived records: no membrane in compression-test area

The operator authorized removal of exactly three reviewed records from the active
campaign llm.csv on December 4, 2026 (America/Toronto). The photographs show exposed
metal rather than a normally covering opaque membrane. Formation/coating failure
and loss during handling cannot be distinguished from these photographs alone.

Excluded conditions (all bath 16 C, speed 15 mm/s, nitrogen=False,
prebath wait 120 s, first-bath residence 1800 s, nominal polymer 17 wt%, additive 0):
- NoN2 run2: result saved 05:41:20; pretest photo 05:17:03.
- NoN2 run3: result saved 07:32:10; pretest photo 07:08:09.
- NoN2 run4: result saved 09:36:57; pretest photo 09:09:44.

These are failed/unusable membrane-test observations, not zero-valued material
properties or evidence that the recipe inherently prevents membrane formation.

Contents:
- llm.before.csv: exact complete CSV bytes before removal.
- llm.excluded.csv: original header and exact three removed record blocks.
- original_evidence/: copies of the three original raw directories, including
  measurements, photos, parameters and checkpoints, with hashes in manifest.json.
- manifest.json: stable record identities, source hashes and application receipt.

Retained llm.csv records keep their original bytes and order. All original raw
directories remain in place. Other CSVs, cached recommendations, checkpoints,
submission identifiers and hardware/service state are not edited by this task.
Historical snapshots continue to describe the evidence available at capture time.
Do not treat this archival operation as cancellation, completion, or authorization
to repeat an experiment. Do not automatically restore the excluded records.

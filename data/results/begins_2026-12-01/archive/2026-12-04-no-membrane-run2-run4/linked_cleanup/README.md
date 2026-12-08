# Complete linked-data archival

This phase supersedes the original copy-only preservation arrangement. Following
the operator's request, all identified active data for the three failed NoN2
run2/run3/run4 experiments were moved into this archive with SHA-256 verification.

The aggregate preDiscard/postDiscard rows and specimen-level display-name rows
are excluded from the active aggregate CSVs. See csv_before/ and csv_excluded/.
The earlier llm.csv removal remains unchanged at 21 retained records.

Archived sources include raw specimen CSVs, parameters, checkpoints, recommendation
JSONs, plot/segmentation outputs, both sets of photos, original Newton export CSVs,
and the three completed recordings. Their exact original-to-archive locations are
recorded in manifest.json. Bytes are preserved; this is not permanent deletion.

The three original raw directories contain only ARCHIVED.json markers to reserve
their identities and prevent accidental name reuse. They contain no active raw
measurements or resumable checkpoints. Original checkpoint request IDs remain in
the archive. Archival does not cancel an acknowledged physical request or authorize
a retry. No robot, service or instrument application was operated by this task.

Shared logs and knowledge/inquiry/decision history are preserved as historical
evidence. A failed attempt is not a zero-valued membrane property, and the physical
failure cause remains unconfirmed. Other experiments were outside this cleanup.

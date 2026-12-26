# Source and construction notes

This publication is a data-only edition of OOMP KiCad Design, format 1. It preserves the original Parquet shards, source manifests and KiPilot schema snapshot. The dataset card, selected example, preview, rights index and statistics describe this edition. Training launchers, machine settings, credentials, checkpoint weights and the local monitoring workspace are outside the package.

## Trace a record

1. Look up its `board_id` in [boards.jsonl](provenance/boards.jsonl). A line records the upstream repository, branch label, design name, selected normalized sources, board and schematic hashes, known warnings, scope and split family.
2. Follow the upstream repository link in [sources.csv](provenance/sources.csv). The labels `master` and `main` are moving branches. They cannot by themselves reconstruct a particular revision. The PCB digest identifies the selected normalized PCB bytes. The schematic fingerprint covers the selected source directory name, sheet hashes and available project file. Imported or converted CAD can differ from the original author's files.
3. Use [board_counts.csv](provenance/board_counts.csv) for per-board row counts and [task_counts.csv](provenance/task_counts.csv) for the individual split totals. [Excluded records](provenance/excluded.jsonl) are pairs of board ID and exclusion reason.
4. [build.json](provenance/build.json) preserves the original generator settings and source-code hashes. Its preview ID belongs to the original training package. The example chosen for the Hub card is recorded separately as `example_id` in [statistics.json](provenance/statistics.json).

The upstream organizations represented by the saved board records are Adafruit, SparkFun, SolderedElectronics, Hanqaqa, electrolama, sparkfunX, DangerousPrototypes and jedp. Project names identify sources. They do not imply endorsement.

## Method

- **Inputs.** The [OOMP collection](https://github.com/oomlout/oomp_electronic_project_version_5) supplies normalized CAD and cached Project MCP exports, including KiCad netlists, sheet PDFs, routing summaries and feature geometry. The generator checks file digests and board IDs before use.
- **Sampling.** Source hashes seed task ordering. A target cap of 18 applies to major task families per design. Smaller task-specific limits and eligibility rules also apply. Raw frequencies reflect design availability and generation rules. The seven subsets are not balanced.
- **Partitioning.** Connected groups link common repository URLs and identical PCB or schematic hashes. One copy of each distinct input pair remains. Whole groups are assigned toward an 80/10/10 target by number of design pairs. This produced 728/91/91 pairs. Board-level split isolation cannot eliminate common subcircuits or repeated language.
- **Views.** The schematic crops come from rendered KiCad PDFs. Local wire details and copper diagrams are purpose-built simplified drawings with the selected geometry withheld. Pad markers are schematic. Grey tracks show context. Layer colours distinguish front, back and internal traces. Some views omit obstacles, pours, curves, symbols, text or full footprint shapes. Pixel locations are not calibrated KiCad coordinates.
- **Tasks.** Program rules derive references from the original design. Some requests deliberately give endpoints, layer, width or a parts list. Other tasks require inferring a value from observations. Wire and track gaps alter the local evidence only. A missing assignment exercise blanks a pad net in the synthetic observation. Review tasks examine existing differences without assuming the source is wrong.
- **Tool protocol.** The generator selects 24 tool definitions from KiPilot MCP 0.4.0, converts them to function schemas and offers a smaller menu on each row. Observation contents are filtered projections rather than recorded editor responses. Complete schematic terminal lists in prompts are source evidence, not a claim about KiPilot netlist output. Actual tool availability depends on the editor, runtime and active document.
- **Evidence limits.** Exactly one isolated sheet lacks parent connectivity. The manifest retains source warnings, including project references that required local path resolution during export. Treat any roles or design intent inferred from those records with care.

## Reading the audit

The audit validates IDs, split membership, tool schemas, observation pairing, preview-only edits and reference geometry where applicable. It decodes every PNG. It counts byte-identical PNGs across splits and hashes canonicalized message lists followed by the ordered PNG digests to measure exact dialogue reuse. Tool menus and provenance are excluded from this comparison. The measurements do not detect paraphrases or similar circuit layouts.

[statistics.json](provenance/statistics.json) contains distributions for calls, turns, tasks and image use. A call count can exceed the number of records because one conversation can contain several calls. `source_manifest_sha256` identifies the training release's original checksum file. [SHA256SUMS](SHA256SUMS) identifies the files in this publication. The two manifests differ because this edition includes additional documentation.

The audit checks internal consistency. It does not certify electrical correctness, live execution, training quality, copyright status or permission to redistribute. See [rights and acknowledgments](LICENSE.md).

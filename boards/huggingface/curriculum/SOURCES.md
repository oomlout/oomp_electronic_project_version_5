# How the examples were made

This edition combines two sources without changing the training rows. Its 297 Parquet hashes match the frozen combined training input with SHA-256 manifest digest `fbc15af61e6356f04cb33c65d5f0093905bdebb7fa15e8deb284421017f27f87`. The separate [publication manifest](SHA256SUMS) covers this package, including its new documentation and examples.

## Practice collection

[Practice build record](provenance/practice_build.json) · [Group manifest](provenance/practice.jsonl) · [Filtered KiPilot recordings](provenance/recordings.json)

The recorder used KiPilot MCP 0.4.0 and KiCad 10.99 in isolated practice projects. It created matching schematic and PCB documents, placed symbols, assigned values using returned IDs, wired their pins, named nets and saved files. A separate KiCad CLI export checked component values and pin membership for a two-resistor divider, an RC low-pass filter and an RC high-pass filter. The checked sheet exports are included under `preview/`. The labels name local nets. A label called RETURN does not imply an electrical ground connection.

The headless session could create and save design documents. In this build, creating a project document directly failed. Creating a track also failed when the headless API could not supply visible layers. A separate graphical PCB Editor saved a netless 0.25 mm F.Cu segment from (20, 20) to (30, 20) mm on a disposable board. Its saved endpoints, width and layer were checked. These observations depend on the software versions and session type.

The recorder removed machine paths and reduced responses to relevant fields. `C:/KiCadLab/` in transcripts is an illustrative path. Five conversations use recorded excerpts. Three ask about recorded sheets and eight cover authored concepts. These sixteen examples are confined to training.

Python generation produced 3,750 scenarios with 20 tasks each. Geometry, local labels, values, references, project stems and IDs vary. Practice geometry follows the tested default symbols and vertical orientation. The PNGs for generated exercises are simplified drawings. The parameterized episodes use simulated observations. The generator reserves the last two projects of each consecutive group of ten for validation and test. Scenarios stay intact, while prompts and circuit topologies can be similar across partitions.

## Design collection

[Design build record](provenance/design_build.json) · [Board manifests](provenance/boards.jsonl) · [Counts per board](provenance/board_counts.csv) · [Excluded inputs](provenance/excluded.jsonl)

The [OOMP electronic project collection](https://github.com/oomlout/oomp_electronic_project_version_5) supplied normalized CAD and cached project evidence, including sheet PDFs, netlists, route summaries and feature geometry. The model-facing vocabulary comes from [KiPilot](kipilot/tools.json). OOMP access was used during data preparation only.

To trace a design, join `board_id` to the design manifest and follow its repository URL in the [source index](provenance/sources.csv). The PCB digest identifies the selected normalized PCB bytes. The schematic fingerprint covers the selected source directory name, sheet hashes and available project file. Revision labels such as `main` and `master` may move. Historical branches alone cannot guarantee reconstruction of those bytes.

The generator grouped matching repositories, PCB hashes and schematic fingerprints transitively before partitioning. It retained 910 unique pairs from 712 repositories in 709 families. Training contains 728 pairs, validation 91 and test 91. The exclusion list preserves skipped inputs and reasons. Sampling used source digests, eligibility checks and limits per design. Counts depend on what each saved project contains.

For repair tasks the generator hid a selected wire, track, via or field and derived the expected action from the saved design. Sheet crops come from exported schematic PDFs. Copper and wire drawings simplify local geometry. Observations are filtered reconstructions. A proposed repair can reproduce saved CAD even when another routing choice would be better.

## Reproducibility

[The release statistics](provenance/statistics.json) count each row once. Image inputs count every occurrence, including repeated PNGs. [Tool statistics](provenance/tools.csv) distinguish menu appearances from calls. The [evaluation guide](DATA_FORMAT.md#conservative-evaluation) explains exact overlap.

For an unpacked snapshot with ordinary files, run `python examples/verify_release.py` from the repository root. Keep the Hub commit alongside the manifest digest. The hash comparison verifies file integrity. Independent engineering checks are still needed before applying a proposed edit.

<!-- oomp:reference:start -->
# ledboard

[Definition](../../config/part_details/oomp_project_github_justbuchanan_oasis_ledboard_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_justbuchanan_oasis_ledboard_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `363af99c9c81fbaec5b0d1c5e018fe33240b8bf2c68d39391b7e7528130a94fe`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_lighting` · proposed · proposal · 17 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

No on-board current regulator is shown. Confirm the external driver and the connection of the separate LED pads.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_justbuchanan_oasis_ledboard_current/functional_blocks.html
<!-- catalogue-blocks:end -->

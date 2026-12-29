<!-- oomp:reference:start -->
# PiicoDev Raspberry Pi adapter

[Definition](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5d2fc9c58c270495ac4e81643454154b4feadc22e46b09654685747b2527937b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_adapter_i2c` · proposed · proposal · 85 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify pin 1 orientation and the total pull-up load across the connected boards. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current/functional_blocks.html
<!-- catalogue-blocks:end -->

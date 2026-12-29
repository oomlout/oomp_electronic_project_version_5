<!-- oomp:reference:start -->
# BreadboardPowerSupply_v2

[Definition](../../config/part_details/oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `95cf8b01b43e8123a25b5a672244e8edf78da63988fb2f688328889ec33a5046`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_linear` · proposed · proposal · 37 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

The other breadboard design in this collection has two regulators and individual rail selectors. Check unspecified passive and diode values. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current/functional_blocks.html
<!-- catalogue-blocks:end -->

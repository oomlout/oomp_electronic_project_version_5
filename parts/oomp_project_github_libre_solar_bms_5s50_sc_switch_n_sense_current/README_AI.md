<!-- oomp:reference:start -->
# Switch-N-Sense

[Definition](../../config/part_details/oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f3fe535af443bde4ce7cff013c2f63adb4bfbb1860cf0e23426ab75625b5c610`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_battery` · proposed · proposal · 95 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check switching sequence, external controls and ratings in the source design. This analysis does not establish safe operating limits. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current/functional_blocks.html
<!-- catalogue-blocks:end -->

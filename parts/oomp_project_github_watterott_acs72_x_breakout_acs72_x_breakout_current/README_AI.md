<!-- oomp:reference:start -->
# ACS72X-Breakout_v10

[Definition](../../config/part_details/oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `85ff53c54037fcafc999ce54d86b03c22a19b7f108963648944004406b46c198`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_current` · proposed · proposal · 19 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm the installed range and filter population. C2B is marked nb. The Eagle schematic omits the Nets layer declaration. A temporary import restores that declaration and checks all six exported net groups against the original PCB.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current/functional_blocks.html
<!-- catalogue-blocks:end -->

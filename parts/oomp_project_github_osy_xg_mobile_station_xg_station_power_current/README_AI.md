<!-- oomp:reference:start -->
# XG_Station_Power

[Definition](../../config/part_details/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_osy_xg_mobile_station_xg_station_power_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `17f3b25b421a50585cbf4f9ae2a4ef56095342d6784e2e3cb8a2dd81a6271af7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_distribution` · proposed · proposal · 39 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

The button operates the control line. It does not directly interrupt the 20 V rail.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/functional_blocks.html
<!-- catalogue-blocks:end -->

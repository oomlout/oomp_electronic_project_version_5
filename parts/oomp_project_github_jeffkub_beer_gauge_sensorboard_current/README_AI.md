<!-- oomp:reference:start -->
# sensorboard

[Definition](../../config/part_details/oomp_project_github_jeffkub_beer_gauge_sensorboard_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_jeffkub_beer_gauge_sensorboard_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b1dc1a91ecf91e4e44816ea7016f5c7e321f994076daad775b03dfa5df169bbf`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_environmental_multi_parameter` · proposed · proposal · 42 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm external I2C pull-ups and sensor addresses. Bypass assignment is based on the shared rail. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_jeffkub_beer_gauge_sensorboard_current/functional_blocks.html
<!-- catalogue-blocks:end -->

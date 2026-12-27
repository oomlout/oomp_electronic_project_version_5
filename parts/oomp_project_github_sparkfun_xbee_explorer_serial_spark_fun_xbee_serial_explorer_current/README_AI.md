<!-- oomp:reference:start -->
# Spark Fun XBee Serial Explorer

[Definition](../../config/part_details/oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1879ca860920aaf71d0044138dbefa2949350795c7c7fbbf63cf5e3e3cf2051f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_rs232_sparkfun` · partial · machine · 143 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_serial_spark_fun_xbee_serial_explorer_current/functional_blocks.html
<!-- catalogue-blocks:end -->

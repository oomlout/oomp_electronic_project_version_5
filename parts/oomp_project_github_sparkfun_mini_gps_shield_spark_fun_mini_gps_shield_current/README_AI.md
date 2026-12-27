<!-- oomp:reference:start -->
# Spark Fun Mini GPS Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2e681ab6a2027a2230466bd6efd44b3e0d99b9795ed544e25bfcb47de9a50174`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_gps_shield_uart_sparkfun` · proposed · machine · 92 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B4) | Backup supply | V_BATT and ground reach the backup branch. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B5) | GPS serial | GPS_RX and GPS_TX share GPS_CTRL, V_BATT and 3.3V. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B6) | Host digital row | RX/0 and TX/1 reach S1 alongside contacts 4 and 5. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B7) | Card and host row | Host contacts 10–13 reach the translated card path. A0–3 share the row. |
<!-- catalogue-blocks:end -->

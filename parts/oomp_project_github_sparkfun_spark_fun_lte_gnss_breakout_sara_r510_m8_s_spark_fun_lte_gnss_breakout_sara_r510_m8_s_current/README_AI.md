<!-- oomp:reference:start -->
# Spark Fun LTE GNSS Breakout SARA R510 M8 S

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e9f03a3b67edfe6309f59422a1c5ca47edfc6337795d5c0298bbcae9e52ee51a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_radio_cellular_sparkfun` · proposed · machine · 519 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B88) | Modem control | SARA_INT, SARA_ON and reset accompany V_EXT, VCCIO and 3.3V. Check enable and level selection. |
| [SERIAL0](oomp_normalized/presentation/functional_blocks.html#B89) | Modem serial | RX and TX share the row with CTS, RTS, DCD, DSR, DTR and RI. Check logic domain. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B90) | SARA I2C | SARA_SCL and SARA_SDA share this row with 3.3V and GND. Check translation and pulls. |
| [J19](oomp_normalized/presentation/functional_blocks.html#B91) | Drain access | Net-(Q3-D) to Q3. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B92) | Drain access | Net-(Q1-D) to Q1. |
<!-- catalogue-blocks:end -->

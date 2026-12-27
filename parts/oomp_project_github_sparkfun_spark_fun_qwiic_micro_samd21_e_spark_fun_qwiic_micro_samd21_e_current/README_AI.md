<!-- oomp:reference:start -->
# Spark Fun Qwiic Micro SAMD21 E

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6df048f07ac64ceabab40b1e3d0bed356342409f1223ae4ae3fc8d98e1d74857`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_samd_sparkfun` · proposed · machine · 125 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B3) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC_RIGHT_ANGLE / U3 ATSAMD21E18A-U |
| [J3](oomp_normalized/presentation/functional_blocks.html#B11) | SPI access | Access the synchronous serial bus · Exposes D5, D6, D7, DAC, MISO, MOSI, SCK · connects to U3 ATSAMD21E18A-U |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | UART serial | Connect serial transmit and receive lines · Exposes RX, TX · connects to U3 ATSAMD21E18A-U |
<!-- catalogue-blocks:end -->

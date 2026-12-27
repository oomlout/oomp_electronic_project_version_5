<!-- oomp:reference:start -->
# Micro Mod Datalogging Carrier Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ff5ac1888652c876868d341bbb8a98a49ca2702ad2d350325fa89f8d4781bf15`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_micromod_sparkfun` · proposed · machine · 257 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J14](oomp_normalized/presentation/functional_blocks.html#B3) | I2C and power | GND to U1. I2C_SCL to J3. I2C_SDA to J3. QWIIC_PWR to U1. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B33) | Reset | ~{RESET} to J2. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B34) | I2C interrupt | I2C_~{INT} to J6. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B35) | Battery leads | GND to U1. V_BATT to U2. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B36) | Supply rails | 3.3V_LP to U3. GND to U1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B37) | Analog and I/O | A0 and A1 share this row with D0, D1 and PWM0 and PWM1. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B38) | External SPI | SPI_CIPO, SPI_COPI and SPI_SCK also reach J11. Use HEADER_CS and verify 3.3V_LP. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B39) | Low power UART | 3.3V_LP to U3. GND to U1. RX1 to J6. TX1 to J6. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B40) | SWD debug | SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground. |
<!-- catalogue-blocks:end -->

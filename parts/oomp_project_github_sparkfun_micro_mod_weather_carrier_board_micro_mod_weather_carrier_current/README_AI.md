<!-- oomp:reference:start -->
# Micro Mod Weather Carrier

[Definition](../../config/part_details/oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ea7153d8d99d4311cb4fb35b1673aa8de9dade84e27cfacb762680e32c2bbc01`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_carrier_micromod_sparkfun` · proposed · machine · 293 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J14](oomp_normalized/presentation/functional_blocks.html#B2) | I2C and power | 3.3V to MEAS0. GND to U1. I2C_SCL to U1. I2C_SDA to U1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B44) | Ground access | GND to U1. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B45) | PWM outputs | PWM0 to J15. PWM1 to J15. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B46) | Serial access | GND to U1. RX2 to J15. TX2 to J15. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B47) | Serial access | GND to U1. RX1 to J15. TX1 to J15. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B48) | SPI expansion | SPI_CIPO, SPI_COPI and SPI_SCK also reach J11. HEADER_CS selects the external target. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B49) | SWD debug | SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground. |
<!-- catalogue-blocks:end -->

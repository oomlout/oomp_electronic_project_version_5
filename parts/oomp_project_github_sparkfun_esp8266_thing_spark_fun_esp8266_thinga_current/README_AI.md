<!-- oomp:reference:start -->
# Spark Fun ESP8266 Thinga

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `529855319e66a30c548904904996c8ccaed1dc01bd0ded4344ad1733c8b73489`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_esp8266_sparkfun` · proposed · machine · 201 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B29) | I2C expansion | GPIO2/SDA and GPIO14/SCL reach U1 and optional U5 to U7. Check pull-up links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B30) | ESP8266 I/O | ADC to U1. CHIP_EN to U1. GND to U1. GPIO0 to U1. GPIO4 to U1. GPIO5 to U1. GPIO12 to U1. GPIO13 to U1. GPIO16 to U1. VIN to U4. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B31) | FTDI serial | U0RXI and U0TXO reach U1. Check DTR reset coupling and FTDI_VCC. |
<!-- catalogue-blocks:end -->

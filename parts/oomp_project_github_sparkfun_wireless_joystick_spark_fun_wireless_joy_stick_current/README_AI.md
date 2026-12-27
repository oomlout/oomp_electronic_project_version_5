<!-- oomp:reference:start -->
# Spark Fun Wireless Joy Stick

[Definition](../../config/part_details/oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `694b3b13c8834e5feecfa4d6a358e0625fe4e558af595ebb95db961128a3cd73`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_joystick_sparkfun` · proposed · machine · 254 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B17) | Gauge bus | U8 SCL/SDA meet U6 with R10/R11 and the JP2 bias option. Includes 3.3V and ground. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B18) | Battery access | VBAT and ground shared with J5 and U7, monitored via U6. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | SPI breakout | U8 SPI_MISO, SPI_MOSI and SPI_SCK with 3.3V and two returns. No CS pin. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B20) | GPIO and analog | A4/A5 and D10-13 lead to U8. D13 also drives D5 through R16. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B21) | SWD programming | Access ATSAMD21G-A U8 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |
| [U5](oomp_normalized/presentation/functional_blocks.html#B23) | XBee socket | DIN/DOUT access U8 D0/RXI and D1/TXO with supply and return. Other functions depend on the fitted module. |
<!-- catalogue-blocks:end -->

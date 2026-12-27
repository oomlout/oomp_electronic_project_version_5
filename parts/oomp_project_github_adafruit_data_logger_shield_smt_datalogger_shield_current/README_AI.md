<!-- oomp:reference:start -->
# SMT Datalogger Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a581ffe650af90958e09736b3e00487ade83a69e46938570e42656461b352280`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_rtc_adafruit` · proposed · machine · 147 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B9) | Arduino logger buses | RTC_SCL and RTC_SDA serve the clock. MISO, MOSI, SCK and SD_CS serve the card. |
| [CN1](oomp_normalized/presentation/functional_blocks.html#B10) | Card and clock | SD_CD and SD_WP reach the socket. SQW comes from the RTC. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | Digital contacts D0–7 reach the host. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Select and LEDs | SD_CS and two LED resistor taps reach JP3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Power and control | Host power and reset row. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B14) | RTC bus row | RTC_SCL and RTC_SDA share the Arduino A pin row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Card SPI row | SCK, MOSI and SD_CS reach the buffer. MISO returns from the card. |
| [I2C0](oomp_normalized/presentation/functional_blocks.html#B16) | I²C access | RTC_SCL and RTC_SDA reach the DS1307. |
<!-- catalogue-blocks:end -->

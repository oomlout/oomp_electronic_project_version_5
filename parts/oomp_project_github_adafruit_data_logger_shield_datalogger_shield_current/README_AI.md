<!-- oomp:reference:start -->
# Datalogger Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `313683b38b6fab6aaf35a04a021f4d887ffe03860c69347961ebec9131d32eb8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_data_logger_rtc_adafruit` · partial · machine · 145 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

split or absent net Net-(JP2-Pad8) at JP4.8 | split or absent net Net-(JP2-Pad8) at U$1.D7 | terminal difference Net-(JP2-Pad8) [('JP4', '8'), ('U$1', 'D7')] | unmapped nets ['N$101'] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle originals unavailable as XML. Export merges D7 and D8 while converted copper separates them.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B8) | Arduino logger buses | RTC_SCL and RTC_SDA serve the clock. MISO, MOSI, SCK and SD_CS serve the card. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | JP4.8 reaches D7 on N$101. JP2.8 reaches D8 on N$111. Only the schematic export joins them. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B10) | Card and clock | SD_CD and SD_WP reach the socket. SQW comes from the RTC. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B11) | Power and control | Host power and reset row. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B12) | RTC bus row | RTC_SCL and RTC_SDA share the Arduino A pin row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Card SPI row | SCK, MOSI and SD_CS reach the buffer. MISO returns from the card. Check D8 on pin 8. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B14) | Indicator taps | Both contacts reach separate LED resistors. |
| [I2C0](oomp_normalized/presentation/functional_blocks.html#B15) | I²C access | RTC_SCL and RTC_SDA reach the DS1307. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | SPI and control | SCK, MOSI, MISO and SD_CS share the card bus. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B21) | Serial programming | MISO, MOSI and SCK share the programming rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->

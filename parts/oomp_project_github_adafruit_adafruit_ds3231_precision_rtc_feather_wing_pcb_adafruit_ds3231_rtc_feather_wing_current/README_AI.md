<!-- oomp:reference:start -->
# Adafruit DS3231 RTC Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_feather_wing_pcb_adafruit_ds3231_rtc_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_feather_wing_pcb_adafruit_ds3231_rtc_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `00b2b2e1ddeccaa936ab5dff4f34ea52df43b6e442beca17614e03953302f6a7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_clock_i2c_adafruit` · proposed · machine · 88 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ds3231_precision_rtc_feather_wing_pcb_adafruit_ds3231_rtc_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | RTC bus and I/O | SCL and SDA reach IC1. GPIO5 through GPIO13 as fitted, EN and USB go to MS1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Feather fanout | MISO, MOSI, SCK, RX, TX and A0 to A5 pass to MS1. Reset also reaches SW1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Host battery | VBAT connects to MS1 only. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | RTC backup | CR1220 positive connects to B1 and IC1 VBAT. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | RTC signals | IC1 provides 32KHZ and SQW/INT. Pin 1 reaches its reset pin. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B9) | RTC and fanout | SCL and SDA reach IC1. Serial, SPI and GPIO contacts pass to JP1 and JP4. |
<!-- catalogue-blocks:end -->

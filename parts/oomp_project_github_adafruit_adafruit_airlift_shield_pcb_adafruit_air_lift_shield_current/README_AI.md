<!-- oomp:reference:start -->
# Adafruit Air Lift Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ec18ab696b99014a6c63971bb92610c8b47d52246ea53b1007c391bf7cf6594f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_wifi_adafruit` · proposed · machine · 235 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B23) | Digital and bus | D8 to D13, SDA, SCL and AREF reach M1. Verify ICSP links separately. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B24) | Module control | ESP32_CS to U2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B25) | Signal contact | SCK to U2. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B26) | Signal contact | MOSI to U2. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B27) | Module control | SDCS to U2. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B28) | Signal contact | ESP_RX to U2. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B29) | Signal contact | ESP_TX to TX_JMP0. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B30) | Module control | ESP32_BUSY to IRQ_JMP0. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B31) | Module control | ESP32_RESET to U2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B32) | Module control | GPIO0 to G0_JMP0. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B33) | Signal contact | MISO to IC1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B34) | Analog fanout | A0 through A5 parallel M1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B35) | GPIO access | D0 to D7 parallel M1. Check individual links before use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B36) | Host power | VIN, +5V, +3V, VIOREF and reset parallel M1. NC connects to RESERVED. |
| [M1](oomp_normalized/presentation/functional_blocks.html#B37) | Arduino host | ICSP MISO, MOSI and SCK require link checks. SDA and SCL also reach JP5. Verify separate selects. |
<!-- catalogue-blocks:end -->

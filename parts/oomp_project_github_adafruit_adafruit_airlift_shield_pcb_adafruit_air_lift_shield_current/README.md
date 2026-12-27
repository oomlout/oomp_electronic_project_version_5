# Adafruit AirLift Shield

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **29 of 38 eligible references (76.3%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C7 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14 | 10 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R7, R8 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | RGB PLCC | RGBLED_3535_PLCC6 | Component family was inferred, but package size was not. |
| ECC1 | ATECC108 | SOIC8 | No supported OOMP component family could be inferred. |
| IC1 | 74AHC1G125 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC4 | AP2112-3.3 | SOT23-5L | No supported OOMP component family could be inferred. |
| M1 | ARDUINO_R3_ICSP_NODIM | ARDUINOR3_ICSP_NODIM | No supported OOMP component family could be inferred. |
| SW2 | Tactile | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U2 | 74HC4050 | SOIC16 | No supported OOMP component family could be inferred. |
| X1 | microSd | MICROSD | No supported OOMP component family could be inferred. |
| X2 | ESP32_WROOM32 | WROOM32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Airlift-Shield-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

IC1 buffers the return path. ECC1 is a separate authentication part. Verify ICSP links and separate SD and radio selects. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

48 blocks · 235 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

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

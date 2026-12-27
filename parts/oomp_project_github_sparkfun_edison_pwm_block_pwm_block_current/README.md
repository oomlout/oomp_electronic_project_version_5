# Hardware/PWM_Block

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

OOMP matched **29 of 34 eligible references (85.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19 | 14 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | B340A | SMA-DIODE | Component family was inferred, but package size was not. |
| U1 | PCA9685 | TSSOP-28_4MM | No supported OOMP component family could be inferred. |
| U2 | PCA9306 | PCA9306DC-1_1 | No supported OOMP component family could be inferred. |
| U3 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U4 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_PWM_Block)


<!-- catalogue-blocks:start -->
## Functional blocks

PCA9685 runs on VSYS. Channels 0-7 have VCC pulls and headers. CH8-15 stay open. SJ7 offers a diode path from VSYS. R4/R5 marked DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 254 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B7) | Channel supply | VCC and ground feed the eight output rows. Check D1 and SJ7 before external supply use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | PWM 0 | Access U1 CH0 with R13 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | PWM 1 | Access U1 CH1 with R12 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | PWM 2 | Access U1 CH2 with R11 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | PWM 3 | Access U1 CH3 with R10 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | PWM 4 | Access U1 CH4 with R9 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | PWM 5 | Access U1 CH5 with R8 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B14) | PWM 6 | Access U1 CH6 with R7 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B15) | PWM 7 | Access U1 CH7 with R6 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [U4](oomp_normalized/presentation/functional_blocks.html#B16) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 reach U2. |
<!-- catalogue-blocks:end -->

# Hardware/SparkFun_MP3_Breakout-VS1033D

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

OOMP matched **45 of 50 eligible references (90.0%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C6 | 3 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C7, C9, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22 | 14 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C8 | 2 | [`electronic_capacitor_0402_18_pico_farad`](https://oom.lt/electronic_capacitor_0402_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C12, C23, C24 | 4 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0402_47_nano_farad`](https://oom.lt/electronic_capacitor_0402_47_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R10, R11, R14, R15, R16, R17 | 10 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R9 | 2 | [`electronic_resistor_0402_20_ohm`](https://oom.lt/electronic_resistor_0402_20_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0402_10_ohm`](https://oom.lt/electronic_resistor_0402_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 12.288MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| U1 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | VS1053 | LQFP-48 | No supported OOMP component family could be inferred. |
| U$2 | 2.8 | SC70 | No supported OOMP component family could be inferred. |
| U$12 | 1.8 | SC70 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MP3_Breakout-VS1033D)


<!-- catalogue-blocks:start -->
## Functional blocks

VS1033D project. U2 uses VS1053 on a VS1033 symbol. JP4 can link AGND and GND. Separate regulators serve AVDD, CVDD and IOVDD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 178 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the fitted codec and pinout. Project VS1033D, U2 value VS1053, symbol VS1033.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B32) | Line input and I/O | LINEIN feeds R13. VCO and GPIO4 to GPIO7 reach U2. AGND can link to GND via JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B33) | Codec control | U2 RX, TX, DREQ, BSYNC, RESET and GPIO2/3. MICN is direct and MICP feeds R12. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B34) | SPI and outputs | CS, SCLK, SI and SO reach U2. LEFT, RIGHT and GBUF also feed RC branches. GPIO0 and GPIO1 have pulls to GND. |
<!-- catalogue-blocks:end -->

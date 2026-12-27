# Hardware/RGB Matrix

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

OOMP matched **35 of 44 eligible references (79.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C10 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C9 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25 | 24 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| IC1 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC2 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC3 | AVR-MEGA8-AI | TQFP32-08 | No supported OOMP component family could be inferred. |
| IC4 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| JP3 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| U3 | 16 MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |
| ULN2803 | ULN2803SOICW | SO18L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LED_Matrix_Serial_Interface_RGB)


<!-- catalogue-blocks:start -->
## Functional blocks

IC1 cascades to IC2 and IC4. ULN2803 sinks eight rows. JP3 and JP4 split the two SPI data directions.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 217 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | SPI feed | MOSI, SCK and CS reach IC3. MISO is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | SPI return | MISO, SCK and CS reach IC3. MOSI is on JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | Matrix rows 5–8 | ROW5 to ROW8 reach ULN2803. Twelve RGB columns use the shift-register resistor paths. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Matrix rows 1–4 | ROW1 to ROW4 reach ULN2803. Twelve RGB columns use the shift-register resistor paths. |
| [U2](oomp_normalized/presentation/functional_blocks.html#B20) | AVR programming | MISO, MOSI, SCK and RST reach IC3. Supply and ground complete the ISP row. |
<!-- catalogue-blocks:end -->

# Hardware/RG_Medium_Matrix-v11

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

OOMP matched **10 of 18 eligible references (55.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C9 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| IC1 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC2 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC3 | AVR-MEGA8-AI | TQFP32-08 | No supported OOMP component family could be inferred. |
| JP3 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| U3 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |
| ULN1 | uln2803 | SO18L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LED_Matrix_Serial_Interface_RedGreen)


<!-- catalogue-blocks:start -->
## Functional blocks

IC3 drives the ULN1 row array and two cascaded registers. RST belongs to IC3 pad 29, U2 pad 5 and R1 pad 1. JP3 and JP4 carry VCC separately. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 143 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Matrix SPI input | MOSI, SCK and CS reach IC3. Pins 5 and 6 carry VCC. MISO is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Matrix SPI return | MISO, SCK and CS reach IC3. Pins 1 and 2 carry VCC. MOSI is on JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Green matrix lines | IC2 G1 to G8 and ULN1 ROW_1 to ROW_4 reach this row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Red matrix lines | IC1 R1 to R8 and ULN1 ROW_5 to ROW_8 reach this row. |
<!-- catalogue-blocks:end -->

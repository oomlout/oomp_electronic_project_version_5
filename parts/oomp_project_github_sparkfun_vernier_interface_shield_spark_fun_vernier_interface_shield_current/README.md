# Hardware/SparkFun_Vernier_Interface_Shield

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

OOMP matched **26 of 39 eligible references (66.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9, JP10 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6, R7, R11, R12, R13, R15, R17, R18, R20 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R8, R9, R10 | 6 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R16 | 2 | [`electronic_resistor_0603_15000_ohm`](https://oom.lt/electronic_resistor_0603_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R19 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | Male | 1X10_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | Male | 1X06_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP5 | BTA | BTA | No supported OOMP component family could be inferred. |
| JP6 | BTA | BTA | No supported OOMP component family could be inferred. |
| JP7 | BTD | BTD | No supported OOMP component family could be inferred. |
| JP8 | BTD | BTD | No supported OOMP component family could be inferred. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| S3 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S4 | D12 | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | 74HC4052SO | SO16 | No supported OOMP component family could be inferred. |
| U2 | LMV358SOICT | SO08-TIGHT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Vernier_Interface_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

U1 switches AUTOID, VRES and digital signals onto A5 and A4. U2 conditions AS1_AN1 and AS2_AN1 for A1 and A3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 144 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Arduino multiplexer control | MUX_A0 and MUX_A1 accompany digital I/O and ground. SCL, SDA and AREF have no peers. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | 0 and 1 reach JP2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B17) | Digital I/O | 12 reaches S4 and 13 reaches LED1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B18) | Power rails | Shared contacts on 5V, GND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B19) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B20) | Digital I/O | The D1 and D2 I/O lines accompany shared contacts 0 and 1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Power and control | IOREF, RESET, VIN and rails reach JP1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B22) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
<!-- catalogue-blocks:end -->

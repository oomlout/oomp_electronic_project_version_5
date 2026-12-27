# Hardware/BBB_Breakout_Cape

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

OOMP matched **17 of 20 eligible references (85.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3, U$4, U$5 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_23_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SJ1 | I2C EN | SMT-JUMPER_3_2-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| U1 | EEPROM-I2CSMD | SO08 | No supported OOMP component family could be inferred. |
| U$1 | BEAGLE_BONE_BLACK_CAPE | BEAGLE_BONE_BLACK_CAPE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BeagleBone_Black_Proto_Cape)


<!-- catalogue-blocks:start -->
## Functional blocks

U1 uses the cape I²C pair. SJ3/4 change A1 and A0. SJ5 can raise WP against R6.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 225 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B11) | BeagleBone cape rows | P8 and P9 carry GPIO, AIN0 to AIN6, SCL, SDA and supply connections. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Indicator contacts | JP1 reaches R7 and JP2 reaches R8 in the indicator branches. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Indicator contacts | JP1 reaches R7 and JP2 reaches R8 in the indicator branches. |
| [U$2](oomp_normalized/presentation/functional_blocks.html#B14) | Host breakout | BeagleBone cape contacts pass through to matching rows. |
| [U$3](oomp_normalized/presentation/functional_blocks.html#B15) | Host breakout | BeagleBone cape contacts pass through to matching rows. |
| [U$4](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies. |
| [U$5](oomp_normalized/presentation/functional_blocks.html#B17) | Host breakout | Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies. |
<!-- catalogue-blocks:end -->

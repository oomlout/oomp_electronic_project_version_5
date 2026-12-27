# Adafruit Capacitive Touch HAT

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

OOMP matched **26 of 41 eligible references (63.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| ADDR0, IRQ0, JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, UNK#26 | 15 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_75000_ohm`](https://oom.lt/electronic_resistor_0805_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AL1 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL2 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL3 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL4 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL5 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL6 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL7 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL8 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL9 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL10 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL11 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| AL12 | ALLIGATORCLIP_MICRO | ALLIGATORCLIP | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | PI_HAT_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | MPR121 | QFN20_3MM_NOTHERMAL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Capacitive-Touch-HAT-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

Each electrode fans out to a clip and a contact. R6 biases ADDR and C4 filters VREG. SJ2 can connect IRQ to GPIO26.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

38 blocks · 156 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ADDR0](oomp_normalized/presentation/functional_blocks.html#B19) | Control contacts | ADDR reaches U2 and R6. |
| [IRQ0](oomp_normalized/presentation/functional_blocks.html#B20) | Control contacts | IRQ reaches U2 and the indicator branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | Touch electrode | ELEC11 reaches U2 and the matching clip. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B22) | Touch electrode | ELEC2 reaches U2 and the matching clip. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B23) | Touch electrode | ELEC1 reaches U2 and the matching clip. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B24) | Touch electrode | ELEC0 reaches U2 and the matching clip. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B25) | Touch electrode | ELEC10 reaches U2 and the matching clip. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Touch electrode | ELEC9 reaches U2 and the matching clip. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B27) | Touch electrode | ELEC8 reaches U2 and the matching clip. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B28) | Touch electrode | ELEC7 reaches U2 and the matching clip. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B29) | Touch electrode | ELEC6 reaches U2 and the matching clip. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B30) | Touch electrode | ELEC5 reaches U2 and the matching clip. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B31) | Touch electrode | ELEC4 reaches U2 and the matching clip. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B32) | Touch electrode | ELEC3 reaches U2 and the matching clip. |
| [UNK#26](oomp_normalized/presentation/functional_blocks.html#B33) | Digital I/O | GPIO26 reaches the selectable IRQ path through SJ2. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B34) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B35) | Pi touch controller | SCL and SDA serve the touch interface alongside GPIO, supply rails and ground. |
<!-- catalogue-blocks:end -->

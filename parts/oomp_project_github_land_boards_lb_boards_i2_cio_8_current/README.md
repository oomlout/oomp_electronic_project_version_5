# I2C Cards/I2CIO-8/Rev-X2/I2CIO-8

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_i2_cio_8_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_i2_cio_8_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **16 of 34 eligible references (47.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R12, R13, R14, R15 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R7, R8, R9, R10, R11 | 9 | [`electronic_resistor_0805_330_ohm`](https://oom.lt/electronic_resistor_0805_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D0 | LED-fixed | LEDs:LED-3MM | Component family was inferred, but package size was not. |
| D1 | LED-fixed | LEDs:LED-3MM | Component family was inferred, but package size was not. |
| D2 | LED-fixed | LEDs:LED-3MM | Component family was inferred, but package size was not. |
| D3 | LED-fixed | LEDs:LED-3MM | Component family was inferred, but package size was not. |
| D9 | LED-fixed | LEDs:LED-3MM | Component family was inferred, but package size was not. |
| H4 | CONN_02X04 | Pin_Headers:Pin_Header_Straight_2x04 | No supported OOMP component family could be inferred. |
| H5 | CONN_02X03 | Pin_Headers:Pin_Header_Straight_2x03 | No supported OOMP component family could be inferred. |
| H8 | CONN_2 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| H9 | CONN_2 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| J1 | CONN_01X05 | Pin_Headers:Pin_Header_Angled_1x05 | Component family was inferred, but package size was not. |
| J2 | CONN_01X05 | Pin_Headers:Pin_Header_Angled_1x05 | Component family was inferred, but package size was not. |
| MTG5 | MTG_HOLE | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG6 | MTG_HOLE | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG7 | MTG_HOLE | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG?1 | MTG_HOLE | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| TEST | TEST | DougsNewMods:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| TEST1 | TEST | DougsNewMods:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U1 | MCP23008P | Housings_DIP:DIP-18_W7.62mm_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)

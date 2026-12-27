# Pro Micro-ATX/Micro-ATX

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

OOMP matched **18 of 37 eligible references (48.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C6, C7 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J7, J8, J10, J11, J12, J14, J15, J17 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK | UNO_R3_SHIELD_NOLABELS_LOCK | No supported OOMP component family could be inferred. |
| J1 | CONN_01X05 | Connectors:1X05 | Component family was inferred, but package size was not. |
| J2 | ATX24RH | Connectors:ATX24_RIGHT_ANGLE | No supported OOMP component family could be inferred. |
| J3 | CONN_02X03 | Connectors:2X3-NS | Component family was inferred, but package size was not. |
| J4 | CONN_02X04 | Connectors:2X4 | Component family was inferred, but package size was not. |
| J5 | CONN_02X03 | Connectors:2X3-NS | Component family was inferred, but package size was not. |
| J6 | CONN_02X03 | Connectors:2X3-NS | Component family was inferred, but package size was not. |
| J9 | USB_B_PTH | Connectors:USB-B-PTH | No supported OOMP component family could be inferred. |
| M1 | ATMEGA32U4TQFP-44 | IC:TQFP44 | No supported OOMP component family could be inferred. |
| REF** | MountingHole_3.7mm | Mounting_Holes:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| U1 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U2 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U3 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U4 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U5 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U6 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U7 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U8 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| Y1 | CRYSTAL-16MHZSMD-5X3.2 | Clocks:CRYSTAL-SMD-5X3.2-4PAD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/StupidArduinos)


<!-- catalogue-blocks:start -->
## Functional blocks

Micro-ATX lacks the legacy library cache. J13 and J16 are schematic-only references.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 334 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->

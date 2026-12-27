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


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Micro ATX modules">](oomp_normalized/presentation/module_square.svg)

[Unresolved](#unresolved-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Controller](#controller-blocks) | [Programming](#programming-blocks) | [Memory](#memory-blocks) | [Clock](#clock-blocks)

### Unresolved blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [sparkfun](../../navigation/functional_block/unresolved/device/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/unresolved/device/sparkfun/spar_db9253/README.md) | B1 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/analog/capacitor/sparkfun/spar_db9253/README.md) | [C10 22PF-0603-50V-5%](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_db9253_b3](../../navigation/functional_block/analog/capacitor/sparkfun/spar_db9253_b3/README.md) | [C6 1.0UF-0603-16V-10%](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_db9253_b4](../../navigation/functional_block/analog/capacitor/sparkfun/spar_db9253_b4/README.md) | [C7 1.0UF-0603-16V-10%](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_db9253_b5](../../navigation/functional_block/analog/capacitor/sparkfun/spar_db9253_b5/README.md) | [C8 0.1UF-0603-100V-10%](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_db9253_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_db9253_b6/README.md) | [C9 22PF-0603-50V-5%](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/analog/resistor/sparkfun/spar_db9253/README.md) | [R1 22OHM](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_db9253_b24](../../navigation/functional_block/analog/resistor/sparkfun/spar_db9253_b24/README.md) | [R2 22OHM](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B26 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_db9253/README.md) | [R4 4.7KOHM](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B27 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_db9253_b27](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_db9253_b27/README.md) | [R5 4.7KOHM](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/connector/header/sparkfun/spar_db9253/README.md) | J1 CONN_01X05 (unmatched) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b8](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b8/README.md) | [J10 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b9](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b9/README.md) | [J11 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b10](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b10/README.md) | [J12 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b11](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b11/README.md) | [J14 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b12](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b12/README.md) | [J15 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b13](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b13/README.md) | [J17 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/connector/contact/sparkfun/spar_db9253/README.md) | J2 ATX24RH (unmatched) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b15](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b15/README.md) | J3 CONN_02X03 (unmatched) |
| [B16 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b16](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b16/README.md) | J4 CONN_02X04 (unmatched) |
| [B17 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b17](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b17/README.md) | J5 CONN_02X03 (unmatched) |
| [B18 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b18](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b18/README.md) | J6 CONN_02X03 (unmatched) |
| [B19 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b19](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b19/README.md) | [J7 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B20 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_db9253_b20](../../navigation/functional_block/connector/header/sparkfun/spar_db9253_b20/README.md) | [J8 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B21 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/connector/usb/sparkfun/spar_db9253/README.md) | J9 USB_B_PTH (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Microcontroller](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/controller/microcontroller/sparkfun/spar_db9253/README.md) | M1 ATMEGA32U4TQFP-44 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_db9253/README.md) | [R3 10KOHM-0603-1_10W-1%](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253/README.md) | U1 EEPROM-I2CEIAJ (unmatched) |
| [B29 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253_b29](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253_b29/README.md) | U2 EEPROM-I2CEIAJ (unmatched) |
| [B30 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253_b30](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253_b30/README.md) | U3 EEPROM-I2CEIAJ (unmatched) |
| [B31 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253_b31](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253_b31/README.md) | U4 EEPROM-I2CEIAJ (unmatched) |
| [B32 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253_b32](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253_b32/README.md) | U5 EEPROM-I2CEIAJ (unmatched) |
| [B33 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253_b33](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253_b33/README.md) | U6 EEPROM-I2CEIAJ (unmatched) |
| [B34 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253_b34](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253_b34/README.md) | U7 EEPROM-I2CEIAJ (unmatched) |
| [B35 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_db9253_b35](../../navigation/functional_block/memory/eeprom/sparkfun/spar_db9253_b35/README.md) | U8 EEPROM-I2CEIAJ (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_db9253](../../navigation/functional_block/clock/crystal/sparkfun/spar_db9253/README.md) | Y1 CRYSTAL-16MHZSMD-5X3.2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Micro-ATX lacks the legacy library cache. J13 and J16 are schematic-only references.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 334 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->

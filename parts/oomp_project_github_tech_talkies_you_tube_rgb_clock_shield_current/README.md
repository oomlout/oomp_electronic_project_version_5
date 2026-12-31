# RGB clock shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tech_talkies_you_tube_rgb_clock_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tech_talkies_you_tube_rgb_clock_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 18 eligible references (27.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4, U5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | Battery_Cell | Battery:BatteryHolder_Keystone_103_1x20mm | No supported OOMP component family could be inferred. |
| H1 | MountingHole1 | ArduinoMountingHoles:Arduino_MountingHole | Component family was inferred, but package size was not. |
| H2 | MountingHole2 | ArduinoMountingHoles:Arduino_MountingHole | Component family was inferred, but package size was not. |
| H3 | MountingHole3 | ArduinoMountingHoles:Arduino_MountingHole | Component family was inferred, but package size was not. |
| H4 | MountingHole4 | ArduinoMountingHoles:Arduino_MountingHole | Component family was inferred, but package size was not. |
| J1 | RGB Panel | Connector_PinHeader_2.54mm:PinHeader_2x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| U1 | OFF | ArduinoPinSockets:Arduino_PinSocket_1x03_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U2 | Analog_1 | ArduinoPinSockets:Arduino_PinSocket_1x08_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U3 | Analog_2 | ArduinoPinSockets:Arduino_PinSocket_1x06_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U6 | Digital_1 | ArduinoPinSockets:Arduino_PinSocket_1x10_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U7 | Digital_2 | ArduinoPinSockets:Arduino_PinSocket_1x08_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U8 | DS1307+ | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| Y1 | 32.768 | Crystal:Crystal_C38-LF_D3.0mm_L8.0mm_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/TechTalkies/YouTube)


<!-- square:start -->
## Inside the board

[board_pattern_clock_clock_display](../board_pattern_clock_clock_display/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Controller headers](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | U2, U3, U6, U7, U1, U4, U5 |
| [DS1307 clock](oomp_normalized/presentation/modules/B2.svg) | [functional_block_clock_realtime](../functional_block_clock_realtime/README.md) | U8, Y1, BT1, R1, R2 |
| [RGB panel connector](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_display](../functional_block_connector_display/README.md) | J1 |
| [Light sensor connector](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | J2 |

[Source at bfc065e15d](https://github.com/TechTalkies/YouTube/tree/bfc065e15d6ca5dd77d77a0696ab4ff05707769f) · [Source manifest](../../config/part_details/oomp_project_github_tech_talkies_you_tube_rgb_clock_shield_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 5 placements, 0 missing models and 0 placements to review. 9 footprints remain unmatched.

Original design from [TechTalkies/YouTube](https://github.com/TechTalkies/YouTube). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_tech_talkies_you_tube_rgb_clock_shield_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_tech_talkies_you_tube_rgb_clock_shield_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_tech_talkies_you_tube_rgb_clock_shield_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A real-time clock and RGB display connector share controller headers with a light sensor input.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U1, U4 and U5 have no named signal connections in the PCB. Check which controller and panel are intended.
<!-- catalogue-blocks:end -->

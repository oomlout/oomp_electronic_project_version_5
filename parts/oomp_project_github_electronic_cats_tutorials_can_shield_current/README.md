# CANBus/Hardware/CAN_Shield/CAN_Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_tutorials_can_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_tutorials_can_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 20 eligible references (40.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| MH1, MH2, MH3, MH4, MH5, MH6 | 6 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Power | Connector_PinSocket_2.54mm:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | PWM | Connector_PinSocket_2.54mm:PinSocket_1x10_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Analog | Connector_PinSocket_2.54mm:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J4 | PWM | Connector_PinSocket_2.54mm:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | Analog | Connector_PinSocket_2.54mm:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J6 | Communication | Connector_PinSocket_2.54mm:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J7 | Digital | Connector_PinSocket_2.54mm:PinSocket_2x18_P2.54mm_Vertical | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J8 | Screw_Terminal_01x02 | TerminalBlock:TerminalBlock_bornier-2_P5.08mm | No supported OOMP component family could be inferred. |
| R1 | 60 | Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 60 | Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| Ref** | Val** | Aesthetics:heart | No supported OOMP component family could be inferred. |
| U2 | TCAN1051HGV | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/tutorials)

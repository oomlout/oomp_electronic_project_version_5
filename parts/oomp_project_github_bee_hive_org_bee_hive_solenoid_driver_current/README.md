# hardware/PCBs/solenoid_driver/solenoid_driver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bee_hive_org_bee_hive_solenoid_driver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bee_hive_org_bee_hive_solenoid_driver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **1 of 18 eligible references (5.6%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100nF | Capacitor_THT:C_Disc_D7.0mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | D_Schottky | Diode_THT:D_DO-201AD_P15.24mm_Horizontal | Component family was inferred, but package size was not. |
| D2 | D_Schottky | Diode_THT:D_DO-201AD_P15.24mm_Horizontal | Component family was inferred, but package size was not. |
| J1 | from_mainboard | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J2 | 12V power | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J3 | to_solenoid2 | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J4 | to_solenoid1 | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J5 | 12V power | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| Q1 | Q_NMOS_GDS | Package_TO_SOT_THT:TO-220-3_Vertical | Component family was inferred, but package size was not. |
| Q2 | Q_NMOS_GDS | Package_TO_SOT_THT:TO-220-3_Vertical | Component family was inferred, but package size was not. |
| R1 | 1k | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| R2 | 1k | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| R3 | 47 | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| R4 | 47 | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| R5 | 10k | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| R6 | 10k | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| U1 | MIC4427 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/BeeHive-org/BeeHive)

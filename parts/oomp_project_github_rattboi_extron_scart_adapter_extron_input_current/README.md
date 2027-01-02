# extron-input/bottom/extron-input

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rattboi_extron_scart_adapter_extron_input_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rattboi_extron_scart_adapter_extron_input_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 22 eligible references (13.6%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J8, J9, J10 | 3 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 0.1uF | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| D1 | 1N4148 | Diode_THT:D_DO-35_SOD27_P2.54mm_Vertical_AnodeUp | Component family was inferred, but package size was not. |
| D2 | 1N4728A | Diode_THT:D_DO-35_SOD27_P2.54mm_Vertical_AnodeUp | Component family was inferred, but package size was not. |
| J1 | SCART-F | extron-input:SCART_F_RA | No supported OOMP component family could be inferred. |
| J2 | RED | extron-input:rca_combined | Component family was inferred, but package size was not. |
| J3 | GREEN | extron-input:rca_combined | Component family was inferred, but package size was not. |
| J4 | BLUE | extron-input:rca_combined | Component family was inferred, but package size was not. |
| J5 | SYNC | extron-input:rca_combined | Component family was inferred, but package size was not. |
| J6 | PHOENIX | Connector_JST:JST_XH_S3B-XH-A-1_1x03_P2.50mm_Horizontal | Component family was inferred, but package size was not. |
| J7 | SENSE | Connector_JST:JST_XH_S2B-XH-A_1x02_P2.50mm_Horizontal | Component family was inferred, but package size was not. |
| J11 | RED | extron-input:rca_combined | Component family was inferred, but package size was not. |
| J12 | BLUE | extron-input:rca_combined | Component family was inferred, but package size was not. |
| J13 | SYNC | extron-input:rca_combined | Component family was inferred, but package size was not. |
| R1 | 680KΩ | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P1.90mm_Vertical | Component family was inferred, but package size was not. |
| R2 | 100Ω | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P1.90mm_Vertical | Component family was inferred, but package size was not. |
| R3 | 1KΩ | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P1.90mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | SW_DPDT_x2 | Button_Switch_THT:SW_CuK_JS202011AQN_DPDT_Angled | Component family was inferred, but package size was not. |
| U1 | LM1881 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/rattboi/extron-scart-adapter)

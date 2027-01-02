# HamRadio/RF-Amp/RF-Amp

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_rf_amp_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_rf_amp_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 19 eligible references (21.1%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_quarter_watt_through_hole_15000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_quarter_watt_through_hole_3300_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_quarter_watt_through_hole_120_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_quarter_watt_through_hole_10_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100nF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 100nF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C3 | 100nF | Capacitor_THT:C_Disc_D3.0mm_W2.0mm_P2.50mm | Component family was inferred, but package size was not. |
| MTG1 | CONN_1 | MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG2 | CONN_1 | MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG3 | CONN_1 | MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG4 | CONN_1 | MTG-4-40 | No supported OOMP component family could be inferred. |
| P1 | BNC | LandBoards_Conns:BNC-RT | No supported OOMP component family could be inferred. |
| P2 | BNC | LandBoards_Conns:BNC-RT | No supported OOMP component family could be inferred. |
| P3 | CONN_2 | LandBoards_Conns:TB2-5MM | No supported OOMP component family could be inferred. |
| PB1 | SMA | Connector_Coaxial:SMA_Samtec_SMA-J-P-H-ST-EM1_EdgeMount | No supported OOMP component family could be inferred. |
| PB2 | SMA | Connector_Coaxial:SMA_Samtec_SMA-J-P-H-ST-EM1_EdgeMount | No supported OOMP component family could be inferred. |
| Q1 | 2N3904 | Package_TO_SOT_THT:TO-92_HandSolder | Component family was inferred, but package size was not. |
| T1 | FT37-43 | Transformer_THT:Transformer_Toroid_Horizontal_D9.0mm_Amidon-T30 | No supported OOMP component family could be inferred. |
| T2 | FT37-43 | Transformer_THT:Transformer_Toroid_Horizontal_D9.0mm_Amidon-T30 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)

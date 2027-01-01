# Audio Cards/AudioAmp380/AudioAmp380

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_audio_amp380_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_audio_amp380_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 23 eligible references (13.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R2 | 1 | [`electronic_resistor_quarter_watt_through_hole_10_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_quarter_watt_through_hole_10000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100nF | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 10uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C3 | 100nF | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C4 | 470uF | Capacitor_THT:CP_Radial_D10.0mm_P5.00mm | Component family was inferred, but package size was not. |
| C5 | 100nF | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C6 | 10uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C7 | 0.47uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C8 | 100nF | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C9 | 100uF | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| J1 | RCA-JACK | LandBoards_Conns:RCA | No supported OOMP component family could be inferred. |
| J2 | RCA-JACK | LandBoards_Conns:RCA | No supported OOMP component family could be inferred. |
| J3 | DCJ0202 | LandBoards_Conns:DCJ-NEW-Slotted | No supported OOMP component family could be inferred. |
| MTG4 | MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| R1 | 51 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 2.7 | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The exact normalized component is not present in the OOMP parts directory. |
| RV1 | CONN_01X05/10K | Pin_Headers:Pin_Header_Angled_1x05_Pitch2.54mm | Component family was inferred, but package size was not. |
| RV2 | 500 | Potentiometer_THT:Potentiometer_Bourns_3299W_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| TESTED1 | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U1 | NE5534 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| U2 | LM380N | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)

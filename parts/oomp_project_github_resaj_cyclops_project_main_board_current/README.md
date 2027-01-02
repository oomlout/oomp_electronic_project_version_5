# hw/Kicad/Main_board_V2/Main_board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_resaj_cyclops_project_main_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_resaj_cyclops_project_main_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 29 eligible references (31.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_quarter_watt_through_hole_220_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_quarter_watt_through_hole_10000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_quarter_watt_through_hole_82000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_82000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_quarter_watt_through_hole_120000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_120000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_quarter_watt_through_hole_1000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | Arduino_Nano_v3.x | Main_board:Arduino_Nano | No supported OOMP component family could be inferred. |
| D1 | ROJO | Main_board:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | VERDE | Main_board:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | 1N4001 | Main_board:D_A-405_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D4 | 1N4148 | Main_board:D_A-405_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| J1 | LIPO 2S | Main_board:JST_XH_B03B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J2 | MOT_IZQ | Main_board:PinHeader_1x06_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J3 | TB6612FNG_A | Main_board:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J4 | TB6612FNG_B | Main_board:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | DC-DC_5V | Main_board:PinSocket_1x04_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J6 | HC-05 | Main_board:PinSocket_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J7 | MOT_DER | Main_board:PinHeader_1x06_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J8 | DIST_IZQ | Main_board:PinHeader_1x03_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J10 | DIST_FRONT | Main_board:PinHeader_1x03_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J11 | SENSORES_LINEA | Main_board:PinSocket_1x07_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J12 | DIST_DCHA | Main_board:PinHeader_1x03_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | SW_DPDT | Main_board:SW_CuK_JS202011CQN_DPDT_Straight | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | Main_board:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW3 | SW_Push | Main_board:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| U1 | PCF8574 | Main_board:DIP-16_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Resaj/cyclops-project)

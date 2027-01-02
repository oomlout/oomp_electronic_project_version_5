# Raspberry Pi Cards/PiPicoMite01/Rev1/PiPicoMite01

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_pi_pico_mite01_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_pi_pico_mite01_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 47 eligible references (10.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | Capacitor_THT:C_Rect_L4.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 0.1uF | Capacitor_THT:C_Rect_L4.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C3 | 0.1uF | Capacitor_THT:C_Rect_L4.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C4 | 0.1uF | Capacitor_THT:C_Rect_L4.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C5 | 47nF | Capacitor_THT:C_Rect_L4.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C6 | 47nF | Capacitor_THT:C_Rect_L4.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| C7 | 47uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C8 | 47uF | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| D2 | D_Schottky | Diode_THT:D_DO-201AD_P12.70mm_Horizontal | Component family was inferred, but package size was not. |
| H1 | Header, Vert, 2x2 | Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | USB-B | Connector_USB:USB_B_Lumberg_2411_02_Horizontal | No supported OOMP component family could be inferred. |
| J6 | Header, Vert, 2x8 | Connector_PinSocket_2.54mm:PinSocket_2x08_P2.54mm_Vertical | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J7 | AudioJack3 | LandBoards_Conns:Jack_3.5mm_CUI_SJ1-3523N_Horizontal | No supported OOMP component family could be inferred. |
| J8 | PS2_DIN6 | LandBoards_Conns:Connector_Mini-DIN_Female_6Pin_2rows | No supported OOMP component family could be inferred. |
| J9 | Header, Vert, 2x10 | Connector_PinHeader_2.54mm:PinHeader_2x10_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J10 | CONN, DB15HD, BLUE (VGA) | LandBoards_Conns:DB_15F-VGA-fixed | Component family was inferred, but package size was not. |
| MTG1 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG2 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG3 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG4 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| R1 | 2.2K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R2 | 2.2K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R3 | 270 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R4 | 270 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R5 | 390 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R6 | 47 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R7 | 820 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R8 | 47 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R9 | 1K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R10 | 2.2K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R11 | 2.2K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R12 | 1K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R13 | 2.2K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R14 | 2.2K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R15 | 10K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R16 | 10K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| SD1 | Conn, SD Card | LandBoards_Conns:SD_CARD | No supported OOMP component family could be inferred. |
| TEST | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| TEST1 | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U1 | RPi-PICO | LandBoards_BoardOutlines:RasPiPico | No supported OOMP component family could be inferred. |
| U2 | MCP23017_SP | Package_DIP:DIP-28_W7.62mm | No supported OOMP component family could be inferred. |
| U3 | TXS0104 | Package_SO:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)

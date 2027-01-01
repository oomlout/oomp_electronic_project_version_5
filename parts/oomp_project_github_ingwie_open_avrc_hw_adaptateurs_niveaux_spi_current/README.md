# Adaptateurs_NiveauxSPI/Adaptateurs_NiveauxSPI

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ingwie_open_avrc_hw_adaptateurs_niveaux_spi_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ingwie_open_avrc_hw_adaptateurs_niveaux_spi_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **21 of 33 eligible references (63.6%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12 | 12 | [`electronic_capacitor_1206_100_nano_farad`](https://oom.lt/electronic_capacitor_1206_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| P1, P3, P5, P7, P9 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| P4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| P8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_1206_20000_ohm`](https://oom.lt/electronic_resistor_1206_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | RFM95W | Conv_SPI:RFM95W | Component family was inferred, but package size was not. |
| J2 | MPM_ 4en1 | Connector_PinHeader_2.00mm:PinHeader_2x05_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J4 | SMA | Conv_SPI:SMA_Amphenol_132289_EdgeMount | Component family was inferred, but package size was not. |
| P2 | NRF24L01 | Connector_PinHeader_2.54mm:PinHeader_2x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| P6 | A7105 | Conv_SPI:Pin_Header_Straight_1x09_Pitch2mm | No supported OOMP component family could be inferred. |
| P10 | SpirfMod | Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| U1 | CONV_5V/3.3V | Level_Convertissor_W10.16mm | No supported OOMP component family could be inferred. |
| U2 | CONV_5V/3.3V | Level_Convertissor_W10.16mm | No supported OOMP component family could be inferred. |
| U3 | CONV_5V/3.3V | Level_Convertissor_W10.16mm | No supported OOMP component family could be inferred. |
| U4 | CONV_5V/3.3V | Level_Convertissor_W10.16mm | No supported OOMP component family could be inferred. |
| U5 | CONV_5V/3.3V | Conv_SPI:Level_Convertissor_SMD | No supported OOMP component family could be inferred. |
| U6 | CONV_5V_3-3V_8 | Conv_SPI:Level_Convertissor_8_W10.16mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Ingwie/OpenAVRc_Hw)

# pcb/v2/v2.0.1/esp32pcb/esp32pcb

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tobozo_esp32_sidview_esp32pcb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tobozo_esp32_sidview_esp32pcb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 21 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| 1K | R1 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | No supported OOMP component family could be inferred. |
| 1MHz OSC | AEL9710A | AudioJack:AEL9710A | No supported OOMP component family could be inferred. |
| 1uf | C2 | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | No supported OOMP component family could be inferred. |
| 10uf | C3 | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | No supported OOMP component family could be inferred. |
| 75HC595 | 74HC595 | Package_DIP:DIP-16_W7.62mm_Socket | No supported OOMP component family could be inferred. |
| C1 | 10uf | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 1uf | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C3 | 10uf | Capacitor_THT:CP_Radial_D5.0mm_P2.50mm | Component family was inferred, but package size was not. |
| C4 | C(222) | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C5 | C(222) | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| DD06AJSA | U2 | project_module:DD06AJSA | Component family was inferred, but package size was not. |
| ESP32-SID v2.0.1 | LolinD32pro | project_module:D32Pro_HeadersOnly | No supported OOMP component family could be inferred. |
| IC1 | 74HC595 | Package_DIP:DIP-16_W7.62mm_Socket | No supported OOMP component family could be inferred. |
| IC2 | 74HC595 | Package_DIP:DIP-16_W7.62mm_Socket | No supported OOMP component family could be inferred. |
| J1 | Audio Out | AudioJack:3.5MM_SWITCHCRAFT_35RAPC4BHN2 | No supported OOMP component family could be inferred. |
| K1 | LolinD32pro | project_module:D32Pro_HeadersOnly | No supported OOMP component family could be inferred. |
| MOS1 | MOS6581_6582_8580SID | Package_DIP:DIP-28_W15.24mm_Socket | No supported OOMP component family could be inferred. |
| R1 | 1K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| SID | MOS6581_6582_8580SID | Package_DIP:DIP-28_W15.24mm_Socket | No supported OOMP component family could be inferred. |
| U1 | AEL9710A | AudioJack:AEL9710A | No supported OOMP component family could be inferred. |
| U2 | DD06AJSA | project_module:DD06AJSA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tobozo/ESP32-SIDView)

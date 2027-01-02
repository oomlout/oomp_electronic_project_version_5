# esp32/kicad/ESP32-adapter/ESP32-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pcbreflux_espressif_esp32_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pcbreflux_espressif_esp32_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 27 eligible references (22.2%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 82 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_1206_100_nano_farad`](https://oom.lt/electronic_capacitor_1206_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 10V | Diodes_SMD:MELF_Standard | Component family was inferred, but package size was not. |
| D2 | 10V | Diodes_SMD:MELF_Standard | Component family was inferred, but package size was not. |
| P1 | CONN_01X19 | Pin_Headers:Pin_Header_Straight_1x19 | No supported OOMP component family could be inferred. |
| P2 | CONN_01X02 | w_conn_mkds:mkds_1,5-2 | No supported OOMP component family could be inferred. |
| P3 | CONN_01X19 | Pin_Headers:Pin_Header_Straight_1x19 | No supported OOMP component family could be inferred. |
| P4 | CONN_01X16 | Pin_Headers:Pin_Header_Straight_1x16 | No supported OOMP component family could be inferred. |
| P5 | CONN_01X02 | w_conn_mkds:mkds_1,5-2 | No supported OOMP component family could be inferred. |
| P6 | CONN_01X16 | Pin_Headers:Pin_Header_Straight_1x16 | No supported OOMP component family could be inferred. |
| Q1 | AO3401 | w_smd_trans:sot23 | Component family was inferred, but package size was not. |
| Q2 | AO3401 | w_smd_trans:sot23 | Component family was inferred, but package size was not. |
| R1 | R | w_smd_resistors:r_0603 | The component value could not be normalized into an OOMP ID. |
| R3 | R | w_smd_resistors:r_0603 | The component value could not be normalized into an OOMP ID. |
| REF** | micro_bite | module:micro_bite | Component family was inferred, but package size was not. |
| SW1 | SW_PUSH | w_switch:smd_push | No supported OOMP component family could be inferred. |
| SW2 | SW_PUSH | w_switch:smd_push | No supported OOMP component family could be inferred. |
| SW3 | SW_PUSH | w_switch:smd_push | No supported OOMP component family could be inferred. |
| SW4 | SW_PUSH | w_switch:smd_push | No supported OOMP component family could be inferred. |
| U1 | AP1117 | TO_SOT_Packages_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| U2 | ES-WROOM-32 | module:ESP-WROOM-32 | No supported OOMP component family could be inferred. |
| U3 | ESP3212 | module:ESP3212 | No supported OOMP component family could be inferred. |
| U4 | AP1117 | TO_SOT_Packages_SMD:SOT-223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/pcbreflux/espressif)

# ESP32-C3-BreadBoardAdapter_v2/ESP32-C3-BreadBoardAdapter_v2/ESP32-C3-BreadBoardAdapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_bread_board_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_bread_board_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 29 eligible references (34.5%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R7 | 4 | [`electronic_resistor_1206_5100_ohm`](https://oom.lt/electronic_resistor_1206_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8 | 2 | [`electronic_resistor_1206_2200_ohm`](https://oom.lt/electronic_resistor_1206_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BRD1 | 16pins | Alexander Footprint Library:BreadBoard-PowerAdapter-ESP32C3 | No supported OOMP component family could be inferred. |
| C1 | 1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C3 | 1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C4 | 10uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C5 | 0.1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| D1 | D | Diode_SMD:D_1210_3225Metric | The component value could not be normalized into an OOMP ID. |
| D2 | D | Diode_SMD:D_1210_3225Metric | The component value could not be normalized into an OOMP ID. |
| J1 | PWR | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | USB-C_Receptacle_Data_16P_GCT-USB4085 | Alexander Footprint Library:USB-C_GCT CONN16_USB4085-GF-A | Component family was inferred, but package size was not. |
| J6 | Debug_3V3 | Alexander Footprint Library:Conn_Debug_1x02_P2.54mm | Component family was inferred, but package size was not. |
| J7 | Debug_VIN | Alexander Footprint Library:Conn_Probe | Component family was inferred, but package size was not. |
| LED1 | LED-RED-GREEN-B1552USUG20D | Alexander Footprint Library:LED_B1552_HVK-M | Component family was inferred, but package size was not. |
| LED2 | EN | Alexander Footprint Library:LED_B1552_HVK-M | Component family was inferred, but package size was not. |
| SW1 | SW_Push_SMD_6x3.5 | Alexander Footprint Library:SW_PUSH_6x3.5mm | No supported OOMP component family could be inferred. |
| SW2 | SW_Push_SMD_6x3.5 | Alexander Footprint Library:SW_PUSH_6x3.5mm | No supported OOMP component family could be inferred. |
| SW3 | SW_Push_SMD_6x3.5 | Alexander Footprint Library:SW_PUSH_6x3.5mm | No supported OOMP component family could be inferred. |
| U1 | ESP32-C3-WROOM-02-N4 | Alexander Footprint Library:ESP32-C3-WROOM-02-H4 | No supported OOMP component family could be inferred. |
| U2 | AMS1117-3V3 | Alexander Footprint Library:AMS1117 SOT-223 | No supported OOMP component family could be inferred. |
| U3 | L7805 | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)

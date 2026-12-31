# Production/prod_esp32-node-box-40x65_telemetry-002/esp32-node-board-40x65_telemetry/esp32-node-board-40x65_telemetry

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_node_board_40x65_telemetry_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_node_board_40x65_telemetry_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **5 of 50 eligible references (10.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_1206_5100_ohm`](https://oom.lt/electronic_resistor_1206_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C2 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| D1 | D | Diode_SMD:D_1210_3225Metric | The component value could not be normalized into an OOMP ID. |
| D2 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D3 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D4 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D5 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D6 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| H1 | Project_Box_Board_65x40 | Alexander Footprint Library:Board_65-40 | No supported OOMP component family could be inferred. |
| J1 | PWR | Alexander Footprint Library:PinSocket_1x02_P2.54 | Component family was inferred, but package size was not. |
| J3 | I2C | Alexander Footprint Library:Conn_I2C | Component family was inferred, but package size was not. |
| J4 | PIN-4 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J5 | ~ | Alexander Footprint Library:Conn_SPI | Component family was inferred, but package size was not. |
| J6 | Socket_LED3 | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J7 | Socket_LED4 | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J8 | Socket_LED5 | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J9 | ~ | Alexander Footprint Library:Conn_ESP32_WROOM-DevKit-38pins | Component family was inferred, but package size was not. |
| J11 | Socket_LED1 | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J12 | Socket_LED2 | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J16 | PIN-5 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J17 | PIN-6 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J18 | PIN-32 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J19 | PIN-34 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J20 | CLK | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J21 | CMD | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J22 | D0 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J23 | D1 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J24 | D2 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J25 | D3 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J26 | PIN-31 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J27 | PIN-4 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J28 | PIN-8 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J29 | PIN-9 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J30 | PIN-24 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J31 | PIN-25 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J32 | PIN-26 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J33 | PIN-27 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J34 | PIN-28 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J35 | PIN-29 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J36 | PIN-30 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| J37 | PIN-7 | Alexander Footprint Library:TestPoint_D2.5mm | Component family was inferred, but package size was not. |
| SW1 | SW_SPDT | Alexander Footprint Library:SW_Slide-03_7.3x2.5x2.5_P2.54mm | No supported OOMP component family could be inferred. |
| TP1 | GND | Alexander Footprint Library:TestPoint_D2.5mm | No supported OOMP component family could be inferred. |
| TP2 | 5V | Alexander Footprint Library:TestPoint_D2.5mm | No supported OOMP component family could be inferred. |
| U1 | AMS1117-5.0 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)

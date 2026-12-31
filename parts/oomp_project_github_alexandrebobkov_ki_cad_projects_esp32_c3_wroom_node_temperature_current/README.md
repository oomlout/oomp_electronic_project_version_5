# ESP32-C3-WROOM-Node-Temperature/ESP32-C3-WROOM-Node-Temperature

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_wroom_node_temperature_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_wroom_node_temperature_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 26 eligible references (11.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| Q1 | 1 | [`electronic_transistor_sot_23_bipolar_npn`](https://oom.lt/electronic_transistor_sot_23_bipolar_npn) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C2 | 1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C3 | 1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C4 | 10uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C6 | 10uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| D1 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D2 | D | Diode_SMD:D_1210_3225Metric | The component value could not be normalized into an OOMP ID. |
| H1 | Project_Box_Board_65x40 | Alexander Footprint Library:Board_65-40 | No supported OOMP component family could be inferred. |
| J1 | PWR | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Conn_01x02_Socket | Alexander Footprint Library:Conn_Terminal_5mm | Component family was inferred, but package size was not. |
| J3 | Conn_01x02_Socket | Alexander Footprint Library:Conn_Terminal_5mm | Component family was inferred, but package size was not. |
| J4 | I2C | Alexander Footprint Library:Conn_I2C | Component family was inferred, but package size was not. |
| K1 | Relay_DPDT_HK19F_HUI | Alexander Footprint Library:Relay_DPDT_HK19F_HUI | No supported OOMP component family could be inferred. |
| R2 | R_Photo | Package_TO_SOT_THT:TO-46-2_Pin2Center | Component family was inferred, but package size was not. |
| R3 | R | Resistor_SMD:R_1206_3216Metric_Pad1.30x1.75mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| SW1 | SW_SPDT | Alexander Footprint Library:SW_Slide-03_7.3x2.5x2.5_P2.54mm | No supported OOMP component family could be inferred. |
| TP2 | GND | TestPoint:TestPoint_Pad_D1.5mm | No supported OOMP component family could be inferred. |
| TP3 | 3V3 | TestPoint:TestPoint_Pad_D1.5mm | No supported OOMP component family could be inferred. |
| TP4 | 5V | TestPoint:TestPoint_Pad_D1.5mm | No supported OOMP component family could be inferred. |
| U2 | AMS1117-3V3 | Alexander Footprint Library:AMS1117 SOT-223 | No supported OOMP component family could be inferred. |
| U3 | ~ | Alexander Footprint Library:BME280_BMP280_I2C | No supported OOMP component family could be inferred. |
| U4 | L7805 | Alexander Footprint Library:LD1117 | No supported OOMP component family could be inferred. |
| U5 | ESP32-C3 SuperMini | Alexander Footprint Library:ESP32-C3_SuperMini | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)

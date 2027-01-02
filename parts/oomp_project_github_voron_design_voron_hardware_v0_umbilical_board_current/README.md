# V0-Umbilical/Kicad/Frame_PCB/V0-UmbilicalBoard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_voron_design_voron_hardware_v0_umbilical_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_voron_design_voron_hardware_v0_umbilical_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 16 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C | Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C2 | C | Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C3 | C | Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | Conn_02x08_Odd_Even | Connector_Molex:Molex_Micro-Fit_3.0_43045-1412_2x07_P3.00mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Motor | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Hotend Fan | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J4 | Part Cooling Fan | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J5 | Heater | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal | Component family was inferred, but package size was not. |
| J6 | Thermistor | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J7 | X-Endstop | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J8 | Chamber Thermistor | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J9 | Neopixel (from controller) | Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J10 | Neopixel Strip 1 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J11 | Neopixel Strip 1 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J12 | Neopixel Out | Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| TH1 | Thermistor | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/VoronDesign/Voron-Hardware)

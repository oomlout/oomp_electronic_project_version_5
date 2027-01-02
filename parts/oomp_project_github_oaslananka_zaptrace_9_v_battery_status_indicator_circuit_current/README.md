# benchmarks/external/jkc-9v-battery-indicator/source/9V Battery Status Indicator Circuit

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_oaslananka_zaptrace_9_v_battery_status_indicator_circuit_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_oaslananka_zaptrace_9_v_battery_status_indicator_circuit_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 12 eligible references (41.7%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 2 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R4, R5 | 3 | [`electronic_resistor_quarter_watt_through_hole_47000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_quarter_watt_through_hole_330_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | Green_LED | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| D2 | Red_LED | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| D3 | 6.2V | Diode_THT:D_A-405_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| J1 | input | Connector_PinSocket_2.54mm:PinSocket_1x01_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | input | Connector_PinSocket_2.54mm:PinSocket_1x01_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| Q1 | BC547 | Package_TO_SOT_THT:TO-92_Inline | Component family was inferred, but package size was not. |
| Q2 | BC547 | Package_TO_SOT_THT:TO-92_Inline | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/oaslananka/zaptrace)

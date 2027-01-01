# pkg/cluster/machines/jbod/boards/management/latest/management

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_management_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_management_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **39 of 50 eligible references (78.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C6, C7, C8 | 6 | [`electronic_capacitor_0805_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0805_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J7, J8, J9, J10, J11 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J13 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_60_volt_2n7002`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_60_volt_2n7002) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| R1, R2, R4, R5 | 4 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R7, R8, R9, R11, R13, R16, R18, R19 | 10 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R12 | 2 | [`electronic_resistor_0805_47000_ohm`](https://oom.lt/electronic_resistor_0805_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15 | 2 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17, R20, R21 | 3 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | PSU_L | molex_microfit_2x2:CONN_SD-43045-008_04_MOL | Component family was inferred, but package size was not. |
| J3 | SAS_L | Connector_JST:JST_XH_S2B-XH-A_1x02_P2.50mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | SAS_R | Connector_JST:JST_XH_S2B-XH-A_1x02_P2.50mm_Horizontal | Component family was inferred, but package size was not. |
| J5 | LED | Connector_JST:JST_PH_S3B-PH-K_1x03_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| J6 | PSU_R | molex_microfit_2x2:CONN_SD-43045-008_04_MOL | Component family was inferred, but package size was not. |
| J12 | I2C | Connector_JST:JST_PH_S4B-PH-K_1x04_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| Q3 | DMG2301L | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | DMG2301L | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | SN74AHCT125DR | SN74AHCT125DR:SOIC127P600X175-14N | No supported OOMP component family could be inferred. |
| U2 | NRF52840_ITSY_BITSY | Components:NRF52840_ITSY_BITSY | No supported OOMP component family could be inferred. |
| U3 | AGQ20012 | AGQ20012:RELAY_AGQ_PAN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/dennisss/dacha)

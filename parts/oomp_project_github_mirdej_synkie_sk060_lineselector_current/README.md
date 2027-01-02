# kicad/sk060-lineselector/sk060-lineselector

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk060_lineselector_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk060_lineselector_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 23 eligible references (47.8%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C11, C13, C15 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J16 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0805_750_ohm`](https://oom.lt/electronic_resistor_0805_750_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R35 | 1 | [`electronic_resistor_0805_75_ohm`](https://oom.lt/electronic_resistor_0805_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R37 | 1 | [`electronic_resistor_0805_680000_ohm`](https://oom.lt/electronic_resistor_0805_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CP | synkie_footprints:CP_EIA-3528-21_Kemet-B_Pad1.50x2.35mm_HandSolder | Component family was inferred, but package size was not. |
| FB1 | Ferrite_Bead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | Supply | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Out1 | synkie_footprints:Molex_KK-254_AE-6410-02A_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Out2 | synkie_footprints:Molex_KK-254_AE-6410-02A_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J12 | Conn_Coaxial | Connector_Coaxial:BNC_TEConnectivity_1478204_Vertical | Component family was inferred, but package size was not. |
| J14 | Conn_Coaxial | Connector_Coaxial:BNC_TEConnectivity_1478204_Vertical | Component family was inferred, but package size was not. |
| U1 | ATtiny861-20SU | Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | i2c-display128x32 | synkie_footprints:Bangood-OLED-128x32 | Component family was inferred, but package size was not. |
| U3 | AnymaISP | synkie_footprints:PinHeader_1x06_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U4 | ROTARY_ENCODER | tinkerforge-footprints:ROTARY_ENCODER | No supported OOMP component family could be inferred. |
| U11 | LM1881 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)

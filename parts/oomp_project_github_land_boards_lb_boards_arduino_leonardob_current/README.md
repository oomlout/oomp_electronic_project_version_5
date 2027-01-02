# Arduino Cards/GVS-32U4/Reference Designs/Arduino_Leonardo-REV3b

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_arduino_leonardob_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_arduino_leonardob_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 48 eligible references (43.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C6, C9, C13, C22 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C7, C11, C14 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0, RX0, TX0 | 3 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ON0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | 10u | SMC_B | Component family was inferred, but package size was not. |
| C10 | 10u | SMC_B | Component family was inferred, but package size was not. |
| C12 | 10u | SMC_B | Component family was inferred, but package size was not. |
| D1 | M7 | SMB | Component family was inferred, but package size was not. |
| D2 | CD1206-S01575 | MINIMELF | The component value could not be normalized into an OOMP ID. |
| EXTPOWER0 | POWERSUPPLY_DC21MMX | POWERSUPPLY_DC-21MM | No supported OOMP component family could be inferred. |
| F1 | MF-MSMF050-2 500mA | L1812 | No supported OOMP component family could be inferred. |
| IC1 | NCP1117ST50T3G | SOT223 | No supported OOMP component family could be inferred. |
| IC2 | LMV358IDGKR | MSOP08 | No supported OOMP component family could be inferred. |
| ICSP0 | ICSP | 2X03 | No supported OOMP component family could be inferred. |
| J1 | USB MICRO | CON2_USB_MICRO_B_AT | No supported OOMP component family could be inferred. |
| L1 | MH2029-300Y | 0805 | No supported OOMP component family could be inferred. |
| L2 | MH2029-300Y | 0805 | No supported OOMP component family could be inferred. |
| ORIGIN0 | TP_SP | TP-SP | No supported OOMP component family could be inferred. |
| R2 | NM | R0402 | The component value could not be normalized into an OOMP ID. |
| R3 | NM | R0402 | The component value could not be normalized into an OOMP ID. |
| RESET0 | TS42 | TS42 | PCB pad count or mounting type conflicts with the inferred part. |
| RN1 | 10K | CAY16 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | 1K | CAY16 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN3 | 22R | CAY16 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| T1 | FDN340P | SOT-23 | No supported OOMP component family could be inferred. |
| U1 | ATMEGA32U4-XUMU | QFN44ML7X7 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA32U4-XUAU | TQFP44-PAD | No supported OOMP component family could be inferred. |
| U3 | LP2985-33DBVR | SOT23-DBV | No supported OOMP component family could be inferred. |
| Y1 | 16MHz KX-7 | CRYSTAL-3.2-2.5 | Component family was inferred, but package size was not. |
| Z1 | CG0603MLC-05E | CT_CN0603 | No supported OOMP component family could be inferred. |
| Z2 | CG0603MLC-05E | CT_CN0603 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)

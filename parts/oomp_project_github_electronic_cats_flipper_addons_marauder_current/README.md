# MARAUDER/Marauder

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_flipper_addons_marauder_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_flipper_addons_marauder_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 28 eligible references (64.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C14 | 3 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C15 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_470_pico_farad`](https://oom.lt/electronic_capacitor_0603_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R7 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_150_ohm`](https://oom.lt/electronic_resistor_0603_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AE1 | Antenna_Shield | Connector_Coaxial:U.FL_Molex_MCRF_73412-0110_Vertical | No supported OOMP component family could be inferred. |
| L2 | 6.8nH | Inductor_SMD:L_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| P1 | USB_C_Plug_USB2.0 | Marauder:C393939 | Component family was inferred, but package size was not. |
| Q1 | DMP2004TK-7 | Package_TO_SOT_SMD:SOT-523 | Component family was inferred, but package size was not. |
| Q2 | DMP2004TK-7 | Package_TO_SOT_SMD:SOT-523 | Component family was inferred, but package size was not. |
| SW1 | RESET | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW2 | GPIO | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| U1 | ESP32-C5-WROOM-1-N4 | Marauder:XCVR_ESP32-C5-WROOM-1U-N8R8 | No supported OOMP component family could be inferred. |
| U4 | LNA | Marauder:AT2659S-LSA | No supported OOMP component family could be inferred. |
| U5 | GPS | Marauder:GPSM-SMD_ATGM336H | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/flipper-addons)

# pkg/vision/mocap/boards/radio/r1/latest

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_radio_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_radio_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 51 eligible references (68.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 75 other references. The PCB contains 56 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C10, C11, C28 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C12, C13, C16, C25, C26, C27 | 7 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C6, C7, C9, C14, C17, C18, C19, C20, C21, C22, C23, C24 | 15 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C15 | 1 | [`electronic_capacitor_0603_470_pico_farad`](https://oom.lt/electronic_capacitor_0603_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_2_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R9, R10 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_02x03_Odd_Even | Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J10 | USB_C_Receptacle_USB2.0_16P | Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| L1 | 220 ohm | Inductor_SMD:L_0603_1608Metric | No supported OOMP component family could be inferred. |
| L2 | 220 ohm | Inductor_SMD:L_0603_1608Metric | No supported OOMP component family could be inferred. |
| L3 | 2.2u | Inductor_SMD:L_Taiyo-Yuden_NR-24xx | No supported OOMP component family could be inferred. |
| L4 | 220 ohm | Inductor_SMD:L_0603_1608Metric | No supported OOMP component family could be inferred. |
| L5 | 220 ohm | Inductor_SMD:L_0603_1608Metric | No supported OOMP component family could be inferred. |
| R1 | 12.1K 1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | BMD-345-A-R | BMD_345_A_R:XCVR_BMD-345-A-R | No supported OOMP component family could be inferred. |
| U2 | AG9903-LPB | AG9905-LPB:AG9900LPB_SLV | No supported OOMP component family could be inferred. |
| U3 | LAN9250/ML | LAN9250_ML:QFN64_ML_MCH | No supported OOMP component family could be inferred. |
| U4 | LM3671-3.3 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U6 | TPD4EUSB30 | Package_SON:USON-10_2.5x1.0mm_P0.5mm | No supported OOMP component family could be inferred. |
| U7 | MagJack-A70-112-331N126 | CM5IO:TRJG0926HENL | No supported OOMP component family could be inferred. |
| U8 | TPD4EUSB30 | Package_SON:USON-10_2.5x1.0mm_P0.5mm | No supported OOMP component family could be inferred. |
| Y1 | 25MHz TCXO | ASTX_H11_24_000MHZ_T:XTAL_ASTX-H11-24.000MHZ-T | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/dennisss/dacha)

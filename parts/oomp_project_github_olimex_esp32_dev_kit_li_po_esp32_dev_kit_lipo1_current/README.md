# HARDWARE/ESP32-DevKit-LiPo-Rev.A1/ESP32-DevKit-Lipo_Rev_A1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_esp32_dev_kit_li_po_esp32_dev_kit_lipo1_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_esp32_dev_kit_li_po_esp32_dev_kit_lipo1_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 42 eligible references (50.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7 | 3 | [`electronic_capacitor_0805_47_micro_farad`](https://oom.lt/electronic_capacitor_0805_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_27_pico_farad`](https://oom.lt/electronic_capacitor_0603_27_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CHARGING1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWRLED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R10 | 3 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9, R13 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_4990_ohm`](https://oom.lt/electronic_resistor_0603_4990_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_1100_ohm`](https://oom.lt/electronic_resistor_0603_1100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | DW02S | OLIMEX_Connectors-FP:LIPO_BAT-CON2DW02R | No supported OOMP component family could be inferred. |
| D1 | 1N5822/SS34/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D2 | 1N5822/SS34/SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D_Com1 | TESTPAD | OLIMEX_Other-FP:TESTPAD_40-ROUND | Component family was inferred, but package size was not. |
| EXT1 | HN1x19 | OLIMEX_Connectors-FP:HN1x19 | No supported OOMP component family could be inferred. |
| EXT2 | HN1x19 | OLIMEX_Connectors-FP:HN1x19 | No supported OOMP component family could be inferred. |
| FET1 | WPM2015-3/TR | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| GND1 | TESTPAD | OLIMEX_Other-FP:TESTPAD_40-ROUND | No supported OOMP component family could be inferred. |
| L1 | 2.2uH/1.5A/DCR<0.1R/CD32 | OLIMEX_RLC-FP:CD32 | No supported OOMP component family could be inferred. |
| Q1 | Q12MHz/20pF/10ppm/4P/3.2x2.5mm | OLIMEX_Crystal-FP:TSX-3.2x2.5mm_GND(3) | Component family was inferred, but package size was not. |
| Q2 | BC817-40(SOT23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| Q3 | BC817-40(SOT23) | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| R5 | NA/R0603 | OLIMEX_RLC-FP:R_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R14 | NA/R0603 | OLIMEX_RLC-FP:R_0603_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| RST1 | IT-1185AU2-160G-G-TR | OLIMEX_Buttons-FP:IT1185AU2_V2 | Component family was inferred, but package size was not. |
| U1 | BL4054B-42TPRN(SOT23-5) | OLIMEX_IC-FP:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | CH340T(SSOP20W) | OLIMEX_IC-FP:SSOP-20W | No supported OOMP component family could be inferred. |
| U3 | SY8089AAAC(SOT23-5) | OLIMEX_Regulators-FP:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | BAT54C(SOT23-3) | OLIMEX_Diodes-FP:SOT23-3 | No supported OOMP component family could be inferred. |
| U5 | ESP-WROOM-32 | OLIMEX_Cases-FP:ESP-WROOM-32_MODULE | No supported OOMP component family could be inferred. |
| USB-UART1 | MISB-SWMM-5B-LF(USB_MICRO) | OLIMEX_Connectors-FP:USB-MICRO_MISB-SWMM-5B_LF | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/ESP32-DevKit-LiPo)

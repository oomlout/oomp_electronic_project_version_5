# hardware/badge-hackgdl-2025

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_badge_hackgdl_2025_badge_hackgdl_2025_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_badge_hackgdl_2025_badge_hackgdl_2025_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **32 of 55 eligible references (58.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C13, C14, C16 | 7 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C11, C12 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8, C9, C10, C15, C17, C18, C19, C20 | 10 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C21 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R8, R9, R10, R11 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BZ1 | Buzzer | Footprints:Buzzer4x4 | No supported OOMP component family could be inferred. |
| D1 | MBR120 | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| D2 | WS2812B | LED_SMD:LED_WS2812B-Mini_PLCC4_3.5x3.5mm | Component family was inferred, but package size was not. |
| D3 | WS2812B | LED_SMD:LED_WS2812B-Mini_PLCC4_3.5x3.5mm | Component family was inferred, but package size was not. |
| D4 | WS2812B | LED_SMD:LED_WS2812B-Mini_PLCC4_3.5x3.5mm | Component family was inferred, but package size was not. |
| D5 | MBR120 | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| DS1 | OLED-128O064D | Footprints:ssd1306_oled_conn_through_the_oled | Component family was inferred, but package size was not. |
| F1 | 1A | Fuse:Fuse_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | ADDON | Connector_PinSocket_2.54mm:PinSocket_2x03_P2.54mm_Vertical_SMD | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J2 | Battery | Footprints:BAT-TH_BH-AAA-A1AJ024 | No supported OOMP component family could be inferred. |
| P1 | USB_C_Plug_USB2.0 | Footprints:C393939 | Component family was inferred, but package size was not. |
| Q1 | DMG3415U-7 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Ref** | Val** | Footprints:badge-hackgdl-2025-Edge_Cuts | No supported OOMP component family could be inferred. |
| SW1 | ON | Footprints:JS102011SAQN | No supported OOMP component family could be inferred. |
| SW2 | RESET | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW3 | BOOT | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW4 | RIGHT | Footprints:Button_6.6x6.5 | No supported OOMP component family could be inferred. |
| SW5 | BACK | Footprints:Button_6.6x6.5 | No supported OOMP component family could be inferred. |
| SW6 | LEFT | Footprints:Button_6.6x6.5 | No supported OOMP component family could be inferred. |
| SW7 | MIDDLE | Footprints:Button_6.6x6.5 | No supported OOMP component family could be inferred. |
| U1 | XC6220B331MR-G | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | ESP32-S3-WROOM-1-N4 | PCM_Espressif:ESP32-S3-WROOM-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/badge-hackgdl-2025)

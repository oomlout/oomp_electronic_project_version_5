# hardware/Badge-Bsides-Sandiego-2026

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_badge_bsides_sandiego_2026_badge_bsides_sandiego_2026_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_badge_bsides_sandiego_2026_badge_bsides_sandiego_2026_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 40 eligible references (52.5%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 53 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C11, C12, C13, C14 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C9, C37 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R10 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| D2 | WS2812B | Footprints:0807-XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D7 | WS2812B | Footprints:0807-XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| F1 | 0.75A | Fuse:Fuse_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | Battery | Footprints:BAT-TH_BH-AAA-A1AJ024 | No supported OOMP component family could be inferred. |
| J2 | Add_On | Connector_PinSocket_2.54mm:PinSocket_2x03_P2.54mm_Vertical | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J3 | OLED | Footprints:LCD_OLED_128X64_1.3_I2C | Component family was inferred, but package size was not. |
| P1 | USB_C_Plug_USB2.0 | Footprints:C393939 | Component family was inferred, but package size was not. |
| Q1 | DMG3415U-7 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| SW1 | ON | Footprints:MSK12C02 | No supported OOMP component family could be inferred. |
| SW2 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW3 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW4 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW5 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW6 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW7 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| U1 | ESP32-C6-WROOM-1U-N4 | Footprints:ESP32C6WROOM1N4 | No supported OOMP component family could be inferred. |
| U2 | XC6220B331MR-G | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U10 | LIS2DH | Package_LGA:LGA-14_2x2mm_P0.35mm_LayoutBorder3x4y | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/badge-bsides-sandiego-2026)

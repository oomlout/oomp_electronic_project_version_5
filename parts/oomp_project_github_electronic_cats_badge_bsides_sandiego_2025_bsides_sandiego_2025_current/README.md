# hardware/Bsides_sandiego_2025

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_badge_bsides_sandiego_2025_bsides_sandiego_2025_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_badge_bsides_sandiego_2025_bsides_sandiego_2025_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 34 eligible references (50.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0201`](https://oom.lt/electronic_led_0201) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0402_blue`](https://oom.lt/electronic_led_0402_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7, R8 | 8 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | Battery_Cell | Battery:BatteryHolder_Keystone_2466_1xAAA | No supported OOMP component family could be inferred. |
| BT2 | Battery_Cell | Battery:BatteryHolder_Keystone_2466_1xAAA | No supported OOMP component family could be inferred. |
| D4 | LED_Small | Footprints:LED_S | Component family was inferred, but package size was not. |
| D5 | LED_Small | Footprints:LED_S | Component family was inferred, but package size was not. |
| D6 | R_LED | Footprints:LYT77K-K2M1 | Component family was inferred, but package size was not. |
| D7 | R_LED | Footprints:LYT77K-K2M1 | Component family was inferred, but package size was not. |
| D8 | LED_Small | Footprints:Led_S_S | Component family was inferred, but package size was not. |
| J1 | Conn_02x03_Odd_Even | Connector_PinHeader_2.54mm:PinHeader_2x03_P2.54mm_Vertical_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J2 | OLED | Footprints:Display OLED 128 x32 | Component family was inferred, but package size was not. |
| Ref** | Val** | Library:BAGDE BSIDES SAN DIEGO 25_30-10-24 | No supported OOMP component family could be inferred. |
| SW1 | RESET | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW2 | SW_SPDT | Footprints:MSK12C02 | No supported OOMP component family could be inferred. |
| SW3 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW4 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW5 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| SW6 | ~ | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| U1 | CH32V003FxPx | Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/badge-bsides-sandiego-2025)

# user_interface/user_interface

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_twisted_fields_rp2040_motor_controller_user_interface_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_twisted_fields_rp2040_motor_controller_user_interface_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 42 eligible references (40.5%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5, C9 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C10 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| D2 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| D3 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| D4 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| D5 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| D6 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| D7 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| D8 | WS2812B | RP2040_minimal:LED_WS2812_3528_3.5x2.8mm_P1.5mm | Component family was inferred, but package size was not. |
| H1 | MountingHole | RP2040_minimal:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| H2 | MountingHole | RP2040_minimal:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| H3 | MountingHole | RP2040_minimal:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| H4 | MountingHole | RP2040_minimal:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| J1 | AUX Encoder | parts:CONN-TH_5P-P2.54_HCTL_HC-2510-5AW | Component family was inferred, but package size was not. |
| J2 | I2C OLED | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | SW_SPST | Button_Switch_SMD:SW_SPST_B3S-1000 | No supported OOMP component family could be inferred. |
| SW2 | SW_SPST | Button_Switch_SMD:SW_SPST_B3S-1000 | No supported OOMP component family could be inferred. |
| SW3 | SW_SPST | Button_Switch_SMD:SW_SPST_B3S-1000 | No supported OOMP component family could be inferred. |
| SW4 | SW_SPST | Button_Switch_SMD:SW_SPST_B3S-1000 | No supported OOMP component family could be inferred. |
| SW5 | SW_SPST | Button_Switch_SMD:SW_SPST_B3S-1000 | No supported OOMP component family could be inferred. |
| SW6 | SW_SPDT | parts:CS12ANW03 | No supported OOMP component family could be inferred. |
| SW7 | SW_SPDT | parts:CS12ANW03 | No supported OOMP component family could be inferred. |
| SW8 | SW_SPDT | parts:CS12ANW03 | No supported OOMP component family could be inferred. |
| U3 | PCA9557PW | Package_SO:TSSOP-16_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U4 | TXS0101DCKR | Package_TO_SOT_SMD:SOT-363_SC-70-6 | No supported OOMP component family could be inferred. |
| U5 | TLV1117LV33DCYR | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Twisted-Fields/rp2040-motor-controller)

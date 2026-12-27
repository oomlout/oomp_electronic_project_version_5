# Hardware/makey_makey

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ma_key_ma_key_makey_makey_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

OOMP matched **39 of 68 eligible references (57.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 73 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C8 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP5, JP6, JP7, JP8, JP10, JP11, LEFT0, SPACE0, UP0 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1, LED2, LED3, LED4, LED5, LED6 | 6 | [`electronic_led_1206_bottom_green`](https://oom.lt/electronic_led_1206_bottom_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| LED7, LED10, LED11 | 3 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED8, LED9 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16, R19, R23 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17, R18, R20, R21, R22 | 5 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CLICK0 | M01ALLIGATOR-3MM | 1X01_ALLIGATOR_3MM | Component family was inferred, but package size was not. |
| DOWN0 | M01ALLIGATOR-3MM | 1X01_ALLIGATOR_3MM | Component family was inferred, but package size was not. |
| F1 | 500mA | PTC-1206-WIDE | No supported OOMP component family could be inferred. |
| JP3 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP12 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP13 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP14 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| R4 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R14 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R24 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R25 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R26 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R27 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R28 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R29 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| RIGHT0 | M01ALLIGATOR-3MM | 1X01_ALLIGATOR_3MM | Component family was inferred, but package size was not. |
| U1 | ATMEGA32U4TQFP | TQFP44 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MaKeyMaKey)


<!-- catalogue-blocks:start -->
## Functional blocks

The alligator sites serve individual inputs and earth returns. JP3 commons six lands to GND. U1 uses a USB pair through R1 and R2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

62 blocks · 222 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP12](oomp_normalized/presentation/functional_blocks.html#B49) | Input contacts | A0 to A5 reach U1. Check high resistance branches and electrode conditions. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B50) | Input contacts | D0 to D5 reach U1. Check shared high resistance bias paths. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B51) | Auxiliary row | D14 to D16, RESET, VCC and GND. Check pin order before programming. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B52) | Earth contacts | All six pads share GND with the clip returns. |
<!-- catalogue-blocks:end -->

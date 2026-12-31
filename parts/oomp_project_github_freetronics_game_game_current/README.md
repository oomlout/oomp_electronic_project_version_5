# GAME

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_game_game_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_game_game_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 33 eligible references (48.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J4, SL1, SL4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, SL2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, SL3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SL5, SL6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_17_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_17_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J5 | ICSP | 2X03PTH | No supported OOMP component family could be inferred. |
| J6 | M05X2PTH | AVR_ICSP | No supported OOMP component family could be inferred. |
| JOY1 | JOYSTICKPTH | JOYSTICK | No supported OOMP component family could be inferred. |
| PIEZO1 | BUZZERSMD12X12 | BUZZER-12X12-SMT | No supported OOMP component family could be inferred. |
| PIEZO2 | PIEZO12MM | PIEZO12MM | No supported OOMP component family could be inferred. |
| R5 | 620R | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | RIGHT | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | UP | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S3 | DOWN | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S4 | LEFT | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S5 | RIGHT | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S6 | UP | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S7 | DOWN | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S8 | LEFT | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S9 | TAC_SWITCH_2PIN | TACTILE_SWITCH_SMD_2PIN_TINY | No supported OOMP component family could be inferred. |
| SJ1 | SJCN | SJC | No supported OOMP component family could be inferred. |
| SJ2 | SJCN | SJC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/GAME)


<!-- square:start -->
## Inside the board

[board_pattern_input_gamepad](../board_pattern_input_gamepad/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Stacking headers](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | J1, J2, J3, J4, J5, SL1, SL2, SL3, SL4, SL5, SL6, S9, LED1, R1 |
| [Joystick port](oomp_normalized/presentation/modules/B2.svg) | [functional_block_input_joystick](../functional_block_input_joystick/README.md) | JOY1, SJ2, R2 |
| [Directional controls](oomp_normalized/presentation/modules/B3.svg) | [functional_block_input_button](../functional_block_input_button/README.md) | S1, S2, S3, S4, S5, S6, S7, S8, R3, R4, R5, R6 |
| [Piezo output](oomp_normalized/presentation/modules/B4.svg) | [functional_block_audio_buzzer](../functional_block_audio_buzzer/README.md) | PIEZO1, PIEZO2, SJ1 |
| [Accessory connector](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_spi](../functional_block_connector_spi/README.md) | J6 |

[Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [AVR ISP](oomp_normalized/presentation/classifications/connector_standard_programming_avr_isp.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [In-system programming](oomp_normalized/presentation/classifications/interface_programming_isp.svg)

[Source at b727304d0f](https://github.com/freetronics/GAME/tree/b727304d0f98fd40dc80128690dd8c54c5b77a6a) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_game_game_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 16 placements, 0 missing models and 0 placements to review. 17 footprints remain unmatched.

Original design from [freetronics/GAME](https://github.com/freetronics/GAME). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_game_game_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_game_game_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_game_game_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_game_game_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The shield combines analogue joystick and directional inputs with piezo output and a serial accessory port.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 178 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check jumper states and alternative control positions. The ladder voltage thresholds depend on the selected reference.
<!-- catalogue-blocks:end -->

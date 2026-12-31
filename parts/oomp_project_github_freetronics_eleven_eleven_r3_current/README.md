# ElevenR3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_eleven_eleven_r3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_eleven_eleven_r3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 58 eligible references (60.3%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 67 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C12, C13 | 4 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C8, C9, C10, C11, C14 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R8, R9, R11 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R7, R10 | 6 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R12 | 2 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 47uF 25V | PANASONIC_D | Component family was inferred, but package size was not. |
| C5 | 47uF 25V | PANASONIC_D | Component family was inferred, but package size was not. |
| D1 | 1N4004 SMB | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | 500mA PTC 1812 | L1812 | No supported OOMP component family could be inferred. |
| IC1 | ATMEGA328P | DIL28-3 | No supported OOMP component family could be inferred. |
| IC2 | ATMEGA16U2-MU | ATMEL_QFN32 | No supported OOMP component family could be inferred. |
| IC3 | MC33269DT-5.0 | DPACK | No supported OOMP component family could be inferred. |
| IC4 | LM358D | SO08 | No supported OOMP component family could be inferred. |
| IC5 | LP2985-33DBVR | TEXAS_SOT23-DBV | No supported OOMP component family could be inferred. |
| J5 | DC_2_1MM | POWER_JACK_SLOTS | No supported OOMP component family could be inferred. |
| L1 | 0805 INDUCTOR | 0805-LARGE | No supported OOMP component family could be inferred. |
| P1 | USB-6P-SMT | USB-MICROB-MB05PMXX | No supported OOMP component family could be inferred. |
| P2 | ICSP:MAIN | 2X03PTH | No supported OOMP component family could be inferred. |
| P3 | ICSP:USB | 2X03PTH | No supported OOMP component family could be inferred. |
| P5V0 | M01SMD | LUXEON-PAD | No supported OOMP component family could be inferred. |
| PGND0 | M01SMD | LUXEON-PAD | No supported OOMP component family could be inferred. |
| Q1 | FDN340P | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 2N7002 | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE_SMD-6MM | No supported OOMP component family could be inferred. |
| X1 | 16MHz | HC49U-V | No supported OOMP component family could be inferred. |
| X2 | 16MHz | HC49U-V | No supported OOMP component family could be inferred. |
| Z1 | PGB1010603 | TVS0603 | No supported OOMP component family could be inferred. |
| Z2 | PGB1010603 | TVS0603 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/Eleven)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_avr](../board_pattern_mcu_avr/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Main ATmega328P](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_avr](../functional_block_controller_avr/README.md) | IC1, S1, X1, C2, C3, C4, R1, C8, C9, R6, SJ1, C10 |
| [USB ATmega16U2](oomp_normalized/presentation/modules/B2.svg) | [functional_block_communication_usb_uart](../functional_block_communication_usb_uart/README.md) | IC2, R4, R5, R11, X2, R12, R13, C12, C13, C14, C6, SJ3 |
| [USB input](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_usb](../functional_block_connector_usb/README.md) | P1, F1, R14, R15, SJ2, Z1, Z2, L1 |
| [External supply](oomp_normalized/presentation/modules/B4.svg) | [functional_block_power_supply_linear_regulator](../functional_block_power_supply_linear_regulator/README.md) | J5, D1, IC3, C1, C5, IC5, C7, P5V0, PGND0 |
| [Source selection](oomp_normalized/presentation/modules/B5.svg) | [functional_block_power_supply_switch](../functional_block_power_supply_switch/README.md) | IC4, R8, R9, C11, Q1 |
| [Shield headers](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | J1, J2, J3, J4 |
| [AVR programming](oomp_normalized/presentation/modules/B7.svg) | [functional_block_programming_avr](../functional_block_programming_avr/README.md) | P2, P3 |
| [Activity and power](oomp_normalized/presentation/modules/B8.svg) | [functional_block_indicator_led](../functional_block_indicator_led/README.md) | R2, R3, LED1, LED2, Q2, LED3, R7, R10, LED4 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 42a5d998a9](https://github.com/freetronics/Eleven/tree/42a5d998a92f29e2a77cc6858e0a2e1b090fc731) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_eleven_eleven_r3_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 35 placements, 0 missing models and 0 placements to review. 23 footprints remain unmatched.

Original design from [freetronics/Eleven](https://github.com/freetronics/Eleven). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_eleven_eleven_r3_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_eleven_eleven_r3_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_eleven_eleven_r3_current/original/upstream/3-Contrib.txt) · [4-License_CC_BY-SA.txt](../../config/part_details/oomp_project_github_freetronics_eleven_eleven_r3_current/original/upstream/4-License_CC_BY-SA.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A main ATmega328P and a dedicated ATmega16U2 share serial and reset control. Separate programming headers serve the two controllers.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 233 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the USB controller firmware, reset links and source-selection behaviour.
<!-- catalogue-blocks:end -->

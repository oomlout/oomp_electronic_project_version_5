# Hardware/Thing_Plus_ESP32_C6

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **29 of 43 eligible references (67.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 135 other references. The PCB contains 125 footprints. The last render placed 25 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | `electronic_capacitor_0603_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C7, C8 | 3 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | `electronic_capacitor_0603_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J4 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| R1, R5, R7, R8, R11, R13, R14 | 7 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R9, R10 | 3 | `electronic_resistor_0603_4700_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R12 | 2 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BOOT0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| D3 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D5 | WS2812_2020 | WS2812-2020 | Component family was inferred, but package size was not. |
| J1 | THING_PLUS_LOGICAL | THING_PLUS | No supported OOMP component family could be inferred. |
| J2 | USB_C_4-LAYER_PADS | USB-C-16P_4LAYER-PADS | Component family was inferred, but package size was not. |
| J3 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J5 | MICRO-SDFRICTION | MICROSD_TINY | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| RESET0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | ESP32-C6-WROOM-1-NARROW | ESP32-C6-WROOM-1-NARROW | No supported OOMP component family could be inferred. |
| U2 | RT9080-33GJ5 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | MAX17048 | DFN-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Thing_Plus_ESP32_C6)

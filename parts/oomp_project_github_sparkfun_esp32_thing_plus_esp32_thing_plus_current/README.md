# Hardware/ESP32_Thing_Plus

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_thing_plus_esp32_thing_plus_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **20 of 31 eligible references (64.5%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 106 other references. The PCB contains 107 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0603_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C19 | 2 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10 | 1 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | `electronic_led_0603_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| J4 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_16_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4 | 3 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R7, R17, R18 | 4 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | `electronic_resistor_0603_10_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | `electronic_resistor_0603_2000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | `electronic_resistor_0402_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J5 | USB_MICRO-B_HALF_PTH_MILL | USB-MICROB-PTH-MILL | No supported OOMP component family could be inferred. |
| JP2 | LiPo | JST-2-SMD | Component family was inferred, but package size was not. |
| Q1 | 2.5A/30V | SOT23-3@1 | Component family was inferred, but package size was not. |
| Q2 | MBT3904DW1T1 | SC70-6 | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | 0 | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ESP-WROOM-32NARROW | ESP-WROOM-32-NARROW | No supported OOMP component family could be inferred. |
| U3 | AP2112K-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | CP210X | QFN24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ESP32_Thing_Plus)

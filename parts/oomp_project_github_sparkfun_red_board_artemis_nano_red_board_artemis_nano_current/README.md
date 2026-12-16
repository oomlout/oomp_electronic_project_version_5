# Hardware/RedBoard-Artemis-Nano

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **41 of 52 eligible references (78.8%)**. Those matches cover 23 distinct catalogue entries. The matcher excluded 108 other references. The PCB contains 126 footprints. The last render placed 40 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C19 | 2 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8, C9, C23 | 3 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C12, C13 | 2 | `electronic_capacitor_0603_15_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17 | 1 | `electronic_capacitor_0603_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C18, C20, C21 | 3 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C22 | 1 | `electronic_capacitor_0603_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C28 | 1 | `electronic_capacitor_0603_1_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2, D5 | 2 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D6 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D7 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2, J13 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J4, J5, J12, J14 | 4 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J7, J9 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_7_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R6, R10, R12, R16 | 5 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | `electronic_resistor_0603_2000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11, R13 | 2 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R14 | 1 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R15 | 1 | `electronic_resistor_0603_220000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Y2 | 1 | `electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D4 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| E1 | SPH0641LM4H | SPH0641LM4H-1_MICROPHONE | No supported OOMP component family could be inferred. |
| J1 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J3 | — | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J10 | USB Female Type C Connector | USB-C-16P-4LAYER-ISOLATED | Component family was inferred, but package size was not. |
| J11 | CORTEX_DEBUG | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| S1 | RESET | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U1 | ARTEMIS_MODULESMD | ARTEMIS_FP | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U6 | CH340E_MSOP10 | MSOP10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBoard_Artemis_Nano)

# Hardware/SparkFun_ProMicro-RP2040

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **36 of 44 eligible references (81.8%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 118 other references. The PCB contains 109 footprints. The last render placed 32 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C6 | 1 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C8 | 2 | `electronic_capacitor_0402_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C12, C14, C15, C16, C17, C18, C19, C29 | 9 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C13 | 2 | `electronic_capacitor_0402_15_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C20, C21, C22, C23 | 4 | `electronic_capacitor_0402_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_diode_schottky_sod_323_infineon_bat60a` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J3, J4 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3 | 2 | `electronic_resistor_0402_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R16 | 2 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7 | 2 | `electronic_resistor_0402_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R15 | 3 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12, R13 | 2 | `electronic_resistor_0402_27_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R14 | 1 | `electronic_resistor_0402_200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 6V 0.5A | 0805 | No supported OOMP component family could be inferred. |
| J2 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J5 | USB Female Type C Connector | USB-C-16P_4LAYER-PADS | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | Boot | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U3 | WS2812-2020 | WS2812-2020 | Component family was inferred, but package size was not. |
| U4 | W25QXX128MBIT | WSON-8-6X5-SKINNY_CENTERPAD | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | CRYSTAL-SMD-2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Pro_Micro-RP2040)

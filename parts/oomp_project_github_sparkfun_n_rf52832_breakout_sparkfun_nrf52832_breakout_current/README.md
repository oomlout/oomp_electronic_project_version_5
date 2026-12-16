# Hardware/sparkfun-nrf52832-breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 31 eligible references (77.4%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 48 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | `electronic_capacitor_0603_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C15, C16 | 3 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | `electronic_capacitor_0402_100_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C8 | 2 | `electronic_capacitor_0603_180_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C10 | 2 | `electronic_capacitor_0402_6_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C14 | 2 | `electronic_capacitor_0402_15_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17 | 1 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_led_0603_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3, J4 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_17_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Y2 | 1 | `electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C11 | 0.8pF | 0402 | The exact normalized component is not present in the OOMP parts directory. |
| J5 | CORTEX_DEBUGPTH | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| L1 | 3.9nH | 0402 | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | TACTILE_SWITCH_SMD_4_6X2_8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| SW2 | TACTILE_SWITCH_SMD_4_6X2_8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U2 | NRF52832 | QFN48-6X6MM | No supported OOMP component family could be inferred. |
| Y1 | 32MHz | CRYSTAL-SMD-2.0X1.6MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/nRF52832_Breakout)

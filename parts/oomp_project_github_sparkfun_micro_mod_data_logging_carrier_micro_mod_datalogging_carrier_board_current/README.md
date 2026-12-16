# Hardware/MicroMod-Datalogging-CarrierBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **47 of 61 eligible references (77.0%)**. Those matches cover 23 distinct catalogue entries. The matcher excluded 138 other references. The PCB contains 149 footprints. The last render placed 37 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BT1 | 1 | `electronic_battery_coin_cell_6_8_mm_maxell_ml414h` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| C1, C6, C46 | 3 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C8, C9 | 3 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C13 | 2 | `electronic_capacitor_0603_220_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2, D7 | 2 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3, D6 | 2 | `electronic_diode_schottky_sod_323_infineon_bat60a` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D5 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4, H6 | 5 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J3 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| J5, J14 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J7 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J8, J10, J12 | 3 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J9, J13 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R4, R6 | 3 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R13, R14, R15 | 4 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R11 | 2 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | `electronic_resistor_0603_3300_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10 | 1 | `electronic_resistor_0603_20000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12 | 1 | `electronic_resistor_0603_4700_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1, U3 | 2 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | BAS70-05 | SOT23-3 | Component family was inferred, but package size was not. |
| F2 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| H5 | STAND-OFF-REFLOW2.5MM_TALL | STAND-OFF-REFLOW-M2.5 | No supported OOMP component family could be inferred. |
| J1 | USB_C_2-LAYER_PADS | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| J2 | JTAG | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| J4 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J6 | MICROMOD-2222-C | M.2-CONNECTOR-E | No supported OOMP component family could be inferred. |
| J11 | microSD | MICRO-SD-SOCKET | No supported OOMP component family could be inferred. |
| S1 | Reset | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | BOOT | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | AP7361C-33 | UDFN-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Data_Logging_Carrier)

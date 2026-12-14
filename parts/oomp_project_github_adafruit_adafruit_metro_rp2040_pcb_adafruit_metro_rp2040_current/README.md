# Adafruit Metro RP2040

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| ![KiCad populated view](oomp_normalized/presentation/images/pcb_3d_populated.png) | ![Isometric view](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **51 of 70 eligible references (72.9%)**. Those matches cover 19 distinct catalogue entries. The matcher excluded 99 other references. The PCB contains 83 footprints. The last render placed 49 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| AD0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C5, C18, C19, C20 | 6 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C10, C12, C13, C14, C15, C17, C21, C22, C23, C24, C25 | 13 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C16, C28 | 3 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C26, C27 | 2 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| F2 | 1 | `electronic_fuse_1206_resettable` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC2 | 1 | `electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IOH0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_10_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IOL0, POWER0 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| L0 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| ON0 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R16 | 2 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R11, R19, R20 | 4 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R7, R10, R13, R17, R21 | 6 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R23, R26 | 2 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R24, R25 | 2 | `electronic_resistor_0603_22_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| DEBUG0 | JST_SH3 | JST_SH3 | Component family was inferred, but package size was not. |
| ICSP0 | 3x2 M | 2X03_ROUND_70MIL | No supported OOMP component family could be inferred. |
| LED2 | WS2812B_3535FULL | LED3535_FULLPADS | Component family was inferred, but package size was not. |
| PC1 | 47uF/25V | PANASONIC_D | No supported OOMP component family could be inferred. |
| PC2 | 47uF/25V | PANASONIC_D | No supported OOMP component family could be inferred. |
| SW1 | SPDT_RA | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| SW2 | SW_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW3 | SW_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW4 | DPDT | EG1390 | No supported OOMP component family could be inferred. |
| SWD0 | 2x5_0.5IN | 2X05_1.27MM_BOX_POSTS | No supported OOMP component family could be inferred. |
| T2 | DMP3098L | SOT23-WIDE | Component family was inferred, but package size was not. |
| TR1 | DMP3098L | SOT23-WIDE | Component family was inferred, but package size was not. |
| U1 | NCP1117ST50T3G | SOT223-R | No supported OOMP component family could be inferred. |
| U6 | W25Q128 | SOIC8_208MIL | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| X3 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| X5 | 2.1mm | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |
| Y1 | 12MHz_12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **421 DRC violations** (220 errors and 201 warnings) and **102 unconnected items**. 25 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Metro-RP2040-PCB)

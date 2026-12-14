# Adafruit Metro ESP32-S2

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **37 of 58 eligible references (63.8%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 82 other references. The PCB contains 70 footprints. The last render placed 36 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| AD0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C1, C3, C4, C7, C8, C10, C11, C13, C17, C18 | 10 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5, C12, C15 | 4 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C14 | 2 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG1 | 1 | `electronic_led_0603` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| CONN1 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IOH0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_10_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IOL0, POWER0 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| ON0 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R6, R9 | 3 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R8 | 2 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12, R14, R15, R16 | 4 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17 | 1 | `electronic_resistor_0603_1000000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U4 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR540 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBR540 | SOD-123 | Component family was inferred, but package size was not. |
| F2 | 500mA | 1206 | No supported OOMP component family could be inferred. |
| IC2 | LC709203F | WDFN8_3X4_0.65 | No supported OOMP component family could be inferred. |
| ICSP0 | 3x2 M | 2X03_ROUND_70MIL | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| PC1 | 47uF/25V | PANASONIC_D | No supported OOMP component family could be inferred. |
| PC2 | 47uF+/6.3V+ | PANASONIC_D | No supported OOMP component family could be inferred. |
| Q1 | DMG3415U-7 | SOT23-R | Component family was inferred, but package size was not. |
| Q2 | DMG3415U-7 | SOT23-R | Component family was inferred, but package size was not. |
| R1 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| SW1 | RA_TACT | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW3 | RA_TACT | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW4 | SPDT R/A | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| U1 | NCP1117ST50T3G | SOT223-R | No supported OOMP component family could be inferred. |
| U2 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ESP32-S2-WROVER | MODULE_ESP32-S2-WROVER | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| X2 | 4u20317 | 2X05_1.27MM_BOX_POSTS | No supported OOMP component family could be inferred. |
| X4 | USB C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| X5 | 2.1mm | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **97 DRC violations** (49 errors and 48 warnings) and **66 unconnected items**. 25 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Metro-ESP32-S2-PCB)

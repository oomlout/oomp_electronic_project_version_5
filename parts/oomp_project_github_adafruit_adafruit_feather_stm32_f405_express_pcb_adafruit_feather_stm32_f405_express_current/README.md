# Adafruit Feather STM32F405 Express

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **34 of 49 eligible references (69.4%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 77 other references. The PCB contains 63 footprints. The last render placed 30 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C15 | 2 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8, C9, C12, C13 | 7 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C7, C10, C11, C14, C16, C17 | 7 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | `electronic_led_0805` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| CONN1 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_16_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0805_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | `electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R2 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R10 | 2 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6, R8 | 3 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | `electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$31, U$32 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 22pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| D4 | MBR054 | SOD-123 | Component family was inferred, but package size was not. |
| FB2 | ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| Q3 | DMG3405 | SOT23-R | Component family was inferred, but package size was not. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | 25Q16 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U$3 | STM32F405R | TQFP64 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | 32.768 | XTAL3215 | No supported OOMP component family could be inferred. |
| X3 | JTAG-CORTEX | 2X05_1.27MM_SMT | No supported OOMP component family could be inferred. |
| X5 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| X6 | USB_C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| Y1 | 12mhz | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **515 DRC violations** (258 errors and 257 warnings) and **81 unconnected items**. 20 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-STM32F405-Express-PCB)

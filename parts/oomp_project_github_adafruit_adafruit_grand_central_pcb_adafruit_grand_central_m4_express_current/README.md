# Adafruit Grand Central M4 Express rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **45 of 66 eligible references (68.2%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 81 footprints. The last render placed 40 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| ANALOGH0, ANALOGL0, IOL0, POWER0, UART0 | 5 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C1, C2, C3 | 3 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C6, C8, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22, C23, C24, C25 | 19 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C7 | 2 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| F2 | 1 | `electronic_fuse_1206_resettable` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IOH0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_10_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| L0 | 1 | `electronic_led_0805_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| ON0 | 1 | `electronic_led_0805_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | `electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R2 | 1 | `electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R3, R5, R7 | 3 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RXLED0, TXLED0 | 2 | `electronic_led_0805_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| FB2 | FERRITE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| IC3 | 74LVC1G125D | SOT23-5 | No supported OOMP component family could be inferred. |
| ICSP0 | 3x2 M | 2X03_ROUND_70MIL | No supported OOMP component family could be inferred. |
| JP2 | PINHD-2X18_THICKWAV | 2X18_THICKWAVE | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_1007 | Component family was inferred, but package size was not. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| PC1 | 47uF/25V | PANASONIC_D | No supported OOMP component family could be inferred. |
| PC2 | 47uF+/6.3V+ | PANASONIC_D | No supported OOMP component family could be inferred. |
| RESET0 | EVQQ 6mm | EVQ-Q2_SMALLER | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SWITCH_SPDT | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| T2 | DMP3098L-7 | SOT-23 | No supported OOMP component family could be inferred. |
| TR1 | DMP3098L-7 | SOT-23 | No supported OOMP component family could be inferred. |
| U1 | NCP1117ST50T3G | SOT223-R | No supported OOMP component family could be inferred. |
| U3 | GD25Q64 | SOIC8_208MIL | No supported OOMP component family could be inferred. |
| U$1 | SAMD51PXXA | SQFP-S-14X14-128 | No supported OOMP component family could be inferred. |
| X1 | microsd | MICROSD | No supported OOMP component family could be inferred. |
| X2 | 2x5 0.05" SWD | 2X05_1.27MM_BOX_POSTS | No supported OOMP component family could be inferred. |
| X3 | 20329 | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |
| X4 | 32.768 | XTAL3215 | No supported OOMP component family could be inferred. |
| X5 | 2.1mm | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **745 DRC violations** (368 errors and 377 warnings) and **146 unconnected items**. 27 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Grand-Central-PCB)

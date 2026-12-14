# Adafruit MEMENTO Camera Board

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **75 of 114 eligible references (65.8%)**. Those matches cover 20 distinct catalogue entries. The matcher excluded 128 other references. The PCB contains 125 footprints. The last render placed 75 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C7, C8, C9, C10, C11, C13, C17, C18, C19, C20, C22, C23, C29, C30, C32, C33, C34, C35, C36, C38 | 23 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5, C15, C16, C25, C27, C31, C37, C39, C40, C41 | 11 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C12, C14, C28 | 4 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C21 | 1 | `electronic_capacitor_0603_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C26 | 1 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG1 | 1 | `electronic_led_0603` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| FB1 | 1 | `electronic_ferrite_bead_0603_600_ohm_500_milliamp` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC4 | 1 | `electronic_sensor_accelerometer_lga_16_st_lis3dhtr` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| ON0 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2 | 1 | `electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R5, R7, R15, R21, R26 | 6 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4, R8 | 4 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R9, R12, R14, R23, R27, R28, R29, R30 | 9 | `electronic_resistor_0603_47000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R17 | 3 | `electronic_resistor_0603_1000000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13 | 1 | `electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R16, R18, R19 | 3 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R22 | 1 | `electronic_resistor_0603_22_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R25 | 1 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | 1N5819 | SOD-123 | Component family was inferred, but package size was not. |
| D6 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| DOWN0 | TL9210 | TL9210 | Component family was inferred, but package size was not. |
| IC2 | TLV62569 | SOT23-5 | No supported OOMP component family could be inferred. |
| IC3 | AW9523 | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| L2 | 2.2uH/NRH2412T2R2MNGH | INDUCTOR_TAIYOYUDEN_NR3015 | No supported OOMP component family could be inferred. |
| LED2 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| LEFT0 | TL9210 | TL9210 | No supported OOMP component family could be inferred. |
| OK0 | TL9210 | TL9210 | No supported OOMP component family could be inferred. |
| Q1 | AO3401 | SOT23-R | Component family was inferred, but package size was not. |
| Q3 | AO3401 | SOT23-R | Component family was inferred, but package size was not. |
| Q4 | AO3401 | SOT23-R | Component family was inferred, but package size was not. |
| R20 | 10K Pack | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R24 | 450K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| RIGHT0 | TL9210 | TL9210 | Component family was inferred, but package size was not. |
| SELECT0 | TL9210 | TL9210 | No supported OOMP component family could be inferred. |
| SENSE1 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| SENSE2 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| SP1 | 7.5mm SPK | BUZZER_SMT_7.5MM | No supported OOMP component family could be inferred. |
| SW1 | RA_TACT | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW2 | RA_TACT | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW4 | SPDT R/A | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| TFT1 | DISP_TFT_1.54IN_240X240_22P | TFT_1.54IN_240X240_22PIN | No supported OOMP component family could be inferred. |
| TP3 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP4 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP5 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP6 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| U1 | TLV74328 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ESP32-S3-MINI-1-N4R2 | ESP32-S2-MINI-1 | No supported OOMP component family could be inferred. |
| U5 | TLV74315 | SOT23-5 | No supported OOMP component family could be inferred. |
| U6 | PAM8302 | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| U7 | Microphone | MEMS_MIC_2.75X1.85 | No supported OOMP component family could be inferred. |
| UP0 | TL9210 | TL9210 | No supported OOMP component family could be inferred. |
| X1 | JST PH 2 | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| X2 | CAMERA_OV2640 | OV2640FSL | No supported OOMP component family could be inferred. |
| X3 | MicroSD | MICROSD | No supported OOMP component family could be inferred. |
| X4 | USB C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **501 DRC violations** (110 errors and 391 warnings) and **242 unconnected items**. 39 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-MEMENTO-PCB)

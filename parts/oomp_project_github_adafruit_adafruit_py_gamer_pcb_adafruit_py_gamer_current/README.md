# Adafruit PyGamer

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **48 of 88 eligible references (54.5%)**. Those matches cover 19 distinct catalogue entries. The matcher excluded 91 other references. The PCB contains 102 footprints. The last render placed 41 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C9, C12, C16, C19, C20 | 9 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8, C10, C11, C13, C14, C15, C18 | 10 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | `electronic_led_0805` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC4 | 1 | `electronic_sensor_accelerometer_lga_16_st_lis3dhtr` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0805_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q3 | 1 | `electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q4 | 1 | `electronic_transistor_sot_363_6_mosfet_n_channel_dual` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | `electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R2, R5, R6 | 3 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R14, R15, R20 | 4 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R7, R13, R18 | 3 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | `electronic_resistor_0603_4700_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R12 | 2 | `electronic_resistor_0603_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16 | 1 | `electronic_resistor_0603_10_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17, R19 | 2 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$5, U$6, U$17, U$18 | 4 | `mechanical_mounting_hole_3_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A0 | — | 6MM_SMT_6MMCAP | No supported OOMP component family could be inferred. |
| B0 | — | 6MM_SMT_6MMCAP | No supported OOMP component family could be inferred. |
| C22 | 100uF | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| C23 | 100uF | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| I2C0 | JST PH 4 | JSTPH4 | No supported OOMP component family could be inferred. |
| IC1 | 74165TSSOP | TSSOP16 | No supported OOMP component family could be inferred. |
| JOY1 | JOYSTICK_ANALOG_XY | JOYSTICK_ANALOG_MINITHM | No supported OOMP component family could be inferred. |
| LCD1 | DISP_LCD_JDT1800 | JD-T1800 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED2 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED3 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED4 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED5 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_SMTDUALNOHOLES | FEATHERWING_SMT_NOHOLES | No supported OOMP component family could be inferred. |
| NEOPIX0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Q1 | DMG2305 | SOT23-R | Component family was inferred, but package size was not. |
| Q2 | DMG2305 | SOT23-R | Component family was inferred, but package size was not. |
| R10 | 100 | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 100K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RESET0 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | — | 6MM_SMT_6MMCAP | No supported OOMP component family could be inferred. |
| SENSE0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| START0 | — | 6MM_SMT_6MMCAP | No supported OOMP component family could be inferred. |
| SW11 | SWITCH_SPDT | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| U1 | GD25Q64 | SOIC8_208MIL | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | ALS-PT21 | ALS-PT26-21C | No supported OOMP component family could be inferred. |
| U5 | PAM8302AASCR | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| U$13 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| U$24 | ATSAMD51J19 | PQFN64-1 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | 2x5 0.05" SWD | 2X05_1.27MM_BOX_POSTS | No supported OOMP component family could be inferred. |
| X3 | microUSB | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |
| X5 | MicroSD | MICROSD | No supported OOMP component family could be inferred. |
| X6 | AUDIO_3.5MMJACK | 4UCONN_19269 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **382 DRC violations** (98 errors and 284 warnings) and **158 unconnected items**. 45 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PyGamer-PCB)

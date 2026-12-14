# Adafruit Feather RP2040 Prop-Maker

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **55 of 70 eligible references (78.6%)**. Those matches cover 24 distinct catalogue entries. The matcher excluded 186 other references. The PCB contains 164 footprints. The last render placed 51 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5, C19, C20 | 5 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | `electronic_capacitor_0402_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C9, C12, C13, C14, C16, C18 | 8 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8, C10, C11, C15, C17 | 5 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C21, C22 | 2 | `electronic_capacitor_0402_220_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | `electronic_led_0603` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | `electronic_diode_switching_sod_323_onsemi_1n4148ws` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| FB1, FB2 | 2 | `electronic_ferrite_bead_0603_600_ohm_500_milliamp` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | `electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC4 | 1 | `electronic_sensor_accelerometer_lga_16_st_lis3dhtr` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_16_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| OUTPUTS0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R7, R14, R15 | 8 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R11 | 2 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R12, R13 | 3 | `electronic_resistor_0402_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10 | 2 | `electronic_resistor_0402_22_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16, R17 | 2 | `electronic_resistor_0402_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R18 | 1 | `electronic_resistor_0402_1000000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R19 | 1 | `electronic_resistor_0402_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SERVO0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$31, U$32 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| D4 | PMEG2020AEA | SOD-323F | Component family was inferred, but package size was not. |
| IC2 | 74AHCT1G125DCK | SC70-5 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| Q1 | AO3401 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q2 | C20917 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q3 | DMG3415UFY | DFN2015-3 | Component family was inferred, but package size was not. |
| SW1 | RKB2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | RKB2 | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | 8MB QSPI | USON8_4X4 | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | MAX98357A | QFN16_3MM | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| X6 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| Y1 | 12MHz/12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **711 DRC violations** (440 errors and 271 warnings) and **80 unconnected items**. 23 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-RP2040-Prop-Maker-Feather-PCB)

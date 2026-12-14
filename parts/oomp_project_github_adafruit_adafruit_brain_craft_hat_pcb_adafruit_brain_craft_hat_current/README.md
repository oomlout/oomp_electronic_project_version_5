# Adafruit BrainCraft HAT

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **47 of 85 eligible references (55.3%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 95 footprints. The last render placed 46 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C9, C10, C11, C13, C15, C17, C23, C24, C32, C33, C34 | 14 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C7, C8, C12, C14, C16, C18, C25 | 8 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C19, C20, C21, C22 | 4 | `electronic_capacitor_0603_33_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C26, C27 | 2 | `electronic_capacitor_0603_220_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C28, C29, C30, C31 | 4 | `electronic_capacitor_0603_100_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_25_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | `electronic_diode_switching_sod_323_onsemi_1n4148ws` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP4, JP5 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1, Q3 | 2 | `electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R6 | 5 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | `electronic_resistor_0603_10_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8 | 2 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 100uF | PANASONIC_C | Component family was inferred, but package size was not. |
| C6 | 100uF | PANASONIC_C | Component family was inferred, but package size was not. |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB4 | FERRITE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB7 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB8 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB9 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB10 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| HEADPHONE0 | AUDIO_3.5MMJACK_4POL | 4UCONN_18510 | No supported OOMP component family could be inferred. |
| IC3 | WM8960 | QFN32_5MM | No supported OOMP component family could be inferred. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| LED1 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LED2 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LED3 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LEFTMIC0 | SPW2430HR5H-B | SPW2430HR5H-B | No supported OOMP component family could be inferred. |
| NEOPIX0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| OSC1 | ECS-3225MV | OSC_3.2X2.5MM | No supported OOMP component family could be inferred. |
| R9 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R10 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RIGHTMIC0 | SPW2430HR5H-B | SPW2430HR5H-B | PCB pad count or mounting type conflicts with the inferred part. |
| RPI1 | RASPBERRYPI_BPLUS_HAT_SMTTHM_SLOTS | PI_HAT_SMTTHM_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| SENSE0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| SW1 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW5 | NAVSWITCHSKQUABAUE010 | SKQUBAE010 | No supported OOMP component family could be inferred. |
| SW6 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| TFT2 | DISP_TFT_1.54IN_240X240_22P | TFT_1.54IN_240X240_22PIN | No supported OOMP component family could be inferred. |
| TP1 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP2 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP3 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP4 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| U3 | AP2112-3.3K | SOT23-5 | No supported OOMP component family could be inferred. |
| U$84 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| X1 | JSTPH 2P | JSTPH2 | No supported OOMP component family could be inferred. |
| X5 | JSTPH 2P | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **523 DRC violations** (78 errors and 445 warnings) and **130 unconnected items**. 34 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-BrainCraft-HAT-PCB)

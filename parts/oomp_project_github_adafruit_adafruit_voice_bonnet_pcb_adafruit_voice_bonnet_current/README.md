# Adafruit Voice Bonnet

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 61 eligible references (57.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 69 footprints. The last render placed 35 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C9, C10, C11, C13, C23, C24, C32, C34 | 11 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C7, C8, C12, C14, C16, C18, C25 | 8 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C19, C20, C21, C22 | 4 | `electronic_capacitor_0603_33_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C26, C27 | 2 | `electronic_capacitor_0603_220_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C28, C29, C30, C31 | 4 | `electronic_capacitor_0603_100_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C33 | 1 | `electronic_capacitor_0805_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3 | 1 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4, R6 | 3 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 100uF | PANASONIC_C | Component family was inferred, but package size was not. |
| C6 | 100uF | PANASONIC_C | Component family was inferred, but package size was not. |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB4 | FERRITE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB7 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB8 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB9 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB10 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| IC3 | WM8960 | QFN32_5MM | No supported OOMP component family could be inferred. |
| LED1 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LED2 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LED3 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LEFTMIC0 | SPW2430HR5H-B | SPW2430HR5H-B | No supported OOMP component family could be inferred. |
| NEOPIX0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| OSC1 | ECS-3225MV | OSC_3.2X2.5MM | No supported OOMP component family could be inferred. |
| RIGHTMIC0 | SPW2430HR5H-B | SPW2430HR5H-B | PCB pad count or mounting type conflicts with the inferred part. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW6 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| U3 | AP2112-3.3K | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | JSTPH 2P | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | 4UCONN_19269 | No supported OOMP component family could be inferred. |
| X5 | JSTPH 2P | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **347 DRC violations** (52 errors and 295 warnings) and **74 unconnected items**. 26 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Voice-Bonnet-PCB)

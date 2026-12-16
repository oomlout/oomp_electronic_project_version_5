# Hardware/DigitalSandbox

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **49 of 77 eligible references (63.6%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 62 other references. The PCB contains 80 footprints. The last render placed 39 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C8, C10, C11, C12, C13, C14 | 9 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5 | 2 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_led_1206_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1, LED2, LED3, LED4, LED5 | 5 | `electronic_led_1206_white` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED6 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED7 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R5 | 2 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4, R14, R23, R24, R26, R27 | 8 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7, R13, R15 | 4 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R9, R10, R11, R12, R17 | 6 | `electronic_resistor_0603_300_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R19, R21 | 2 | `electronic_resistor_0603_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R22 | 1 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R25 | 1 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| C9 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D4 | DIODESOD | SOD-323 | Component family was inferred, but package size was not. |
| D5 | DIODESOD | SOD-323 | Component family was inferred, but package size was not. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| F2 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | M03SMD_RA_FEMALE | 1X03_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | M04SMD_STRAIGHT_COMBO | 1X04_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | MOSFET-N | SOT23 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-P | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S2 | SWITCH-DPDTAYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | On/Off | AYZ0202 | No supported OOMP component family could be inferred. |
| S5 | SWITCH-MOMENTARY-2SMD-4 | TACTILE_SWITCH_TALL | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | 10K_LINEAR_SLIDE_POT_SMALL | C2031N-1A2-B10K-GP | No supported OOMP component family could be inferred. |
| U4 | MCP9700 | SOT23-3 | No supported OOMP component family could be inferred. |
| U5 | FT232RLSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U6 | LIGHTSENSORALS | ALS-PT19 | No supported OOMP component family could be inferred. |
| U7 | V_REG_MIC52053.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U8 | LMV358SOIC | SO08 | No supported OOMP component family could be inferred. |
| U9 | MIC9.7MM | MIC-9.7MM | No supported OOMP component family could be inferred. |
| U$5 | LED-TRICOLOR | PLCC-6-LED | Component family was inferred, but package size was not. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Digital_Sandbox)

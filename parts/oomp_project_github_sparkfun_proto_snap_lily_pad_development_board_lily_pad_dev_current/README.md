# Hardware/LilyPad-Dev-v34

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_snap_lily_pad_development_board_lily_pad_dev_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 78 eligible references (34.6%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 183 other references. The PCB contains 232 footprints. The last render placed 22 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C10 | 2 | `electronic_capacitor_0402_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED0, LED1, LED2, LED3, LED4 | 5 | `electronic_led_1206_white` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R0, R8, R9, R10, R11 | 5 | `electronic_resistor_0603_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R12 | 2 | `electronic_resistor_0402_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R7, R13 | 3 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0402_200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | `electronic_resistor_0402_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | `electronic_resistor_0402_33_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | Buzzer | BUZZER-CCV | No supported OOMP component family could be inferred. |
| BUTTON-0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| BUTTONS0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| C2 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| D2 | LED-TRICOLOR | LED-TRICOLOR-SMD | Component family was inferred, but package size was not. |
| D3 | DIODESOD | SOD-323 | Component family was inferred, but package size was not. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| LED-0 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-1 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-2 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-3 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-4 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LIGHT2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| LIGHT+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| LIGHT-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| LIGHTS0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| M1 | MOTORSMD | VIBE-MOTOR-10MM-SMD | No supported OOMP component family could be inferred. |
| S1 | On/Off | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | AYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S4 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| SLIDEOFF0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| SLIDEON0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| TEMP2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| TEMP+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| TEMP-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| TEMPS0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MCP9700 | SOT23-3 | No supported OOMP component family could be inferred. |
| U3 | TEMT6000 | TEMT6000-SEN | No supported OOMP component family could be inferred. |
| U4 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U$2 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$3 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$5 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$6 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$7 | MOUSE-BITE-66 | MOUSE-BITE-6 | No supported OOMP component family could be inferred. |
| U$8 | MOUSE-BITE-66 | MOUSE-BITE-6 | No supported OOMP component family could be inferred. |
| U$20 | MOUSE-BITE-4 | MOUSE-BITE-4 | No supported OOMP component family could be inferred. |
| U$24 | SEWTAP6 | PETAL-SMALL-2SIDE | No supported OOMP component family could be inferred. |
| U$32 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$32-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| U$33 | MOUSE-BITE-3 | MOUSE-BITE-3 | No supported OOMP component family could be inferred. |
| U$33+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| U$47 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$51 | MOUSE-BITE-66 | MOUSE-BITE-6 | No supported OOMP component family could be inferred. |
| UNK3 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| VIBE2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| VIBE+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| VIBE-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ProtoSnap-LilyPad_Development_Board)

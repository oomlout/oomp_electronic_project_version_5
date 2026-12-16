# Hardware/Logomatic

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_logomatic_logomatic_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **48 of 61 eligible references (78.7%)**. Those matches cover 18 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 71 footprints. The last render placed 44 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C7, C8, C9, C10, C11, C12 | 8 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | `electronic_capacitor_0603_18_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C17 | 2 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C14, C15, C16 | 4 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP5 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP6 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_10_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED2, LED3 | 3 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED4 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R6, R7, R8, R13 | 5 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0603_2000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5, R15 | 4 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10 | 2 | `electronic_resistor_0603_33_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | `electronic_resistor_0603_1500_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R14, R18, R19, R20 | 4 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16, R17 | 2 | `electronic_resistor_0603_1000000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$4, U$5, U$8 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C6 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| J1 | USD_CONNECTOR | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| JP2 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | 12MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| Q2 | 32kHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |
| Q4 | TRANSISTOR_PNPSMD | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | — | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | Stop | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S3 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | LPC213X | SQFP-S-10X10-64 | No supported OOMP component family could be inferred. |
| X1 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Logomatic)

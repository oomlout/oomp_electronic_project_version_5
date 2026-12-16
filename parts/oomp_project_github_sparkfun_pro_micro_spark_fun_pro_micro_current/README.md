# Hardware/v13/SparkFun_Pro_Micro

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **20 of 27 eligible references (74.1%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 33 footprints. The last render placed 18 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6, C10 | 3 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C19 | 2 | `electronic_capacitor_1206_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D1 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP6, JP7 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6 | 2 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7 | 2 | `electronic_resistor_0603_22_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | DIODESOD | SOD-323 | Component family was inferred, but package size was not. |
| F1 | 500mA | PTC-1206 | No supported OOMP component family could be inferred. |
| SJ1 | Closed for 5V Board | SJ_2S | No supported OOMP component family could be inferred. |
| U2 | MIC5219 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA32U4 | QFN-44-NOPAD_1_1-OUTFAKES | No supported OOMP component family could be inferred. |
| X1 | USB-ABIN&OUT | USB-AB-MICRO-SMD-V03-IN&OUT | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pro_Micro)

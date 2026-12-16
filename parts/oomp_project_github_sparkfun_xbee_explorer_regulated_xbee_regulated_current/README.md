# Hardware/XBee-Regulated

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_regulated_xbee_regulated_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 26 eligible references (84.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 33 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | `electronic_capacitor_1206_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C2 | 1 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_11_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED2 | 2 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED3, LED4 | 2 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4, R5, R6, R7, R8, R11 | 8 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$5, U$9, U$10, U$11 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| U2 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| U3 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XBee_Explorer_Regulated)

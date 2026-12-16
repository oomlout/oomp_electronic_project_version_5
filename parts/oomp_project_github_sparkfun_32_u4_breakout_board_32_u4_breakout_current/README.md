# Hardware/32U4_Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 25 eligible references (68.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 30 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C9 | 4 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | `electronic_capacitor_0603_18_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | `electronic_capacitor_1206_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP2 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_0603` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | `electronic_resistor_0603_22_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG | 2X3 | No supported OOMP component family could be inferred. |
| S1 | SWITCH-SMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| SJ1 | Power Select | SJ_3_PASTE2&3 | No supported OOMP component family could be inferred. |
| U1 | ATMEGA32U4 | QFN-44-NOPAD_1_1 | No supported OOMP component family could be inferred. |
| U2 | 3.3V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/32U4_Breakout_Board)

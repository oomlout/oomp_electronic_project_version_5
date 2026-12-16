# Hardware/Tiny_Programmer

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tiny_avr_programmer_tiny_programmer_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 22 eligible references (59.1%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 31 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | `electronic_capacitor_0402_18_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | `electronic_capacitor_0402_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP12 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | `electronic_resistor_0402_68_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0402_1500_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | `electronic_resistor_0402_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| JP3 | M04SMD_STRAIGHT_COMBO | 1X04_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | M04SMD_STRAIGHT_COMBO | 1X04_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP9 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| Q1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| SJ2 | NC | SJ_2S | No supported OOMP component family could be inferred. |
| U1 | ATTINY84 | SO14 | No supported OOMP component family could be inferred. |
| X1 | USB-A-H | USB-A-H | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Tiny-AVR-Programmer)

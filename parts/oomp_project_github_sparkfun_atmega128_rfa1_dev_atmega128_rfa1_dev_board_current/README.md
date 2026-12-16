# hardware/ATmega128RFA1-DevBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 45 eligible references (60.0%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 52 footprints. The last render placed 25 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C12 | 5 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6, C7, C8 | 4 | `electronic_capacitor_0402_12_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C14 | 2 | `electronic_capacitor_1206_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C11 | 1 | `electronic_capacitor_0402_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C15 | 2 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP5, JP7 | 3 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2, LED3 | 2 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0402_390_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | `electronic_resistor_0402_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | ANTENNA2SMD5 | ANTENNA-CHIP5 | No supported OOMP component family could be inferred. |
| B1 | 748421245 | BALUN | No supported OOMP component family could be inferred. |
| C9 | 0.75pF | 0402-CAP | The exact normalized component is not present in the OOMP parts directory. |
| C16 | JUMP | 0402-CAP | The component value could not be normalized into an OOMP ID. |
| C17 | JUMP | 0402-CAP | The component value could not be normalized into an OOMP ID. |
| J1 | ISP | 2X3-NS | No supported OOMP component family could be inferred. |
| J2 | ARDUINO_UNO_R3 | ARDUINO_UNO_R3 | No supported OOMP component family could be inferred. |
| J3 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP6 | M02JST-PTH-2 | JST-2-PTH | No supported OOMP component family could be inferred. |
| JP8 | M023.5MM-NO_SILK | SCREWTERMINAL-3.5MM-2-NS | No supported OOMP component family could be inferred. |
| JP9 | FTDI | FTDI_BASIC | No supported OOMP component family could be inferred. |
| R3 | 240 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| S1 | SWITCH-MOMENTARY-2SMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPST-SMD-A | SWITCH-SPST-SMD-A | No supported OOMP component family could be inferred. |
| U1 | ATMEGA128RFA1 | QFN-64 | No supported OOMP component family could be inferred. |
| U2 | LM1117 | SOT223 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| Y2 | 32.768kHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ATmega128RFA1_Dev)

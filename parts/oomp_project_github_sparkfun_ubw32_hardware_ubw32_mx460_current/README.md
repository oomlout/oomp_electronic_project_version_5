# Hardware/UBW32_MX460_v262

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **40 of 60 eligible references (66.7%)**. Those matches cover 18 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 63 footprints. The last render placed 35 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C12, C13 | 4 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C6, C7, C8, C9, C10, C11 | 7 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C14, C15 | 2 | `electronic_capacitor_0402_18_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| F1 | 1 | `electronic_fuse_1206_resettable` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| GND0, UNK3.3, UNK5 | 3 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J1, JP1 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3, J4 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_40_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J5 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J6 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_5_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_0603_white` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED3 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | `electronic_led_0603_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5, R9, R10 | 4 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6, R7, R8, R11 | 5 | `electronic_resistor_0402_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13 | 1 | `electronic_resistor_0402_390_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$6, U$7 | 2 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| USB0 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| C5 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| C16 | 11pf | 0402-CAP | The exact normalized component is not present in the OOMP parts directory. |
| C17 | 11pf | 0402-CAP | The exact normalized component is not present in the OOMP parts directory. |
| D1 | DIODESMA | SMA-DIODE | Component family was inferred, but package size was not. |
| J2 | JST-2-PTH | S2B-PH | No supported OOMP component family could be inferred. |
| J7 | USB-A-S | USB-A-S | No supported OOMP component family could be inferred. |
| J8 | USB-MINIB | USB-MINIB | No supported OOMP component family could be inferred. |
| PROGRAM0 | TAC_SWITCHSND | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| PWR_SEL0 | AYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
| Q1 | 8MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| Q2 | 32.768KHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |
| R14 | 240 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 715 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 240 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| RESET0 | TAC_SWITCHSND | TACTILE_SWITCH_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | PIC32MX460F512L TQFP100 | TQFP100 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT223 | No supported OOMP component family could be inferred. |
| U3 | 5V | SOT223 | No supported OOMP component family could be inferred. |
| USER0 | TAC_SWITCHSND | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/UBW32)

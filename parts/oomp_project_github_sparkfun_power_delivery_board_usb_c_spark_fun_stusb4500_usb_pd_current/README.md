# Hardware/SparkFun_STUSB4500_USB-PD

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **28 of 38 eligible references (73.7%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 97 other references. The PCB contains 101 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C6 | 3 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | `electronic_diode_schottky_sod_323_infineon_bat60a` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| H1, H2, H3, H4 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J6 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J7 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_7_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R5, R8 | 4 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R7, R11, R12, R13 | 5 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_22000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | `electronic_resistor_0603_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10 | 2 | `electronic_resistor_0603_2200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D5 | 24V | 0603 | The component value could not be normalized into an OOMP ID. |
| D6 | 24V | 0603 | The component value could not be normalized into an OOMP ID. |
| D7 | 24V | 0603 | The component value could not be normalized into an OOMP ID. |
| D8 | 24V | 0603 | The component value could not be normalized into an OOMP ID. |
| J1 | USB_C2-LAYER | USB-C-16P | Component family was inferred, but package size was not. |
| J4 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J5 | CONN_023.5MM | SCREWTERMINAL-3.5MM-2 | Component family was inferred, but package size was not. |
| Q1 | 9A/30V/15mΩ | 8-POWERVDFN-3X3 | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U1 | STUSB4500 | QFN-24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Power_Delivery_Board-USB-C)

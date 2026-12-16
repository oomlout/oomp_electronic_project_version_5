# hardware/SparkFun_openScale

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **49 of 67 eligible references (73.1%)**. Those matches cover 20 distinct catalogue entries. The matcher excluded 59 other references. The PCB contains 75 footprints. The last render placed 39 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C6, C7, C8, C10, C11, C14, C16 | 9 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5 | 2 | `electronic_capacitor_0603_47_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C12, C13 | 3 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_1206_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2 | 1 | `electronic_led_1206_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | `electronic_led_1206_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J2, J3, J4, J5, JP1 | 5 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_5_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q3 | 1 | `electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R6 | 2 | `electronic_resistor_0603_27_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R7, R10, R18 | 4 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | `electronic_resistor_0603_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R11, R12, R13, R15 | 5 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R9, R14 | 3 | `electronic_resistor_0603_4700_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16 | 1 | `electronic_resistor_0603_20000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17 | 1 | `electronic_resistor_0603_8200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| U1 | 1 | `electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP4 | Screw | SCREWTERMINAL-3.5MM-3_LOCK.007S | No supported OOMP component family could be inferred. |
| JP5 | AVR_PRG | 2X3 | No supported OOMP component family could be inferred. |
| JP6 | JUMPER-PAD-3-2OF3_NC_BY_PASTE | PAD-JUMPER-3-2OF3_NC_BY_PASTE_YES_SILK_FULL_BOX | No supported OOMP component family could be inferred. |
| JP7 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| JP9 | FTDI_BASIC | FTDI_BASIC | No supported OOMP component family could be inferred. |
| JP11 | Screw Terminals | SCREWTERMINAL-3.5MM-5 | No supported OOMP component family could be inferred. |
| L1 | 3.3uH | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| Q1 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | MOSFET-NCHANNEL2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| S2 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| SJ2 | JUMPER-PAD-2-NC_BY_PASTE | PAD-JUMPER-2-NC_BY_PASTE_YES_SILK | No supported OOMP component family could be inferred. |
| U3 | TMP102 | SOT563 | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| U6 | FT231XS | SSOP20_L | No supported OOMP component family could be inferred. |
| Y2 | 16MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/OpenScale)

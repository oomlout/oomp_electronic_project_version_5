# Hardware/Pi_Servo_pHAT

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **50 of 72 eligible references (69.4%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 140 other references. The PCB contains 148 footprints. The last render placed 45 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C6, C7, C8, C10 | 6 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17 | 1 | `electronic_capacitor_0603_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J3, J4, J5, J6, J7, J8, J9, J10, J11, J12, J13, J14, J15, J16, J17, J18 | 16 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J21 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R4, R5, R6, R8, R13, R15, R19, R20, R21 | 11 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R7, R9, R14 | 4 | `electronic_resistor_0603_47000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12 | 1 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16 | 1 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | `electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 100uF | PANASONIC_D | Component family was inferred, but package size was not. |
| F2 | 16V/2.5A(5A TRIP) | 1812 | No supported OOMP component family could be inferred. |
| J1 | RASPBERRYPI-40-PIN-GPIO | 2X20 | No supported OOMP component family could be inferred. |
| J19 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J20 | USB C | USB-C-16P | Component family was inferred, but package size was not. |
| Q1 | 310mA/60V/1.6Ω | SOT323 | Component family was inferred, but package size was not. |
| Q2 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | TRANS_PNP_DUALSOT-363 | SOT363_PHILIPS | Component family was inferred, but package size was not. |
| Q4 | 310mA/60V/1.6Ω | SOT323 | Component family was inferred, but package size was not. |
| Q5 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q6 | TRANS_PNP_DUALSOT-363 | SOT363_PHILIPS | Component family was inferred, but package size was not. |
| Q7 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q8 | TRANS_PNP_DUALSOT-363 | SOT363_PHILIPS | Component family was inferred, but package size was not. |
| Q9 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q10 | TRANS_PNP_DUALSOT-363 | SOT363_PHILIPS | Component family was inferred, but package size was not. |
| Q11 | TRANS_NPN_DUAL-MBT3904DW1T1 | SC70-6 | Component family was inferred, but package size was not. |
| Q12 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| R17 | 240 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R18 | 240 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | SWITCH-SPDT-SMD-RIGHT-ANGLE | SWITCH_SPST_SMD_A | No supported OOMP component family could be inferred. |
| U1 | PCA9685 | TSSOP-28_4MM | No supported OOMP component family could be inferred. |
| U2 | SN74LVC1G32DCKR | SOT353 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pi_Servo_Hat)

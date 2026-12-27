# Hardware/Pi_Servo_pHAT

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **50 of 72 eligible references (69.4%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 140 other references. The PCB contains 148 footprints. The last render placed 45 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C6, C7, C8, C10 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J3, J4, J5, J6, J7, J8, J9, J10, J11, J12, J13, J14, J15, J16, J17, J18 | 16 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J21 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R4, R5, R6, R8, R13, R15, R19, R20, R21 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R7, R9, R14 | 4 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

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


<!-- catalogue-blocks:start -->
## Functional blocks

U1 serves 16 PWM rows. Q1 and Q4 interface the low-voltage bus. Verify J1.4 separately from J1.2 and check servo supply.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

92 blocks · 313 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J10](oomp_normalized/presentation/functional_blocks.html#B42) | Servo 7 | U1 CH7 with SERVO and GND. Confirm supply and loading. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B43) | Servo 8 | U1 CH8 with SERVO and GND. Confirm supply and loading. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B44) | Servo 9 | U1 CH9 with SERVO and GND. Confirm supply and loading. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B45) | Servo 10 | U1 CH10 with SERVO and GND. Confirm supply and loading. |
| [J14](oomp_normalized/presentation/functional_blocks.html#B46) | Servo 11 | U1 CH11 with SERVO and GND. Confirm supply and loading. |
| [J15](oomp_normalized/presentation/functional_blocks.html#B47) | Servo 12 | U1 CH12 with SERVO and GND. Confirm supply and loading. |
| [J16](oomp_normalized/presentation/functional_blocks.html#B48) | Servo 13 | U1 CH13 with SERVO and GND. Confirm supply and loading. |
| [J17](oomp_normalized/presentation/functional_blocks.html#B49) | Servo 14 | U1 CH14 with SERVO and GND. Confirm supply and loading. |
| [J18](oomp_normalized/presentation/functional_blocks.html#B50) | Servo 15 | U1 CH15 with SERVO and GND. Confirm supply and loading. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B51) | Servo 0 | U1 CH0 with SERVO and GND. Confirm supply and loading. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B52) | Servo 1 | U1 CH1 with SERVO and GND. Confirm supply and loading. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B53) | Servo 2 | U1 CH2 with SERVO and GND. Confirm supply and loading. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B54) | Servo 3 | U1 CH3 with SERVO and GND. Confirm supply and loading. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B55) | Servo 4 | U1 CH4 with SERVO and GND. Confirm supply and loading. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B56) | Servo 5 | U1 CH5 with SERVO and GND. Confirm supply and loading. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B57) | Servo 6 | U1 CH6 with SERVO and GND. Confirm supply and loading. |
| [J21](oomp_normalized/presentation/functional_blocks.html#B58) | Rover serial | PI-TXO and RVR-TXO are separately labelled transmit paths with RVR-5V and GND. Check receive routing. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B59) | Pi host | LV_SCL and LV_SDA reach Q1 and Q4. PI-RXI and PI-TXO carry serial. Check 5V pads separately. |
<!-- catalogue-blocks:end -->

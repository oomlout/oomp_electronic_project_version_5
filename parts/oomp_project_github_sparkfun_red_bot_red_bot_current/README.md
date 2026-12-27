# Hardware/RedBot

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **30 of 62 eligible references (48.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 53 other references. The PCB contains 69 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C5, C6, C7 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4, D5, D6 | 4 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP14, JP15, JP16 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R9, R10, R11, R12, R13 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8 | 7 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | B340A | SMA-DIODE | Component family was inferred, but package size was not. |
| D2 | B340A | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | 1x3 RA Female .1" | 1X03_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | 1x3 RA Female .1" | 1X03_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| JP4 | USB-B | USB-MINIB | No supported OOMP component family could be inferred. |
| JP5 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP6 | M05X2NO_SILK | 2X5_NOSILK | No supported OOMP component family could be inferred. |
| JP7 | M05X2NO_SILK | 2X5_NOSILK | No supported OOMP component family could be inferred. |
| JP8 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP9 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP10 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP11 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP12 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP13 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| MOD1 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| Q1 | IRF7509 | MSOP8 | Component family was inferred, but package size was not. |
| S1 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| S4 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S5 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | TB6612FNG | SSOP24 | No supported OOMP component family could be inferred. |
| U3 | MIC5219 5V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | FT232RLSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U6 | 7408SE | SOT353 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBot)


<!-- catalogue-blocks:start -->
## Functional blocks

U2 drives left and right motors. U6 combines FTDI_DTR and XBEE_DIO3. Check V_GATED and the SERVO_4/MOSI shared pin.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

48 blocks · 296 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP16](oomp_normalized/presentation/functional_blocks.html#B25) | Battery supply | GND to MOD1. V_BATT to U2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Motor output | L01 to U2. L02 to U2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B27) | Motor output | R01 to U2. R02 to U2. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Motor output | R01 to U2. R02 to U2. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | Motor output | L01 to U2. L02 to U2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B30) | Serial sensors | SENSOR_0/SW_TXO and SENSOR_1/SW_RXI reach U1. Check software serial selection. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B31) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_2 to U1. SENSOR_3 to U1. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B32) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_4 to U1. SENSOR_5 to U1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B33) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_6 to U1. SENSOR_7 to U1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B34) | Servo pairs | GND to MOD1. SERVO_1 to U1. SERVO_2 to U1. V_GATED to F1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B35) | Servo pairs | GND to MOD1. SERVO_3 to U1. SERVO_4/MOSI to U1. V_GATED to F1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B36) | 5V rails | Only 5V and GND are assigned. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B37) | 5V rails | Only 5V and GND are assigned. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B38) | AVR programming | MISO, SCK and SERVO_4/MOSI reach U1. Check loading on JP9 before programming. |
| [MOD1](oomp_normalized/presentation/functional_blocks.html#B39) | XBee socket | XBEE_TXO and XBEE_RXI are radio serial. DIO3 reaches U6. Check the fitted radio and routing. |
<!-- catalogue-blocks:end -->

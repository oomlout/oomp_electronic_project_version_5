# Hardware/SparkFun_RedStick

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

OOMP matched **19 of 32 eligible references (59.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C7, C8, C11 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_6800_ohm`](https://oom.lt/electronic_resistor_0603_6800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R8 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 68uF | EIA3528 | Component family was inferred, but package size was not. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| D4 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| JP1 | USBPCB_NOPASTE | USB-A-PCB-NOPASTE | No supported OOMP component family could be inferred. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| Q1 | DMG2307L | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNEL2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD-REDUNDANT | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | FTS31XS-U | SSOP20_L | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | 5.0v | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 16MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedStick)


<!-- catalogue-blocks:start -->
## Functional blocks

JP2 carries UART and reset, JP3 takes SPI and analog, JP5 adds A6 and A7. JP8 repeats UART. Q2 translates DTR before C4. Q1 and D1 select the boost input.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 152 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check FTS31XS-U value against FT231XS library device.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXI, TXO, VCC · connects to U2 ATMEGA328P_TQFP |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B20) | Additional analog inputs | A6 and A7 extend the A0 to A5 row on JP3. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B21) | Battery access | Access the battery connections · Exposes GND, VBAT |
<!-- catalogue-blocks:end -->

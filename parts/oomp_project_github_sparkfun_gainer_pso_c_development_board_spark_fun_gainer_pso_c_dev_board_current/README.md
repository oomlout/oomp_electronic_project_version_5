# Hardware/SparkFun_Gainer_PSoC_Dev_Board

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

OOMP matched **27 of 32 eligible references (84.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3, JP5, JP6, JP7, JP8 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R5, R6 | 5 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$12, U$13, U$14, U$15 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTC | PTC-1206 | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | CY8C29466-24SOIC | SOIC28 | No supported OOMP component family could be inferred. |
| U2 | FT232RL | SSOP28DB | No supported OOMP component family could be inferred. |
| X2 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Gainer_PSoC_Development_Board)


<!-- catalogue-blocks:start -->
## Functional blocks

JP5 to JP8 expose analog inputs, digital inputs, analog outputs and digital outputs respectively. JP5.2 to .4 are distinct. JP9 has I2C and XRES. JP4 repeats the FT232 serial link. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 116 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Analog signals | Measure or supply an analog signal · Exposes AIN1, AIN2, AIN3, AIN4 · connects to U1 CY8C29466-24SOIC |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B10) | Analog signals | Measure or supply an analog signal · Exposes AOUT1, AOUT2, AOUT3, AOUT4 · connects to U1 CY8C29466-24SOIC |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B11) | Digital inputs | DIN1 through DIN4 reach four independent PSoC pins. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Digital outputs | DOUT1 through DOUT4 reach four independent PSoC pins. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B13) | I2C and reset | I2CSCL and I2CSDA accompany XRES, 5V and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Ground access | Connect the common return · Exposes GND |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Exposes 3.3V, 5V, GND |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Power rails | Exposes 3.3V, 5V, GND |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | UART serial | Connect serial transmit and receive lines · Exposes RX, TX · connects to U1 CY8C29466-24SOIC |
<!-- catalogue-blocks:end -->

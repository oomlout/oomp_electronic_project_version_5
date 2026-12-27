# Hardware/modified_eagle_files/RedBoard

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

OOMP matched **32 of 76 eligible references (42.1%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 88 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C8, C10, C12, C14 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C13 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP5, JP6 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R7, R8, R9 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R11, R13 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R10 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_715_ohm`](https://oom.lt/electronic_resistor_0603_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| C6 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | 6V/0.5A | 1206 | No supported OOMP component family could be inferred. |
| IC3 | LM1117 | SOT223-ALT1 | No supported OOMP component family could be inferred. |
| J2 | ICSP | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| J3 | POWER_JACKSUPER_BOMB_DIGITY | POWER_JACK_SMD_OVERPASTE_SUPER_BOMB_DIGITY | No supported OOMP component family could be inferred. |
| JP2 | M10SMD_COMBO | 1X10_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP10 | JP10 | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP11 | IOL | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP12 | USB-MINIB-5PIN | USB-MINIB | No supported OOMP component family could be inferred. |
| JP13 | AD | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | 1A/60V/500mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | FT231XS | SSOP20_L | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| VP_0 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_1 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_2 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_3 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_4 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_5 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_6 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_7 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_8 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_9 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_10 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_11 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_12 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_13 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_14 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_15 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_16 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_17 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_18 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_19 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_20 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_21 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_22 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD-3.2X1.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBoard_Edge)


<!-- catalogue-blocks:start -->
## Functional blocks

JP13 and JP2 share I2C. JP2 includes SPI, JP11 has UART and J2 exposes ISP. J3 INSERT controls Q1 USB supply selection. The VP lands are tied to power or ground. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

60 blocks · 253 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B19) | I²C access | Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U4 ATMEGA328P_TQFP |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B20) | UART serial | Connect serial transmit and receive lines · Exposes IO2, IO3, IO4, IO5, IO6, IO7, RX-I and more · connects to U4 ATMEGA328P_TQFP |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Control and status | Use the control or status pins · Exposes 3.3V, 5V, GND, RESET, VIN · connects to S1 RESET / C8 0.1uF |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | I²C access + SPI access | Exposes AD4/SDA, AD5/SCL, AREF, GND, IO8, IO9, MISO and more · connects to U4 ATMEGA328P_TQFP / J2 ICSP |
<!-- catalogue-blocks:end -->

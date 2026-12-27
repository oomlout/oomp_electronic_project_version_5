# Adafruit Crickit for Circuit Playground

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

OOMP matched **44 of 76 eligible references (57.9%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 82 other references. The PCB contains 94 footprints. Assembly placement coverage is unavailable. The match total includes 8 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C7, C15, C16, C17, C19, C21 | 10 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C13, C14 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C11, C18, C20, C22 | 5 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWERFAIL0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWEROK0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R6, R7, R15, R18 | 6 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_510_ohm`](https://oom.lt/electronic_resistor_0603_510_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$41, U$42, U$43, U$44, U$49, U$50, U$51, U$52 | 8 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 47uF/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| C10 | 47uF+/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| CN1 | 4U#20329 | 4UCONN_20329_V2 | Component family was inferred, but package size was not. |
| CPX2 | CPX_CRICKIT | CPX_CRICKIT | Component family was inferred, but package size was not. |
| D1 | MBA120 | SOD-123 | Component family was inferred, but package size was not. |
| FB1 | FERRITE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| GPIO1 | 3x8 FEMALE | 3X08 | No supported OOMP component family could be inferred. |
| IC1 | ATSAMD21G_QFN | TQFN48_7MM | No supported OOMP component family could be inferred. |
| IC2 | ULN2003AD | SO16 | No supported OOMP component family could be inferred. |
| IC3 | 74AHCT1G125DBV | SOT23-5_1 | No supported OOMP component family could be inferred. |
| IC4 | TPS259573 | WSON8 | No supported OOMP component family could be inferred. |
| JP2 | 3.5mm | TERMBLOCK_1X5-3.5MM | No supported OOMP component family could be inferred. |
| JP8 | 5pin 3.5mm | TERMBLOCK_1X5-3.5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| NEOPIX0 | 3.5mm | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| ON/OFF0 | MSS-22C01G2 | EG1390 | No supported OOMP component family could be inferred. |
| Q2 | AON7401 | POWERDI3333 | Component family was inferred, but package size was not. |
| R1 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R17 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| SERVO0 | 3x4 Male | 3X04 | No supported OOMP component family could be inferred. |
| SPKR0 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| SW1 | EVQQ2 | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U1 | mic5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | DRV8833PWPR | HTSSOP16 | No supported OOMP component family could be inferred. |
| U5 | PAM8302AASCR | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |
| X2 | 2.1mm DC | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_Crickit_PCBs)


<!-- catalogue-blocks:start -->
## Functional blocks

CPX2 exposes Circuit Playground I2C and power. CPX_A0 feeds VR2 and SJ2 selects NeoPixel control.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

68 blocks · 313 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SERVO0](oomp_normalized/presentation/functional_blocks.html#B42) | Servo channels | SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B43) | Analog I/O | ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B44) | Interrupt tap | IRQ reaches the SAMD21 at IC1. The pin has no separate return. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B52)

Input side · IC1.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

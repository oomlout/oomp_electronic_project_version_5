# AF_mshield-v11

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

OOMP matched **11 of 39 eligible references (28.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP5, JP8, JP10 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SER1, SERVO_2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C3 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| C4 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C5 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| C6 | C-US025-025X050 | C025-025X050 | Component family was inferred, but package size was not. |
| C7 | 100uF/16V | E2,5-6 | Component family was inferred, but package size was not. |
| C8 | 100uF/16V | E2,5-6 | Component family was inferred, but package size was not. |
| C10 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C11 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C12 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C13 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C20 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C21 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C22 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C23 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| EXT_PWR0 | PINHEAD | TERMBLOCK508 | Component family was inferred, but package size was not. |
| IC1 | L293E | DIL16 | No supported OOMP component family could be inferred. |
| IC2 | L293E | DIL16 | No supported OOMP component family could be inferred. |
| IC3 | 74HCT595N | DIL16 | No supported OOMP component family could be inferred. |
| LED1 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| PWR0 | JP1E | JP1 | No supported OOMP component family could be inferred. |
| R1 | R-US_0207/10 | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| RESET0 | Reset | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| RN1 | RNX9 | RN-10 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| X1 | TERM5 | TERM1X5 | No supported OOMP component family could be inferred. |
| X2 | TERM5 | TERM1X5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Motor-Shield-v1)


<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. IC3 distributes direction signals to IC1 and IC2. Check the 9V to V+ link. L293E labels and output capacitors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

38 blocks · 171 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Host breakout | Single host contact shared with J1. |
| [SER1](oomp_normalized/presentation/functional_blocks.html#B20) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [SERVO_2](oomp_normalized/presentation/functional_blocks.html#B21) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B22) | Power and control | Host rails include 9V, ground and VCC. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | Host rails include 9V, ground and VCC. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B25) | Ground access | Shared contacts on GND. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B26) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B27) | Power rails | Shared contacts on VCC. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B28) | Motor control | Host rows distribute direction register signals and PWM enables. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B29) | Motor control | Host rows distribute direction register signals and PWM enables. |
<!-- catalogue-blocks:end -->

# AF_mshield-v12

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

OOMP matched **12 of 30 eligible references (40.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP5, JP8, JP10 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SER1, SERVO2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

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
| IC1 | L293D | DIL16 | No supported OOMP component family could be inferred. |
| IC2 | L293D | DIL16 | No supported OOMP component family could be inferred. |
| IC3 | 74HCT595N | DIL16 | No supported OOMP component family could be inferred. |
| PWR0 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| PWRJMP0 | JP1E | JP1 | No supported OOMP component family could be inferred. |
| R1 | 1.0K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| RESET0 | Reset | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| RN1 | 10K-100K | RN-10 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U$1 | ARDUINO-NOHOLE | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Motor-Shield-v1)


<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. L293D value conflicts with L293E symbol. IC3 distributes direction signals. Verify the 9V link.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 174 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B9) | Arduino motor controls | DIR_CLK, DIR_EN, DIR_LATCH and DIR_SER accompany six PWM lines. Verify D7 and D8. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | Ground access | Shared contacts on GND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B11) | Power rails | Shared contacts on VCC. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Power rails | Shared contacts on GND, VCC. |
| [SER1](oomp_normalized/presentation/functional_blocks.html#B14) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [SERVO2](oomp_normalized/presentation/functional_blocks.html#B15) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Power and control | Host supply row includes 9V, VCC and reset. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Motor control | Host rows distribute direction register signals and PWM enables. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Motor control | Host rows distribute direction register signals and PWM enables. |
<!-- catalogue-blocks:end -->

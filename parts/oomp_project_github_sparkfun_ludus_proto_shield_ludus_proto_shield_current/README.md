# hardware/ludusProtoShield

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

OOMP matched **36 of 44 eligible references (81.8%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP0, JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19 | 20 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP20, JP21, JP22, JP23 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4, LED5 | 3 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 10uf , 20V | EIA3528 | Component family was inferred, but package size was not. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| F2 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| S1 | SWITCH-SPDTSMD | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPDTSMD | AYZ0202 | No supported OOMP component family could be inferred. |
| S4 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ARDUINO | UNO_R3_SHIELD_NOLABELS_LOCK | No supported OOMP component family could be inferred. |
| U2 | TB6612FNG | SSOP24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Ludus_ProtoShield)


<!-- catalogue-blocks:start -->
## Functional blocks

F1 and F2 separate fused rails. S1 and S2 select header power. Opposite LED branches span each motor output pair.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

52 blocks · 188 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B12) | Arduino motor controls | AIN1, AIN2, BIN1 and BIN2 set direction alongside PWMA and PWMB. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B13) | Host A0 | A0 shares this row with ground and the S1 selected supply. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B14) | Host A1 | A1 shares this row with ground and the S1 selected supply. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B15) | Host A2 | A2 shares this row with ground and the S1 selected supply. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B16) | Host A3 | A3 shares this row with ground and the S1 selected supply. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B17) | Host A4 | A4 shares this row with ground and the S1 selected supply. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B18) | Host A5 | A5 shares this row with ground and the S1 selected supply. |
| [JP0](oomp_normalized/presentation/functional_blocks.html#B19) | Host D0 | D0 shares this row with ground and the S2 selected supply. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Host D1 | D1 shares this row with ground and the S2 selected supply. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Host D10 | D10 shares this row with ground and the S2 selected supply. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B22) | Host D11 | D11 shares this row with ground and the S2 selected supply. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B23) | Host D12 | D12 shares this row with ground and the S2 selected supply. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B24) | Host D13 | D13 shares this row with ground and the S2 selected supply. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B25) | Host D2 | D2 shares this row with ground and the S2 selected supply. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Host PWMA | PWMA shares this row with ground and the S2 selected supply. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B27) | Host AIN1 | AIN1 shares this row with ground and the S2 selected supply. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B28) | Host AIN2 | AIN2 shares this row with ground and the S2 selected supply. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B29) | Host PWMB | PWMB shares this row with ground and the S2 selected supply. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B30) | Host BIN1 | BIN1 shares this row with ground and the S2 selected supply. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B31) | Host BIN2 | BIN2 shares this row with ground and the S2 selected supply. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B32) | Host D9 | D9 shares this row with ground and the S2 selected supply. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B33) | I²C access | SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B34) | Motor outputs | AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B35) | I²C access | SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B36) | Motor outputs | AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs. |
<!-- catalogue-blocks:end -->

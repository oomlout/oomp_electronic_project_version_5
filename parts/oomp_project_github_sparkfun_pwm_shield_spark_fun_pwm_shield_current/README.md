# Hardware/SparkFun_PWM_Shield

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

OOMP matched **40 of 48 eligible references (83.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J9, JP0, JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP10, JP11, JP12, JP13, JP14, JP15 | 16 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP21 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21 | 17 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_240_ohm`](https://oom.lt/electronic_resistor_0402_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_715_ohm`](https://oom.lt/electronic_resistor_0402_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| JP19 | SCREW | SCREWTERMINAL-3.5MM-2-NS | No supported OOMP component family could be inferred. |
| JP20 | JST | JST-2-PTH | No supported OOMP component family could be inferred. |
| R2 | R2 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELDNOLABELS | DUEMILANOVE_SHIELD_NOLABELS | No supported OOMP component family could be inferred. |
| U2 | V_REG_LD1085D2 | D2PACK_A | No supported OOMP component family could be inferred. |
| U3 | TLC5940-RHB | QFN-32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/PWM_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

J9 carries OUT9. JP9 carries SOUT and clocks. Check S1 before using VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

47 blocks · 177 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B24) | Arduino PWM control | SIN and SCLK feed the serial path alongside BLANK, GSCLK and XLAT. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B27) | Control contacts | SOUT, GSCLK, SCLK, XLAT and BLANK reach U3. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B28) | PWM outputs | OUT9 reaches U3 and R15 alongside VCC and ground. |
| [JP0](oomp_normalized/presentation/functional_blocks.html#B29) | PWM outputs | OUT0 reaches U3 and R6 alongside VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B30) | PWM outputs | OUT1 reaches U3 and R7 alongside VCC and ground. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B31) | PWM outputs | OUT10 reaches U3 and R16 alongside VCC and ground. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B32) | PWM outputs | OUT11 reaches U3 and R17 alongside VCC and ground. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B33) | PWM outputs | OUT12 reaches U3 and R18 alongside VCC and ground. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B34) | PWM outputs | OUT13 reaches U3 and R19 alongside VCC and ground. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B35) | PWM outputs | OUT14 reaches U3 and R20 alongside VCC and ground. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B36) | PWM outputs | OUT15 reaches U3 and R21 alongside VCC and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B37) | PWM outputs | OUT2 reaches U3 and R8 alongside VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B38) | PWM outputs | OUT3 reaches U3 and R9 alongside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B39) | PWM outputs | OUT4 reaches U3 and R10 alongside VCC and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B40) | PWM outputs | OUT5 reaches U3 and R11 alongside VCC and ground. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B41) | PWM outputs | OUT6 reaches U3 and R12 alongside VCC and ground. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B42) | PWM outputs | OUT7 reaches U3 and R13 alongside VCC and ground. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B43) | PWM outputs | OUT8 reaches U3 and R14 alongside VCC and ground. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B44) | Input supply | VIN reaches S1 with a ground contact. |
<!-- catalogue-blocks:end -->

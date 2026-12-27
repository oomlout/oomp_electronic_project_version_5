# Adafruit Arcade Bonnet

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

OOMP matched **19 of 30 eligible references (63.3%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JOY1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP6, JP7, JP8, JP9, JP10 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B0 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B1 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B2 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B3 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B4 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B5 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| IC1 | MCP23017ML | QFN28-ML_6X6MM | No supported OOMP component family could be inferred. |
| IC2 | LM339P | TSSOP14 | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_PHAT | PI_BONNET | PCB pad count or mounting type conflicts with the inferred part. |
| SPKR0 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| U1 | MAX98357A | QFN16_3MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Arcade-Bonnet-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

IC2 compares the joystick axes to two divider thresholds. IC1 handles buttons. U1 uses digital audio.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 180 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B8) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B11) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B13) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B14) | Pi signal row | BCLK, LRCLK and DIN serve U1. SCL/SDA, SPI, serial and GPIO share the row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Ground access | Shared contacts on GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Ground access | Shared contacts on GND. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Joystick axes | XOUT and YOUT reach IC2. |
| [JOY1](oomp_normalized/presentation/functional_blocks.html#B18) | Joystick contacts | J1_0–3 and ground reach the direction inputs. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi arcade inputs and audio | GPIO lines share the Pi rows with the BCLK, LRCLK and DIN digital audio path. |
<!-- catalogue-blocks:end -->

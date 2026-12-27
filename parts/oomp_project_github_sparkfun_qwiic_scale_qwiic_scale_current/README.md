# Hardware/Qwiic_Scale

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

OOMP matched **20 of 23 eligible references (87.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 69 other references. The PCB contains 68 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C8, C9, C10 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0603_330_pico_farad`](https://oom.lt/electronic_capacitor_0603_330_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP31, JP41, JP91, JP101 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_47_ohm`](https://oom.lt/electronic_resistor_0603_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J4 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| U1 | NAU7802 | SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Scale)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [adc](../../navigation/board_pattern/analog/adc/README.md) / [sparkfun](../../navigation/board_pattern/analog/adc/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Scale modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bridge ADC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [nau7802](../../navigation/functional_block/analog/converter/nau7802/README.md) / [sparkfun](../../navigation/functional_block/analog/converter/nau7802/sparkfun/README.md) / [spar_53c111](../../navigation/functional_block/analog/converter/nau7802/sparkfun/spar_53c111/README.md) | U1 NAU7802 (unmatched) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C12 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B2 · A input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [differential](../../navigation/functional_block/analog/rc_filter/differential/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/differential/sparkfun/README.md) / [spar_53c111](../../navigation/functional_block/analog/rc_filter/differential/sparkfun/spar_53c111/README.md) | [R9 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R10 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_53c111](../../navigation/functional_block/analog/capacitor/sparkfun/spar_53c111/README.md) | [C11 330pF](https://oom.lt/electronic_capacitor_0603_330_pico_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_91f4a3](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_91f4a3/README.md) | J2 Qwiic Right Angle (unmatched) · J4 Qwiic Right Angle (unmatched) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · ADC alert](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_53c111](../../navigation/functional_block/connector/header/sparkfun/spar_53c111/README.md) | [J5 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Bridge B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_53c111_b9](../../navigation/functional_block/connector/header/sparkfun/spar_53c111_b9/README.md) | [JP2 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Bridge A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_53c111_b10](../../navigation/functional_block/connector/header/sparkfun/spar_53c111_b10/README.md) | [JP1 CONN_05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B11 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_53c111](../../navigation/functional_block/connector/terminal/sparkfun/spar_53c111/README.md) | [J7 Spring Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (candidate) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_31610c](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_31610c/README.md) | [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP3 I2C (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_abdced](../../navigation/functional_block/indicator/status/power/sparkfun/spar_abdced/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_53c111](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_53c111/README.md) | J1 CAP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 controls the optional 330 pF bridge across B inputs. Only A uses two 47 ohm series resistors. J7 is a spring terminal.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | Scale control | SCL and SDA reach U1 and both Qwiic sockets with 3.3V and ground. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B8) | ADC alert | INT and VDDA reach U1 directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Bridge B | B+ and B- reach U1 directly. J1 selects the C11 branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Bridge A | A+ and A- share J7. VDDA and GND supply excitation. |
<!-- catalogue-blocks:end -->

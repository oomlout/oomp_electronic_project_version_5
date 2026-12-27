# Adafruit AMG8833 FeatherWing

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

OOMP matched **12 of 15 eligible references (80.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| SW1 | SWITCH_TACT_SMT4.6X2.8 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | AMG8833 | AMG8833 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AMG8833-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit AMG8833 Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Configuration](#configuration-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Thermal array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [thermal](../../navigation/functional_block/sensor/thermal/README.md) / [infrared_array](../../navigation/functional_block/sensor/thermal/infrared_array/README.md) / [amg8833](../../navigation/functional_block/sensor/thermal/infrared_array/amg8833/README.md) / [adafruit](../../navigation/functional_block/sensor/thermal/infrared_array/amg8833/adafruit/README.md) / [adaf_af4803](../../navigation/functional_block/sensor/thermal/infrared_array/amg8833/adafruit/adaf_af4803/README.md) | U1 AMG8833 (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R1 22 1%](https://oom.lt/electronic_resistor_0805_22_ohm) · [C4 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_af4803](../../navigation/functional_block/configuration/address/adafruit/adaf_af4803/README.md) | SJ1 ADDR (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B4 · Output pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/output_pullup/adafruit/README.md) / [adaf_af4803](../../navigation/functional_block/configuration/output_pullup/adafruit/adaf_af4803/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_1edd22](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_1edd22/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Feather bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_af4803](../../navigation/functional_block/connector/header/adafruit/adaf_af4803/README.md) | [JP4 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B6 · Feather I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_af4803_b6](../../navigation/functional_block/connector/header/adafruit/adaf_af4803_b6/README.md) | [JP3 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B7 · Thermal alert](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_af4803_b7](../../navigation/functional_block/connector/header/adafruit/adaf_af4803_b7/README.md) | [JP1 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [adafruit](../../navigation/functional_block/connector/header/feather/adafruit/README.md) / [adaf_af4803](../../navigation/functional_block/connector/header/feather/adafruit/adaf_af4803/README.md) | MS1 FEATHERWING (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_af4803](../../navigation/functional_block/programming/reset/adafruit/adaf_af4803/README.md) | SW1 SWITCH_TACT_SMT4.6X2.8 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 may ground ADSEL against R5. INT has R3 pull-up. AVDD-PC and DVDD-PC have different returns.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 91 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B5) | Feather bus | SCL, SDA and GPIO contacts share MS1 alongside EN and USB. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Feather I/O | SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Thermal alert | INT reaches U1 and its pull-up R3. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B8) | Feather host | SCL and SDA reach AMG8833. SPI and UART pass through JP3. |
<!-- catalogue-blocks:end -->

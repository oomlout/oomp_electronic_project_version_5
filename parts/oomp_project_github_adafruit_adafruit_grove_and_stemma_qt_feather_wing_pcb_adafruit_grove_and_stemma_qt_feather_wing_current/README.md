# Adafruit Grove and STEMMA QT FeatherWing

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

OOMP matched **6 of 15 eligible references (40.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| SW3 | Tact RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| X1 | GROVE | GROVE_SMTV | No supported OOMP component family could be inferred. |
| X2 | GROVE | GROVE_SMTV | No supported OOMP component family could be inferred. |
| X3 | GROVE | GROVE_SMTV | No supported OOMP component family could be inferred. |
| X4 | GROVE | GROVE_SMTV | No supported OOMP component family could be inferred. |
| X5 | GROVE | GROVE_SMTV | No supported OOMP component family could be inferred. |
| X6 | GROVE | GROVE_SMTV | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Grove-and-Stemma-QT-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_grove_and_stemma_qt_feather_wing_pcb_adafruit_grove_and_stemma_qt_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [i2c](../../navigation/board_pattern/adapter/i2c/README.md) / [adafruit](../../navigation/board_pattern/adapter/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Grove and STEMMA QT Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_f8fdb2](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_f8fdb2/README.md) | CONN1 STEMMA_I2C_QTRA (unmatched) · [JP5 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B3 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_f8fdb2](../../navigation/functional_block/connector/contact/adafruit/adaf_f8fdb2/README.md) | X1 GROVE (unmatched) |
| [B4 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_f8fdb2_b4](../../navigation/functional_block/connector/contact/adafruit/adaf_f8fdb2_b4/README.md) | X2 GROVE (unmatched) |
| [B5 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_f8fdb2_b5](../../navigation/functional_block/connector/contact/adafruit/adaf_f8fdb2_b5/README.md) | X3 GROVE (unmatched) |
| [B6 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_f8fdb2_b6](../../navigation/functional_block/connector/contact/adafruit/adaf_f8fdb2_b6/README.md) | X4 GROVE (unmatched) |
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_f8fdb2_b7](../../navigation/functional_block/connector/contact/adafruit/adaf_f8fdb2_b7/README.md) | X5 GROVE (unmatched) |
| [B8 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_f8fdb2_b7](../../navigation/functional_block/connector/contact/adafruit/adaf_f8fdb2_b7/README.md) | X6 GROVE (unmatched) |
| [B9 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_f8fdb2](../../navigation/functional_block/connector/feather/adafruit/adaf_f8fdb2/README.md) | MS1 FEATHERWING_NODIM (unmatched) |
| [B10 · Feather signal row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f8fdb2](../../navigation/functional_block/connector/header/adafruit/adaf_f8fdb2/README.md) | [JP6 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_abc215/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_f8fdb2](../../navigation/functional_block/input/switch/adafruit/adaf_f8fdb2/README.md) | SW3 Tact RA (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8fdb2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ea3f5a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ea3f5a/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The Feather bus reaches both connector formats with pull-ups. SW3 grounds RESET.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 110 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B1) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B9) | Feather adapter I/O | SCL, SDA, A0 to A5, RX and TX reach the Feather rows alongside power and ground. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
<!-- catalogue-blocks:end -->

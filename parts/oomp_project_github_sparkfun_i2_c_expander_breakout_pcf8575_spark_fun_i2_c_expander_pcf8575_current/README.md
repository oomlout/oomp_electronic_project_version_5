# Hardware/SparkFun_I2C_Expander-PCF8575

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

OOMP matched **3 of 7 eligible references (42.9%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R1 | RESISTOR0402 | C0402 | The component value could not be normalized into an OOMP ID. |
| R2 | RESISTOR0402 | C0402 | The component value could not be normalized into an OOMP ID. |
| R3 | RESISTOR0402 | C0402 | The component value could not be normalized into an OOMP ID. |
| U1 | PCF8575C | SO-24DW | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/I2C_Expander_Breakout-PCF8575)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_i2_c_expander_breakout_pcf8575_spark_fun_i2_c_expander_pcf8575_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [io_expander](../../navigation/board_pattern/interface/io_expander/README.md) / [i2c](../../navigation/board_pattern/interface/io_expander/i2c/README.md) / [sparkfun](../../navigation/board_pattern/interface/io_expander/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun I2 C Expander PCF8575 modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_b260b6](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_b260b6/README.md) | R1 RESISTOR0402 (unmatched) · R2 RESISTOR0402 (unmatched) |
| [B3 · Pcf8575](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [pcf8575](../../navigation/functional_block/communication/io_expander/pcf8575/README.md) / [sparkfun](../../navigation/functional_block/communication/io_expander/pcf8575/sparkfun/README.md) / [spar_b260b6](../../navigation/functional_block/communication/io_expander/pcf8575/sparkfun/spar_b260b6/README.md) | U1 PCF8575C (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_b260b6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_b260b6/README.md) | R3 RESISTOR0402 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_b260b6](../../navigation/functional_block/configuration/address/sparkfun/spar_b260b6/README.md) | SJ3 A2 (unmatched) |
| [B5 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_b260b6_b5](../../navigation/functional_block/configuration/address/sparkfun/spar_b260b6_b5/README.md) | SJ1 A0 (unmatched) |
| [B6 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_b260b6_b6](../../navigation/functional_block/configuration/address/sparkfun/spar_b260b6_b6/README.md) | SJ2 A1 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b260b6](../../navigation/functional_block/connector/header/sparkfun/spar_b260b6/README.md) | [JP1 M05](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b260b6_b8](../../navigation/functional_block/connector/header/sparkfun/spar_b260b6_b8/README.md) | [JP3 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b260b6_b9](../../navigation/functional_block/connector/header/sparkfun/spar_b260b6_b9/README.md) | [JP4 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 exposes two groups of eight ports on JP3 and JP4. SJ1 through SJ3 set A0 through A2. Pull-up values unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

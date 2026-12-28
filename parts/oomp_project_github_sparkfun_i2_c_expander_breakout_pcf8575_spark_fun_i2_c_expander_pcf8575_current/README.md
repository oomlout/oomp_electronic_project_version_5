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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [io_expander](../../navigation/board_pattern/interface/io_expander/README.md) / [i2c](../../navigation/board_pattern/interface/io_expander/i2c/README.md) / [example_0002](../board_pattern_interface_io_expander_i2c/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun I2 C Expander PCF8575 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0717/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0108/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0339/README.md) |

[Pullups · I²C](#circuit-1) | [Rail bias](#circuit-2) | [Io expander](#circuit-3) | [Address](#circuit-4) | [I²C header](#circuit-5) | [GPIO header](#circuit-6)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · RESISTOR0402

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0273](../functional_block_communication_i2c_pullups/example/example_0273/README.md) | R1 RESISTOR0402 (unmatched) · R2 RESISTOR0402 (unmatched) |

<a name="circuit-2"></a>
### Rail bias · R3 · RESISTOR0402

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1711](../functional_block_analog_rail_bias/example/example_1711/README.md) | R3 RESISTOR0402 (unmatched) |

<a name="circuit-3"></a>
### Io expander · U1 · PCF8575C

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Io expander · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [pcf8575](../../navigation/functional_block/communication/io_expander/pcf8575/README.md) / [example_0002](../functional_block_communication_io_expander_pcf8575/example/example_0002/README.md) | U1 PCF8575C (unmatched) |

<a name="circuit-4"></a>
### Address · A2 · A0 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Address · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0231](../functional_block_configuration_address/example/example_0231/README.md) | SJ3 A2 (unmatched) |
| [B5 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0232](../functional_block_configuration_address/example/example_0232/README.md) | SJ1 A0 (unmatched) |
| [B6 · Address · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0233](../functional_block_configuration_address/example/example_0233/README.md) | SJ2 A1 (unmatched) |

<a name="circuit-5"></a>
### I²C header · JP1 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2513](../functional_block_connector_header/example/example_2513/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 M05](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-6"></a>
### GPIO header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2514](../functional_block_connector_header/example/example_2514/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B9 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b260b6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2515](../functional_block_connector_header/example/example_2515/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 exposes two groups of eight ports on JP3 and JP4. SJ1 through SJ3 set A0 through A2. Pull-up values unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

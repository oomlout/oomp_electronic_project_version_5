# Hardware/SparkFun_TransmogriShield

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

OOMP matched **0 of 9 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | Female | 2X3_SMD | No supported OOMP component family could be inferred. |
| JP1 | Male | 1X10_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | Female | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | Female | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | Male | 1X06_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP6 | Female | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP7 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP8 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP9 | Female | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/TransmogriShield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_transmogri_shield_spark_fun_transmogri_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [example_0016](../board_pattern_passive_adapter/example/example_0016/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Transmogri Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0353/README.md) · [SPI](../interface_digital_spi/example/example_0158/README.md) |

[SPI header](#circuit-1) | [GPIO header](#circuit-2) | [GPIO header](#circuit-3) | [Power and data header](#circuit-4) | [I²C header](#circuit-5) | [Data only header](#circuit-6)

<a name="circuit-1"></a>
### SPI header · J2 · 6 pads

| Circuit and taxonomy | Components |
|---|---|
| [B1 · SPI header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0166](../functional_block_connector_contact/example/example_0166/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) | J2 Female (unmatched) |

<a name="circuit-2"></a>
### GPIO header · 10 pads · 2.54 mm · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0167](../functional_block_connector_contact/example/example_0167/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 Male (unmatched) |
| [B9 · GPIO header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1862](../functional_block_connector_header/example/example_1862/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP8 Male (unmatched) |

<a name="circuit-3"></a>
### GPIO header · 2 × 16 pads

| Circuit and taxonomy | Components |
|---|---|
| [B3 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1856](../functional_block_connector_header/example/example_1856/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | JP2 Female (unmatched) |
| [B4 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1857](../functional_block_connector_header/example/example_1857/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | JP3 Female (unmatched) |

<a name="circuit-4"></a>
### Power and data header · 6 pads · 2.54 mm · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1858](../functional_block_connector_header/example/example_1858/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP6 Female (unmatched) |
| [B8 · Power and data header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1861](../functional_block_connector_header/example/example_1861/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP7 Male (unmatched) |

<a name="circuit-5"></a>
### I²C header · JP9 · 6 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1859](../functional_block_connector_header/example/example_1859/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP9 Female (unmatched) |

<a name="circuit-6"></a>
### Data only header · JP4 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=555b81&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1860](../functional_block_connector_header/example/example_1860/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP4 Male (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Male and female rows carry host nets between contact patterns. JP9 exposes the two-wire bus alongside A0–3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 94 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | SPI adapter | Only MISO, MOSI and SCK are assigned on the six lands. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Digital and I2C row | Positions 8 to 10, AREF, ground, SCL and SDA have peers. Positions 11 to 13 end here. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Digital I/O | Contacts 0–7 map across the host rows. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | SPI and GPIO | MISO, MOSI and SCK share the row with pins 8–10. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B5) | Power and control | VIN, 5V, 3.3V and reset span the rows. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B6) | Host I²C | SCL/SDA and A0–3 reach the host rows. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Power and control | VIN, 5V, 3.3V and reset span the rows. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | Contacts 0–7 map across the host rows. |
<!-- catalogue-blocks:end -->

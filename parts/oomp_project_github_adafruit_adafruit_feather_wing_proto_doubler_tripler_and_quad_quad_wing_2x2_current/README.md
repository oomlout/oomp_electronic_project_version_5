# QuadWing 2x2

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

OOMP matched **8 of 12 eligible references (66.7%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 2 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP4, JP5, JP7 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3, JP6, JP8 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MS1 | FEATHERWING_NODIM | FEATHERWING_DIM | No supported OOMP component family could be inferred. |
| MS2 | FEATHERWING_NODIM | FEATHERWING_DIM | No supported OOMP component family could be inferred. |
| MS3 | FEATHERWING_NODIM | FEATHERWING_DIM | No supported OOMP component family could be inferred. |
| MS4 | FEATHERWING_NODIM | FEATHERWING_DIM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-FeatherWing-Proto-Doubler-Tripler-and-Quad)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_wing_proto_doubler_tripler_and_quad_quad_wing_2x2_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [example_0019](../board_pattern_passive_adapter/example/example_0019/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Quad Wing 2x2 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0406/README.md) · [SPI](../interface_digital_spi/example/example_0182/README.md) · [UART](../interface_digital_uart/example/example_0212/README.md) |

[GPIO header](#circuit-1) | [GPIO header](#circuit-2)

<a name="circuit-1"></a>
### GPIO header · 4 × 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B1 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0010](../functional_block_connector_feather/example/example_0010/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING_NODIM (unmatched) |
| [B2 · GPIO header · MS2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0010](../functional_block_connector_feather/example/example_0010/README.md)<br>MS2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS2 FEATHERWING_NODIM (unmatched) |
| [B3 · GPIO header · MS3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0010](../functional_block_connector_feather/example/example_0010/README.md)<br>MS3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS3 FEATHERWING_NODIM (unmatched) |
| [B4 · GPIO header · MS4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0010](../functional_block_connector_feather/example/example_0010/README.md)<br>MS4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS4 FEATHERWING_NODIM (unmatched) |

<a name="circuit-2"></a>
### GPIO header · 4 × 12 pads · 2.54 mm · 4 × 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0612](../functional_block_connector_header/example/example_0612/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B6 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0612](../functional_block_connector_header/example/example_0612/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B7 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0612](../functional_block_connector_header/example/example_0612/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B8 · GPIO header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0612](../functional_block_connector_header/example/example_0612/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP7 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B9 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0613](../functional_block_connector_header/example/example_0613/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X16_76MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B10 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0613](../functional_block_connector_header/example/example_0613/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 HEADER-1X16_76MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B11 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0613](../functional_block_connector_header/example/example_0613/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP6 HEADER-1X16_76MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B12 · GPIO header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ef65&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0613](../functional_block_connector_header/example/example_0613/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP8 HEADER-1X16_76MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

4 Feather positions share corresponding host signals. Verify driven pins and separate USB and VBAT contacts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 224 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B1) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [MS2](oomp_normalized/presentation/functional_blocks.html#B2) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [MS3](oomp_normalized/presentation/functional_blocks.html#B3) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [MS4](oomp_normalized/presentation/functional_blocks.html#B4) | Shared Feather rows | Matching Feather positions share digital I/O, serial buses, battery and supply rails. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B6) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B11) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
<!-- catalogue-blocks:end -->

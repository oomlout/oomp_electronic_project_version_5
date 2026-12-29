# Hardware/Block_Template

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

OOMP matched **1 of 2 eligible references (50.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J2 | 1 | [`electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51`](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Sparkfun_Blocks_Template)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=049b61) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sparkfun_blocks_template_block_template_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [example_0001](../board_pattern_adapter/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Block Template modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0019/README.md) · [UART](../interface_digital_uart/example/example_0010/README.md) · [USB data](../interface_digital_usb/example/example_0010/README.md) |

[GPIO header](#circuit-1) | [Edison](#circuit-2)

<a name="circuit-1"></a>
### GPIO header · J2 · 2 × 37 · 0.4 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=049b61&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [example_0001](../functional_block_connector_header_edison/example/example_0001/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [0_4_mm](../../navigation/functional_block/connector/gpio/header/0_4_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/0_4_mm/dual_row/README.md) | [J2 EDISON_CONNECTOR_FULLHEADER](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) |

<a name="circuit-2"></a>
### Edison · J1 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Edison · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=049b61&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0002](../functional_block_connector_host_edison/example/example_0002/README.md) | J1 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Template root contains graphics, fiducials and instructions. J1 and J2 carry the stack signals on sheet 2. No active interface is populated in this schematic.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 132 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. J1 and J2 expose the stack without a peripheral. |
<!-- catalogue-blocks:end -->

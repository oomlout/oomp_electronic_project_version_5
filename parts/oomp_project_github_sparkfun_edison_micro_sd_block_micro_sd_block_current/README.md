# Hardware/Micro_SD_Block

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

OOMP matched **3 of 6 eligible references (50.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51`](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | USD-SOCKETNEW | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U4 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_Micro_SD_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc993e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_micro_sd_block_micro_sd_block_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [storage](../../navigation/board_pattern/storage/README.md) / [example_0003](../board_pattern_storage/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro SD Block modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0827/README.md) · [UART](../interface_digital_uart/example/example_0426/README.md) · [USB data](../interface_digital_usb/example/example_0295/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0743/README.md) |

[Txb0108](#circuit-1) | [GPIO header](#circuit-2) | [Edison](#circuit-3) | [Removable](#circuit-4)

<a name="circuit-1"></a>
### Txb0108 · U4 · TXB0108

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Txb0108 · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc993e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [example_0011](../functional_block_level_translation_integrated_txb0108/example/example_0011/README.md)<br>↳ Local bypass · C1 0.1uF · 1.8V to GND | U4 TXB0108 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### GPIO header · U3 · 2 × 37 · 0.4 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · GPIO header · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc993e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [example_0001](../functional_block_connector_header_edison/example/example_0001/README.md)<br>U3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [0_4_mm](../../navigation/functional_block/connector/gpio/header/0_4_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/0_4_mm/dual_row/README.md) | [U3 EDISON_CONNECTOR_FULLHEADER](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) |

<a name="circuit-3"></a>
### Edison · U2 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Edison · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc993e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0002](../functional_block_connector_host_edison/example/example_0002/README.md) | U2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |

<a name="circuit-4"></a>
### Removable · U1 · USD-SOCKETNEW

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Removable · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc993e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0098](../functional_block_memory_removable/example/example_0098/README.md) | U1 USD-SOCKETNEW (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 carries CLK, CMD and DAT0-3, including U1 pins called NC and RSV. B4 and B7 share SCK for GP78 clock and GP84 feedback. Detect uses GP77.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 168 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B2) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. SD0 reaches U1 through U4. Detect goes directly to GP77. |
<!-- catalogue-blocks:end -->

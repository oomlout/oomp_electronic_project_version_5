# Adafruit EYESPI BFF PCB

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

OOMP matched **10 of 11 eligible references (90.9%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 49 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4, JP5, JP6, JP7, JP8, JP9, JP10 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| X1 | EYE_SPI_DISPLAY_SLIM | EYE_SPI_DISPLAY_SLIM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-EYESPI-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_eyespi_bff_pcb_adafruit_eyespi_bff_pcb_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [display](../../navigation/board_pattern/passive_adapter/display/README.md) / [example_0001](../board_pattern_passive_adapter_display/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit EYESPI BFF PCB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0192/README.md) · [SPI](../interface_digital_spi/example/example_0071/README.md) |

[Chip select](#circuit-1) | [Signal link](#circuit-2) | [Castellated](#circuit-3) | [Eyespi](#circuit-4) | [Data only header](#circuit-5)

<a name="circuit-1"></a>
### Chip select · 4 × SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Chip select · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0004](../functional_block_configuration_chip_select/example/example_0004/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B2 · Chip select · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0005](../functional_block_configuration_chip_select/example/example_0005/README.md) | SJ3 SOLDERJUMPER_CLOSED (unmatched) |
| [B3 · Chip select · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0006](../functional_block_configuration_chip_select/example/example_0006/README.md) | SJ4 SOLDERJUMPER_CLOSED (unmatched) |
| [B4 · Chip select · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0007](../functional_block_configuration_chip_select/example/example_0007/README.md) | SJ5 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-2"></a>
### Signal link · 2 × SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Signal link · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0013](../functional_block_configuration_signal_link/example/example_0013/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B6 · Signal link · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0014](../functional_block_configuration_signal_link/example/example_0014/README.md) | SJ6 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-3"></a>
### Castellated · 2 × HEADER-1X7_CASTEL

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Castellated · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0015](../functional_block_connector_castellated/example/example_0015/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B8 · Castellated · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0005](../functional_block_connector_castellated/example/example_0005/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-4"></a>
### Eyespi · X1 · EYE_SPI_DISPLAY_SLIM

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Eyespi · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [eyespi](../../navigation/functional_block/connector/fpc/eyespi/README.md) / [example_0002](../functional_block_connector_fpc_eyespi/example/example_0002/README.md) | X1 EYE_SPI_DISPLAY_SLIM (unmatched) |

<a name="circuit-5"></a>
### Data only header · 8 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0232](../functional_block_connector_header/example/example_0232/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP10 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0233](../functional_block_connector_header/example/example_0233/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0234](../functional_block_connector_header/example/example_0234/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP4 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0235](../functional_block_connector_header/example/example_0235/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP5 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B14 · Data only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0236](../functional_block_connector_header/example/example_0236/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP6 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0237](../functional_block_connector_header/example/example_0237/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP7 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0238](../functional_block_connector_header/example/example_0238/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP8 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Data only header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bf1b3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0239](../functional_block_connector_header/example/example_0239/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP9 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP3 are castellated rows. SPI and I²C reach X1. SJ1 to SJ6 map RX, TX and A3 to A0 to control nets.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 68 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | RESET access | RESET reaches X1. Only peer is X1 reset. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | INT access | INT reaches X1. Optional link via SJ6 to A0. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | TS_CS access | TS_CS reaches X1. Optional link via SJ5 to A1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | MEM_CS access | MEM_CS reaches X1. Optional link via SJ4 to A2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | SD_CS access | SD_CS reaches X1. Optional link via SJ3 to A3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | TFT_CS access | TFT_CS reaches X1. Optional link via SJ2 to TX. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | TFT_DC access | TFT_DC reaches X1. Optional link via SJ1 to RX. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B17) | LITE access | LITE reaches X1. Only peer is X1 BACKLITE. |
<!-- catalogue-blocks:end -->

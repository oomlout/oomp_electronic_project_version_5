# Hardware/SparkFun_RF_Transceiver-RFM22B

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

OOMP matched **5 of 6 eligible references (83.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP0, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| RFM22-XXX-S2 | RFM22 | RFM22-XXX-S2 | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RF_Transceiver_Breakout-RFM22B)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=241808) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rf_transceiver_breakout_rfm22_b_spark_fun_rf_transceiver_rfm22_b_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [spi](../../navigation/board_pattern/radio/spi/README.md) / [example_0002](../board_pattern_radio_spi/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun RF Transceiver RFM22 B modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0077/README.md) |

[Radio](#circuit-1) | [Antenna](#circuit-2) | [GPIO header](#circuit-3) | [Power header](#circuit-4) | [UART header](#circuit-5) | [SPI header](#circuit-6)

<a name="circuit-1"></a>
### Radio · RFM22-XXX-S2 · RFM22

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Radio · RFM22-XXX-S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=241808&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [rfm22](../../navigation/functional_block/communication/radio/rfm22/README.md) / [example_0001](../functional_block_communication_radio_rfm22/example/example_0001/README.md) | RFM22-XXX-S2 RFM22 (unmatched) |

<a name="circuit-2"></a>
### Antenna · JP2 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Antenna · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=241808&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [example_0015](../functional_block_connector_antenna/example/example_0015/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP2 ANT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-3"></a>
### GPIO header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=241808&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1565](../functional_block_connector_header/example/example_1565/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 GPIO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-4"></a>
### Power header · JP0 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power header · JP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=241808&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1566](../functional_block_connector_header/example/example_1566/README.md)<br>JP0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP0 POWER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-5"></a>
### UART header · JP5 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · UART header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=241808&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1567](../functional_block_connector_header/example/example_1567/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP5 RX/TX-ANT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-6"></a>
### SPI header · JP4 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · SPI header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=241808&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1568](../functional_block_connector_header/example/example_1568/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP4 SPI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP4 breaks out NSEL, SCLK, SDI, SDO and NIRQ. ANT reaches JP2. TX_ANT and RX_ANT reach JP5 separately. SDN is grounded.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 29 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

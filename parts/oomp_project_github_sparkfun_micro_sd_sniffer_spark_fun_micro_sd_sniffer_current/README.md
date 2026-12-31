# Hardware/SparkFun_MicroSD_Sniffer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_micro_sd_sniffer_spark_fun_micro_sd_sniffer_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **1 of 3 eligible references (33.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 9 footprints. The last render placed 1 component model. Check model coverage for U2, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | MICRO-SDCARD | MICRO-SDCARD | No supported OOMP component family could be inferred. |
| U2 | microSD Socket | MICROSD_1_1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroSD_Sniffer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d20234) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_sd_sniffer_spark_fun_micro_sd_sniffer_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [sd](../../navigation/board_pattern/adapter/sd/README.md) / [example_0003](../board_pattern_adapter_sd/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Micro SD Sniffer modules">](oomp_normalized/presentation/module_square.svg)

[Power and data header](#circuit-1) | [Microsd card edge](#circuit-2) | [Microsd socket](#circuit-3)

<a name="circuit-1"></a>
### Power and data header · JP1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d20234&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2706](../functional_block_connector_header/example/example_2706/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-2"></a>
### Microsd card edge · U1 · MICRO-SDCARD

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microsd card edge · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d20234&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microsd_card_edge](../../navigation/functional_block/connector/microsd_card_edge/README.md) / [example_0001](../functional_block_connector_microsd_card_edge/example/example_0001/README.md) | U1 MICRO-SDCARD (unmatched) |

<a name="circuit-3"></a>
### Microsd socket · U2 · microSD Socket

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microsd socket · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d20234&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microsd_socket](../../navigation/functional_block/connector/microsd_socket/README.md) / [example_0006](../functional_block_connector_microsd_socket/example/example_0006/README.md) | U2 microSD Socket (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 is a card contact pattern per library. U2 is the socket. JP1 taps all eight lines. U2 NC and RSV labels map to DAT2 and DAT1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 28 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

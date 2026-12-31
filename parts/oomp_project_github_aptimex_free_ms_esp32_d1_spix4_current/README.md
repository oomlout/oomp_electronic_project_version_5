# ESP32-D1-SPIx4

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_aptimex_free_ms_esp32_d1_spix4_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_aptimex_free_ms_esp32_d1_spix4_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 9 eligible references (44.4%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2, J3, J4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R1 | R | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The component value could not be normalized into an OOMP ID. |
| R2 | R | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The component value could not be normalized into an OOMP ID. |
| R3 | R | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The component value could not be normalized into an OOMP ID. |
| R4 | R | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The component value could not be normalized into an OOMP ID. |
| U1 | esp32-wemos-d1-mini | esp32-wemos-d1-mini:esp32-wemos-d1-mini | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Aptimex/FreeMS)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4df8b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_aptimex_free_ms_esp32_d1_spix4_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [carrier](../../navigation/board_pattern/adapter/carrier/README.md) / [example_0019](../board_pattern_adapter_carrier/example/example_0019/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ESP32-D1-SPIx4 modules">](oomp_normalized/presentation/module_square.svg)

[ESP32 D1 Mini carrier](#circuit-1) | [SPI port 1](#circuit-2) | [SPI port 2](#circuit-3) | [SPI port 3](#circuit-4) | [SPI port 4](#circuit-5)

<a name="circuit-1"></a>
### ESP32 D1 Mini carrier · U1 · esp32-wemos-d1-mini

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ESP32 D1 Mini carrier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4df8b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0060](../functional_block_controller_microcontroller_esp32/example/example_0060/README.md) | U1 esp32-wemos-d1-mini (unmatched) |

<a name="circuit-2"></a>
### SPI port 1 · J1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · SPI port 1 · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4df8b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [example_0001](../functional_block_connector_spi/example/example_0001/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J1 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · R1 R (unmatched) |

<a name="circuit-3"></a>
### SPI port 2 · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · SPI port 2 · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4df8b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [example_0001](../functional_block_connector_spi/example/example_0001/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J2 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · R2 R (unmatched) |

<a name="circuit-4"></a>
### SPI port 3 · J3 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · SPI port 3 · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4df8b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [example_0001](../functional_block_connector_spi/example/example_0001/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J3 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · R3 R (unmatched) |

<a name="circuit-5"></a>
### SPI port 4 · J4 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · SPI port 4 · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4df8b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [example_0001](../functional_block_connector_spi/example/example_0001/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J4 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · R4 R (unmatched) |

### Circuit diagrams

[ESP32 D1 Mini carrier](oomp_normalized/presentation/modules/B1.svg) · [SPI port 1](oomp_normalized/presentation/modules/B2.svg) · [SPI port 2](oomp_normalized/presentation/modules/B3.svg) · [SPI port 3](oomp_normalized/presentation/modules/B4.svg) · [SPI port 4](oomp_normalized/presentation/modules/B5.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 69346418e1](https://github.com/Aptimex/FreeMS/tree/69346418e1ba09387d687231f7809b12851eacf6) · [Source manifest](../../config/part_details/oomp_project_github_aptimex_free_ms_esp32_d1_spix4_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [Aptimex/FreeMS](https://github.com/Aptimex/FreeMS). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_aptimex_free_ms_esp32_d1_spix4_current/original/upstream/1-README.md) · [2-README.md](../../config/part_details/oomp_project_github_aptimex_free_ms_esp32_d1_spix4_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Four six-pin headers share three signal lines on an ESP32 D1 Mini module. Each has a separate pulled-up select.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The upstream project identifies SPI. Check the firmware for signal assignments and confirm resistor values, which are labelled R.
<!-- catalogue-blocks:end -->

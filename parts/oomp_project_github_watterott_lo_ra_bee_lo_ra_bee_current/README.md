# LoRa-Bee_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **4 of 7 eligible references (57.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ANT0 | PAD-1.00-1.60 | PAD-1.00-1.60 | No supported OOMP component family could be inferred. |
| IC1 | RFM9XW | RFM9X | No supported OOMP component family could be inferred. |
| XBEE0 | XBEE-TP | XBEE_TP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/LoRa-Bee)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a427) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [lora](../../navigation/board_pattern/radio/lora/README.md) / [example_0008](../board_pattern_radio_lora/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="LoRa-Bee_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0451/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0939/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0374/README.md) |

[RFM9XW radio](#circuit-1) | [Host interface](#circuit-2) | [Antenna pad](#circuit-3)

<a name="circuit-1"></a>
### RFM9XW radio · IC1 · RFM9XW

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RFM9XW radio · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a427&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [radio](../../navigation/functional_block/radio/README.md) / [transceiver](../../navigation/functional_block/radio/transceiver/README.md) / [example_0004](../functional_block_radio_transceiver/example/example_0004/README.md)<br>↳ Local bypass · C1 100n · +3V3 to GND<br>↳ Local bypass · C2 4u7 · +3V3 to GND | IC1 RFM9XW (unmatched) · [C1 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [R1 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R2 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-2"></a>
### Host interface · XBEE0 · XBEE-TP

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Host interface · XBEE0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a427&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [example_0005](../functional_block_connector_spi/example/example_0005/README.md) | XBEE0 XBEE-TP (unmatched) |

<a name="circuit-3"></a>
### Antenna pad · ANT0 · PAD-1.00-1.60

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Antenna pad · ANT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a427&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rf](../../navigation/functional_block/connector/rf/README.md) / [example_0024](../functional_block_connector_rf/example/example_0024/README.md) | ANT0 PAD-1.00-1.60 (unmatched) |

### Circuit diagrams

[RFM9XW radio](oomp_normalized/presentation/modules/B1.svg) · [Host interface](oomp_normalized/presentation/modules/B2.svg) · [Antenna pad](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg)

[Source at e520d4ac8d](https://github.com/watterott/LoRa-Bee/tree/e520d4ac8d24058840262bbb1070fae3bd5c81a2) · [Source manifest](../../config/part_details/oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [watterott/LoRa-Bee](https://github.com/watterott/LoRa-Bee). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An RFM9XW radio connects to an XBee-style host interface over SPI with a separate antenna pad.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 45 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the fitted radio variant and antenna before use.
<!-- catalogue-blocks:end -->

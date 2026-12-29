# Hardware/SparkFun_MOSFET_Power_Control_Kit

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

OOMP matched **2 of 8 eligible references (25.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| JP2 | M03JST-PTH | JST-3-PTH | No supported OOMP component family could be inferred. |
| JP4 | M03SCREW | SCREWTERMINAL-3.5MM-3 | No supported OOMP component family could be inferred. |
| JP8 | M02JST-PTH-2 | JST-2-PTH | No supported OOMP component family could be inferred. |
| Q1 | RFP30N6LE | TO220V | Component family was inferred, but package size was not. |
| R1 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MOSFET_Power_Control_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mosfet_power_control_kit_spark_fun_mosfet_power_control_kit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [mosfet](../../navigation/board_pattern/drive/mosfet/README.md) / [example_0003](../board_pattern_drive_mosfet/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun MOSFET Power Control Kit modules">](oomp_normalized/presentation/module_square.svg)

[MOSFET](#circuit-1) | [Rail bias](#circuit-2) | [Contact](#circuit-3) | [Power and data · JST](#circuit-4) | [Power header](#circuit-5) | [Power and data header](#circuit-6)

<a name="circuit-1"></a>
### MOSFET · Q1 · RFP30N6LE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MOSFET · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [mosfet](../../navigation/functional_block/drive/mosfet/README.md) / [example_0001](../functional_block_drive_mosfet/example/example_0001/README.md) | Q1 RFP30N6LE (unmatched) |

<a name="circuit-2"></a>
### Rail bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1901](../functional_block_analog_rail_bias/example/example_1901/README.md) | R1 10K (unmatched) |

<a name="circuit-3"></a>
### Contact · M023.5MM · M03SCREW

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Contact · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0420](../functional_block_connector_contact/example/example_0420/README.md) | JP1 M023.5MM (unmatched) |
| [B6 · Contact · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0423](../functional_block_connector_contact/example/example_0423/README.md) | JP4 M03SCREW (unmatched) |

<a name="circuit-4"></a>
### Power and data · JST · 2 pads · 2 mm · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data · JST · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0421](../functional_block_connector_contact/example/example_0421/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/2_mm/README.md) | JP8 M02JST-PTH-2 (unmatched) |
| [B5 · Power and data · JST · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0422](../functional_block_connector_contact/example/example_0422/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/2_mm/README.md) | JP2 M03JST-PTH (unmatched) |

<a name="circuit-5"></a>
### Power header · JP3 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2732](../functional_block_connector_header/example/example_2732/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-6"></a>
### Power and data header · JP5 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d751e2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2733](../functional_block_connector_header/example/example_2733/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP5 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 20 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

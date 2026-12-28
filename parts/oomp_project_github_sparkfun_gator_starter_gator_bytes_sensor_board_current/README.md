# Hardware/gatorBytes_Sensor_board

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

OOMP matched **4 of 7 eligible references (57.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 85 other references. The PCB contains 85 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R8 | 1 | [`electronic_resistor_0603_200_ohm`](https://oom.lt/electronic_resistor_0603_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | XZM2CRKM2DGFBB45SCCB | PLCC4SMDLED | Component family was inferred, but package size was not. |
| U2 | LIGHT_SENSORTEMT6000 | TEMT6000 | No supported OOMP component family could be inferred. |
| U3 | MCP9700TT | SOT23-3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_starter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_starter_gator_bytes_sensor_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [example_0047](../board_pattern_sensor_breakout/example/example_0047/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="gator Bytes Sensor board modules">](oomp_normalized/presentation/module_square.svg)

[Optical sensor](#circuit-1) | [Rgb led](#circuit-2) | [Environmental sensor](#circuit-3) | [Contact](#circuit-4)

<a name="circuit-1"></a>
### Optical sensor · U2 · LIGHT_SENSORTEMT6000

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Optical sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [temt6000](../../navigation/functional_block/sensor/optical/temt6000/README.md) / [example_0003](../functional_block_sensor_optical_temt6000/example/example_0003/README.md) | U2 LIGHT_SENSORTEMT6000 (unmatched) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Rgb led · D1 · XZM2CRKM2DGFBB45SCCB

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rgb led · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0009](../functional_block_indicator_rgb_led/example/example_0009/README.md) | D1 XZM2CRKM2DGFBB45SCCB (unmatched) · [R8 200](https://oom.lt/electronic_resistor_0603_200_ohm) · [R10 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

<a name="circuit-3"></a>
### Environmental sensor · U3 · MCP9700TT

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Environmental sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [mcp9700](../../navigation/functional_block/sensor/environmental/mcp9700/README.md) / [example_0002](../functional_block_sensor_environmental_mcp9700/example/example_0002/README.md) | U3 MCP9700TT (unmatched) |

<a name="circuit-4"></a>
### Contact · 7 × TAB_GATOR_MINI · 5 × GATOR

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Contact · U$10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0353](../functional_block_connector_contact/example/example_0353/README.md) | U$10 GATOR (unmatched) |
| [B5 · Contact · U$14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0355](../functional_block_connector_contact/example/example_0355/README.md) | U$14 GATOR (unmatched) |
| [B6 · Contact · U$15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0356](../functional_block_connector_contact/example/example_0356/README.md) | U$15 GATOR (unmatched) |
| [B7 · Contact · U$23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0357](../functional_block_connector_contact/example/example_0357/README.md) | U$23 GATOR (unmatched) |
| [B8 · Contact · U$24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0358](../functional_block_connector_contact/example/example_0358/README.md) | U$24 GATOR (unmatched) |
| [B9 · Contact · U$11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0359](../functional_block_connector_contact/example/example_0359/README.md) | U$11 TAB_GATOR_MINI (unmatched) |
| [B10 · Contact · U$12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0354](../functional_block_connector_contact/example/example_0354/README.md) | U$12 TAB_GATOR_MINI (unmatched) |
| [B11 · Contact · U$19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0359](../functional_block_connector_contact/example/example_0359/README.md) | U$19 TAB_GATOR_MINI (unmatched) |
| [B12 · Contact · U$22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0354](../functional_block_connector_contact/example/example_0354/README.md) | U$22 TAB_GATOR_MINI (unmatched) |
| [B13 · Contact · U$25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0354](../functional_block_connector_contact/example/example_0354/README.md) | U$25 TAB_GATOR_MINI (unmatched) |
| [B14 · Contact · U$26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0359](../functional_block_connector_contact/example/example_0359/README.md) | U$26 TAB_GATOR_MINI (unmatched) |
| [B15 · Contact · U$35](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a26beb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0354](../functional_block_connector_contact/example/example_0354/README.md) | U$35 TAB_GATOR_MINI (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U$23 accesses MCP9700 VO and U$24 accesses the TEMT6000 emitter with R11 to ground. U$10/15/14 reach red/green/blue via R8/10/9. Each full GATOR terminal maps one pin to two pads.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 34 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

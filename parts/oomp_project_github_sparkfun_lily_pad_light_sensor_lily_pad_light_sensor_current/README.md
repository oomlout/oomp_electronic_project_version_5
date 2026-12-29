# Hardware/LilyPad_Light_Sensor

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

OOMP matched **1 of 3 eligible references (33.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LIGHT2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| U1 | TEMT6000 | TEMT6000-SEN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Light_Sensor)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be8523) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_light_sensor_lily_pad_light_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [ambient_light](../../navigation/board_pattern/sensor/optical/ambient_light/README.md) / [example_0020](../board_pattern_sensor_optical_ambient_light/example/example_0020/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad Light Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Optical sensor](#circuit-1) | [Sew tabs](#circuit-2)

<a name="circuit-1"></a>
### Optical sensor · U1 · TEMT6000

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Optical sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be8523&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [temt6000](../../navigation/functional_block/sensor/optical/temt6000/README.md) / [example_0004](../functional_block_sensor_optical_temt6000/example/example_0004/README.md) | U1 TEMT6000 (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### Sew tabs · LIGHT+0 · SEWTAP6

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · LIGHT+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be8523&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0048](../functional_block_connector_sew_tab/example/example_0048/README.md) | LIGHT+0 SEWTAP6 (unmatched) · LIGHT-0 SEWTAP6 (unmatched) · LIGHTS0 SEWTAP6 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

TEMT6000 collector is on + and emitter on S with R1 to −. Same 10 kΩ load as 78439c with sew tabs and different supply names. BASE is unassigned.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 7 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

# Hardware/SparkFun_LilyPad_Tricolor-LED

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

OOMP matched **3 of 4 eligible references (75.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0603_200_ohm`](https://oom.lt/electronic_resistor_0603_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | XZM2CRKM2DGFBB45SCCB | PLCC4SMDLED | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Tri-Color_LED)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2838d1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_tri_color_led_spark_fun_lily_pad_tricolor_led_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0001](../board_pattern_lighting/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Lily Pad Tricolor LED modules">](oomp_normalized/presentation/module_square.svg)

[Sew tabs](#circuit-1) | [Resistor](#circuit-2) | [Rgb led](#circuit-3)

<a name="circuit-1"></a>
### Sew tabs · U$10 · SEWTAP6

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs · U$10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2838d1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0031](../functional_block_connector_sew_tab/example/example_0031/README.md) | U$10 SEWTAP6 (unmatched) · U$7 SEWTAP6 (unmatched) · U$8 SEWTAP6 (unmatched) · U$9 SEWTAP6 (unmatched) |

<a name="circuit-2"></a>
### Resistor · 2 × 100 · 200

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2838d1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0616](../functional_block_analog_resistor/example/example_0616/README.md) | [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B3 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2838d1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0617](../functional_block_analog_resistor/example/example_0617/README.md) | [R3 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B4 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2838d1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0618](../functional_block_analog_resistor/example/example_0618/README.md) | [R1 200](https://oom.lt/electronic_resistor_0603_200_ohm) |

<a name="circuit-3"></a>
### Rgb led · D2 · XZM2CRKM2DGFBB45SCCB

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rgb led · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2838d1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0002](../functional_block_indicator_rgb_led/example/example_0002/README.md) | D2 XZM2CRKM2DGFBB45SCCB (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 14 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

# Hardware/ProtoScrewShield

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

OOMP matched **0 of 11 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M083.5MM-8 | SCREWTERMINAL-3.5MM-8 | No supported OOMP component family could be inferred. |
| JP2 | M063.5MM-6 | SCREWTERMINAL-3.5MM-6 | No supported OOMP component family could be inferred. |
| JP3 | M04SCREW | SCREWTERMINAL-3.5MM-4 | No supported OOMP component family could be inferred. |
| JP4 | M083.5MM-8 | SCREWTERMINAL-3.5MM-8 | No supported OOMP component family could be inferred. |
| JP5 | M083.5MM-8 | SCREWTERMINAL-3.5MM-8 | No supported OOMP component family could be inferred. |
| JP6 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| R1 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | General | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD_NOHOLES | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ProtoScrewShield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_screw_shield_proto_screw_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [prototype_shield](../../navigation/board_pattern/prototype_shield/README.md) / [example_0002](../board_pattern_prototype_shield/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Proto Screw Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0135/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0157/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0056/README.md) |

[Activity](#circuit-1) | [Arduino shield](#circuit-2) | [Terminal](#circuit-3) | [Switch](#circuit-4) | [Reset](#circuit-5)

<a name="circuit-1"></a>
### Activity · LED1 · LED5MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0443](../functional_block_indicator_activity/example/example_0443/README.md) | LED1 LED5MM (unmatched) · R1 330 (unmatched) |

<a name="circuit-2"></a>
### Arduino shield · U1 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Arduino shield · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0034](../functional_block_connector_arduino/example/example_0034/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 ARDUINO_SHIELD (unmatched) |

<a name="circuit-3"></a>
### Terminal · 3 × M083.5MM-8 · M023.5MM + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Terminal · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0164](../functional_block_connector_terminal/example/example_0164/README.md) | JP6 M023.5MM (unmatched) |
| [B4 · Terminal · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0165](../functional_block_connector_terminal/example/example_0165/README.md) | JP3 M04SCREW (unmatched) |
| [B5 · Terminal · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0166](../functional_block_connector_terminal/example/example_0166/README.md) | JP2 M063.5MM-6 (unmatched) |
| [B6 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0167](../functional_block_connector_terminal/example/example_0167/README.md) | JP1 M083.5MM-8 (unmatched) |
| [B7 · Terminal · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0168](../functional_block_connector_terminal/example/example_0168/README.md) | JP4 M083.5MM-8 (unmatched) |
| [B8 · Terminal · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0169](../functional_block_connector_terminal/example/example_0169/README.md) | JP5 M083.5MM-8 (unmatched) |

<a name="circuit-4"></a>
### Switch · S2 · General

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0496](../functional_block_input_switch/example/example_0496/README.md) | S2 General (unmatched) |

<a name="circuit-5"></a>
### Reset · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6715&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0121](../functional_block_programming_reset/example/example_0121/README.md) | S1 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S2 grounds A5. The D13 indicator and RST switch serve different host lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B2) | Arduino prototyping rows | D0 to D13 and A0 to A5 accompany AREF, RST, VIN and the supply rails. |
<!-- catalogue-blocks:end -->

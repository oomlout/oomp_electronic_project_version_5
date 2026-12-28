# Hardware/SparkFun_Joystick_Shield_Kit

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

OOMP matched **0 of 7 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| S1 | SWITCH-MOMENTARY-212MM | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S2 | SWITCH-MOMENTARY-212MM | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S3 | SWITCH-MOMENTARY-212MM | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S4 | SWITCH-MOMENTARY-212MM | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S6 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD | No supported OOMP component family could be inferred. |
| U2 | JOYSTICK | JOYSTICK | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Joystick_Shield_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_joystick_shield_kit_spark_fun_joystick_shield_kit_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [joystick](../../navigation/board_pattern/input/joystick/README.md) / [example_0002](../board_pattern_input_joystick/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Joystick Shield Kit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0266/README.md) |

[Arduino shield](#circuit-1) | [Joystick](#circuit-2) | [Switch](#circuit-3) | [Reset](#circuit-4)

<a name="circuit-1"></a>
### Arduino shield · U1 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Arduino shield · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0026](../functional_block_connector_header_arduino/example/example_0026/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 ARDUINO_SHIELD (unmatched) |

<a name="circuit-2"></a>
### Joystick · U2 · JOYSTICK

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Joystick · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [example_0013](../functional_block_input_joystick/example/example_0013/README.md) | U2 JOYSTICK (unmatched) |

<a name="circuit-3"></a>
### Switch · 4 × SWITCH-MOMENTARY-212MM

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0577](../functional_block_input_switch/example/example_0577/README.md) | S1 SWITCH-MOMENTARY-212MM (unmatched) |
| [B4 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0578](../functional_block_input_switch/example/example_0578/README.md) | S2 SWITCH-MOMENTARY-212MM (unmatched) |
| [B5 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0579](../functional_block_input_switch/example/example_0579/README.md) | S3 SWITCH-MOMENTARY-212MM (unmatched) |
| [B6 · Switch · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0580](../functional_block_input_switch/example/example_0580/README.md) | S4 SWITCH-MOMENTARY-212MM (unmatched) |

<a name="circuit-4"></a>
### Reset · S6 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Reset · S6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fe888&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0167](../functional_block_programming_reset/example/example_0167/README.md) | S6 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 has horizontal and vertical dividers across 5V and GND. SEL and the four momentary switches return to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 46 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B1) | Joystick host | HORIZONTAL and VERTICAL reach U2 wipers. SEL and D3 through D6 take buttons. S6 reaches reset. |
<!-- catalogue-blocks:end -->

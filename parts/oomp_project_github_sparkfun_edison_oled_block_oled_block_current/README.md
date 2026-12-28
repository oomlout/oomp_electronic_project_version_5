# Hardware/oled_block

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

OOMP matched **15 of 20 eligible references (75.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_1206_4_7_micro_farad`](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| OLED1 | OLED0.66 | OLED-0.66-64X48 | Component family was inferred, but package size was not. |
| S1 | Button A | TACTILE_SWITCH_TALL | No supported OOMP component family could be inferred. |
| S2 | Button B | TACTILE_SWITCH_TALL | No supported OOMP component family could be inferred. |
| S3 | JOYSTICK_MINI | JOYSTICK_MINI | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_OLED_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=204a5f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_oled_block_oled_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [spi](../../navigation/board_pattern/display/spi/README.md) / [example_0001](../board_pattern_display_spi/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="oled block modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0143/README.md) · [UART](../interface_digital_uart/example/example_0068/README.md) · [USB data](../interface_digital_usb/example/example_0050/README.md) |

[Panel](#circuit-1) | [Joystick](#circuit-2) | [Switch](#circuit-3) | [Power header](#circuit-4) | [Edison](#circuit-5)

<a name="circuit-1"></a>
### Panel · OLED1 · OLED0.66

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · OLED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=204a5f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0021](../functional_block_display_panel_oled/example/example_0021/README.md) | OLED1 OLED0.66 (unmatched) · [R1 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) · SJ2 CS_SEL (unmatched) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C2 1uF X5R](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C3 1uF X5R](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 4.7uF/16V](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) · [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Joystick · S3 · JOYSTICK_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Joystick · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=204a5f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [example_0010](../functional_block_input_joystick/example/example_0010/README.md) | S3 JOYSTICK_MINI (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) · SJ4 JUMPER-PAD-2-NC_BY_TRACE (unmatched) · SJ5 JUMPER-PAD-2-NC_BY_TRACE (unmatched) · SJ6 JUMPER-PAD-2-NC_BY_TRACE (unmatched) · SJ7 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

<a name="circuit-3"></a>
### Switch · Button A · Button B

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=204a5f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0479](../functional_block_input_switch/example/example_0479/README.md) | S1 Button A (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ8 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |
| [B4 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=204a5f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0480](../functional_block_input_switch/example/example_0480/README.md) | S2 Button B (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

<a name="circuit-4"></a>
### Power header · JP1 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=204a5f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1542](../functional_block_connector_header/example/example_1542/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-5"></a>
### Edison · J1 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Edison · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=204a5f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0001](../functional_block_connector_host_edison/example/example_0001/README.md) | J1 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

OLED1 uses GP109/115, GP14 for D/C and GP15 for reset. SJ2 selects FS0 or FS1. Joystick and button inputs have separate series links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 151 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | System rail | Access Edison VSYS and ground shared with the display supply. |
<!-- catalogue-blocks:end -->

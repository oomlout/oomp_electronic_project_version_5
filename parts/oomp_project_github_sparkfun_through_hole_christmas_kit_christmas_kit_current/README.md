# Hardware/Christmas_Kit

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

OOMP matched **1 of 14 eligible references (7.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED1 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED2 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED3 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED4 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED5 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED6 | YELLOW | LED3MM | Component family was inferred, but package size was not. |
| LED7 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED8 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED9 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| LED10 | GREEN | LED5MM | Component family was inferred, but package size was not. |
| R1 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| U2 | ATTINY13DIP | DIP08 | No supported OOMP component family could be inferred. |
| U4 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Through-Hole_Christmas_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_through_hole_christmas_kit_christmas_kit_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [avr](../../navigation/board_pattern/lighting/avr/README.md) / [example_0001](../board_pattern_lighting_avr/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Christmas Kit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0638/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0251/README.md) |

[Parallel](#circuit-1) | [Microcontroller](#circuit-2) | [Power header](#circuit-3) | [Status](#circuit-4) | [Debug port](#circuit-5) | [Reset bias](#circuit-6)

<a name="circuit-1"></a>
### Parallel · 3 × GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Parallel · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [parallel](../../navigation/functional_block/indicator/parallel/README.md) / [example_0001](../functional_block_indicator_parallel/example/example_0001/README.md) | LED1 GREEN (unmatched) · LED9 GREEN (unmatched) · LED10 GREEN (unmatched) |
| [B2 · Parallel · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [parallel](../../navigation/functional_block/indicator/parallel/README.md) / [example_0002](../functional_block_indicator_parallel/example/example_0002/README.md) | LED2 GREEN (unmatched) · LED7 GREEN (unmatched) · LED8 GREEN (unmatched) |
| [B3 · Parallel · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [parallel](../../navigation/functional_block/indicator/parallel/README.md) / [example_0003](../functional_block_indicator_parallel/example/example_0003/README.md) | LED3 GREEN (unmatched) · LED4 GREEN (unmatched) · LED5 GREEN (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · U2 · ATTINY13DIP

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny13](../../navigation/functional_block/controller/microcontroller/attiny13/README.md) / [example_0001](../functional_block_controller_microcontroller_attiny13/example/example_0001/README.md) | U2 ATTINY13DIP (unmatched) |

<a name="circuit-3"></a>
### Power header · JP1 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0028](../functional_block_connector_power/example/example_0028/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-4"></a>
### Status · LED6 · YELLOW

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Status · LED6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0410](../functional_block_indicator_status/example/example_0410/README.md) | LED6 YELLOW (unmatched) |

<a name="circuit-5"></a>
### Debug port · U4 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Debug port · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0043](../functional_block_programming_debug_port/example/example_0043/README.md) | U4 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-6"></a>
### Reset bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=afccff&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0145](../functional_block_programming_reset_bias/example/example_0145/README.md) | R1 10K (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 shares MOSI, MISO and SCK with LED1, LED2 and yellow LED6 branches. JP1 carries supply and ground only.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Power rails | Exposes GND, VCC |
<!-- catalogue-blocks:end -->

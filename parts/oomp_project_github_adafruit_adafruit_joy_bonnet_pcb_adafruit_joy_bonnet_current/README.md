# Adafruit Joy Bonnet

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

OOMP matched **0 of 11 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JOY1 | JOYSTICK_ANALOG_XY | JOYSTICK_ANALOG_MINITHM | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_BONNETSMT | PI_BONNET_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW2 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW3 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW4 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW5 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW8 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U1 | ADS1015 | MSOP10 | No supported OOMP component family could be inferred. |
| UNK1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| UNK2 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Joy-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_joy_bonnet_pcb_adafruit_joy_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [joystick](../../navigation/board_pattern/input/joystick/README.md) / [adafruit](../../navigation/board_pattern/input/joystick/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Joy Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Connector](#connector-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Stick and ADC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [adafruit](../../navigation/functional_block/input/joystick/adafruit/README.md) / [adaf_a304ef](../../navigation/functional_block/input/joystick/adafruit/adaf_a304ef/README.md) | JOY1 JOYSTICK_ANALOG_XY (unmatched) · U1 ADS1015 (unmatched) |
| [B3 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef/README.md) | SW1 EVQQ (unmatched) |
| [B4 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef_b4](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef_b4/README.md) | SW2 EVQQ (unmatched) |
| [B5 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef_b5](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef_b5/README.md) | SW3 EVQQ (unmatched) |
| [B6 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef_b6](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef_b6/README.md) | SW4 EVQQ (unmatched) |
| [B7 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef_b7](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef_b7/README.md) | SW5 EVQQ (unmatched) |
| [B8 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef_b8](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef_b8/README.md) | SW8 EVQQ (unmatched) |
| [B9 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef_b9](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef_b9/README.md) | UNK1 KMR2 (unmatched) |
| [B10 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a304ef_b10](../../navigation/functional_block/input/switch/adafruit/adaf_a304ef_b10/README.md) | UNK2 KMR2 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/README.md) / [adaf_a304ef](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/adaf_a304ef/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNETSMT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

1 and 2 become UNK1 and UNK2. They ground PLAYER2 and PLAYER1 respectively. ADC ADDR, ALERT and AIN2/3 are unassigned.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 88 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B2) | Pi interface | SDA and SCL reach U1. Eight buttons ground host inputs. BCLK, LRCLK and DIN have no audio peer. |
<!-- catalogue-blocks:end -->

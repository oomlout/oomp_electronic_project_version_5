# hardware/Large Digit Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_speed_trap_large_digit_shield_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **1 of 4 eligible references (25.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 7 footprints. The last render placed 1 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| J2 | Power | COMPUTER-PERIPHERAL-POWER-RA | No supported OOMP component family could be inferred. |
| JP1 | LIDAR | JST-4-PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Speed_Trap)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce27df) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_speed_trap_large_digit_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [display](../../navigation/board_pattern/passive_adapter/display/README.md) / [sparkfun](../../navigation/board_pattern/passive_adapter/display/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Large Digit Shield modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Digit signals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce27df&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ce27df](../../navigation/functional_block/connector/header/sparkfun/spar_ce27df/README.md) | [JP2 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B2 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce27df&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/header/arduino/sparkfun/README.md) / [spar_ce27df](../../navigation/functional_block/connector/header/arduino/sparkfun/spar_ce27df/README.md) | J1 ARDUINO_R3_SHIELD (unmatched) |
| [B3 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce27df&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_ce27df](../../navigation/functional_block/connector/jst/sparkfun/spar_ce27df/README.md) | JP1 LIDAR (unmatched) |
| [B4 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce27df&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_ce27df](../../navigation/functional_block/connector/power/sparkfun/spar_ce27df/README.md) | J2 Power (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CLOCK, ENABLE and SER_OUT go directly from the Uno to JP2. J2 supplies a separate 12V contact. JP1 carries a parallel I²C branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 45 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | Digit signals | Pins 2 to 4 carry CLOCK, ENABLE and SER_OUT. J2 provides 12V and shares 5V and GND. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B2) | Display host | D5, D6 and D7 reach JP2. SCL and SDA pass to the LIDAR socket JP1. |
<!-- catalogue-blocks:end -->

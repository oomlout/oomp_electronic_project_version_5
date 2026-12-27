# hardware/OR/logicBlocks-OR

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

OOMP matched **5 of 9 eligible references (55.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_499000_ohm`](https://oom.lt/electronic_resistor_0402_499000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | INPUT | 1X03-SMD-FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | INPUT | 1X03-SMD-FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP9 | M03SMD_RA_MALE_POST | 1X03_SMD_RA_MALE_POST | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | 7432SE | SOT353 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LogicBlocks)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7b816) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_logic_blocks_logic_blocks_or_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [logic](../../navigation/board_pattern/logic/README.md) / [or](../../navigation/board_pattern/logic/or/README.md) / [sparkfun](../../navigation/board_pattern/logic/or/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="logic Blocks OR modules">](oomp_normalized/presentation/module_square.svg)

[Logic](#logic-blocks) | [Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · OR gate](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7b816&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [or](../../navigation/functional_block/logic/or/README.md) / [sparkfun](../../navigation/functional_block/logic/or/sparkfun/README.md) / [spar_e7b816](../../navigation/functional_block/logic/or/sparkfun/spar_e7b816/README.md) | U1 7432SE (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7b816&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/sparkfun/README.md) / [spar_e7b816](../../navigation/functional_block/analog/rc_filter/sparkfun/spar_e7b816/README.md) | [R2 499k](https://oom.lt/electronic_resistor_0402_499000_ohm) · [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7b816&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_e7b816](../../navigation/functional_block/indicator/activity/sparkfun/spar_e7b816/README.md) | [LED1 YELLOW](https://oom.lt/electronic_led_1206_yellow) · [R1 200](https://oom.lt/electronic_resistor_0402_200_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Logic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7b816&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [logic](../../navigation/functional_block/connector/header/logic/README.md) / [sparkfun](../../navigation/functional_block/connector/header/logic/sparkfun/README.md) / [spar_e7b816](../../navigation/functional_block/connector/header/logic/sparkfun/spar_e7b816/README.md) | JP1 INPUT (unmatched) |
| [B5 · Logic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7b816&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [logic](../../navigation/functional_block/connector/header/logic/README.md) / [sparkfun](../../navigation/functional_block/connector/header/logic/sparkfun/README.md) / [spar_e7b816_b5](../../navigation/functional_block/connector/header/logic/sparkfun/spar_e7b816_b5/README.md) | JP2 INPUT (unmatched) |
| [B6 · Logic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7b816&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [logic](../../navigation/functional_block/connector/header/logic/README.md) / [sparkfun](../../navigation/functional_block/connector/header/logic/sparkfun/README.md) / [spar_e7b816_b6](../../navigation/functional_block/connector/header/logic/sparkfun/spar_e7b816_b6/README.md) | JP9 M03SMD_RA_MALE_POST (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Single SOT353 gate. Y feeds LED1 before the 499k series resistor. JP9 takes the filtered node. Verify the specific gate variant.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 24 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Logic A | Pin 2 feeds U1 A. Pins 1 and 3 carry VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Logic B | Pin 2 feeds U1 B. Pins 1 and 3 carry VCC and GND. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B6) | Logic Y | Pin 2 takes filtered Y via R2. Pins 1 and 3 carry VCC and GND. |
<!-- catalogue-blocks:end -->

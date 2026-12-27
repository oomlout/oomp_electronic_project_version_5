# Hardware/Fabrickit-Bare-Brick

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

OOMP matched **1 of 7 eligible references (14.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 6 other references. The PCB contains 10 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1 | 1 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | FKIT-RIBBON_CONNECTOR-2MM_L_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_L | No supported OOMP component family could be inferred. |
| J2 | FKIT-RIBBON_CONNECTOR-2MM_L_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_L | No supported OOMP component family could be inferred. |
| J3 | FKIT-RIBBON_CONNECTOR-2MM_R_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_R | No supported OOMP component family could be inferred. |
| J4 | FKIT-RIBBON_CONNECTOR-2MM_R_REV2 | FKIT-RIBBON_CONNECTOR_03_2MM_R | No supported OOMP component family could be inferred. |
| LED2 | LED-3MM-NO_SILK | LED3MM-NS | Component family was inferred, but package size was not. |
| R1 | RESISTOR0603 | 0603-RES | The component value could not be normalized into an OOMP ID. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Fabrickit_LED_Brick)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_fabrickit_led_brick_fabrickit_bare_brick_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mixed](../../navigation/board_pattern/mixed/README.md) / [sparkfun](../../navigation/board_pattern/mixed/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Fabrickit Bare Brick modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_f28da1](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_f28da1/README.md) | R1 RESISTOR0603 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_f28da1](../../navigation/functional_block/connector/contact/sparkfun/spar_f28da1/README.md) | J1 FKIT-RIBBON_CONNECTOR-2MM_L_REV2 (unmatched) |
| [B3 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_f28da1](../../navigation/functional_block/connector/contact/sparkfun/spar_f28da1/README.md) | J2 FKIT-RIBBON_CONNECTOR-2MM_L_REV2 (unmatched) |
| [B4 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_f28da1_b4](../../navigation/functional_block/connector/contact/sparkfun/spar_f28da1_b4/README.md) | J3 FKIT-RIBBON_CONNECTOR-2MM_R_REV2 (unmatched) |
| [B5 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_f28da1_b4](../../navigation/functional_block/connector/contact/sparkfun/spar_f28da1_b4/README.md) | J4 FKIT-RIBBON_CONNECTOR-2MM_R_REV2 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_f28da1](../../navigation/functional_block/indicator/status/sparkfun/spar_f28da1/README.md) | [LED1 LED](https://oom.lt/electronic_led_1206) |
| [B7 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f28da1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_f28da1_b7](../../navigation/functional_block/indicator/status/sparkfun/spar_f28da1_b7/README.md) | LED2 LED-3MM-NO_SILK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 18 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

# Hardware/LilyPad-E-Sewing-Kit_v15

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

OOMP matched **6 of 10 eligible references (60.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1, LED2, LED3 | 3 | [`electronic_led_1206_white`](https://oom.lt/electronic_led_1206_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_150_ohm`](https://oom.lt/electronic_resistor_0603_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 20mm coincell | BATTCON_20MM_4LEGS | No supported OOMP component family could be inferred. |
| S1 | S1 | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | SWITCH-MOMENTARY-2SMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S3 | S3 | AYZ0202 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_E-Sewing_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_e_sewing_kit_lily_pad_e_sewing_kit_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [sewable](../../navigation/board_pattern/lighting/sewable/README.md) / [sparkfun](../../navigation/board_pattern/lighting/sewable/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Pad E Sewing Kit modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Battery](#battery-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_8d5501/README.md) | BATB-0 SEWTAP6 (unmatched) · BATB-2 SEWTAP6 (unmatched) · BATT+0 SEWTAP6 (unmatched) · BATT+2 SEWTAP6 (unmatched) · LED+1 SEWTAP6 (unmatched) · LED+2 SEWTAP6 (unmatched) · LED+3 SEWTAP6 (unmatched) · LED-1 SEWTAP6 (unmatched) · LED-2 SEWTAP6 (unmatched) · LED-3 SEWTAP6 (unmatched) · BUTTON-0 SEWTAP8 (unmatched) · BUTTONS0 SEWTAP8 (unmatched) · SLIDEOFF0 SEWTAP8 (unmatched) · SLIDEON0 SEWTAP8 (unmatched) |
| [B6 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501/README.md) | MB+0 MOUSE-BITE-12_HOLES (unmatched) |
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b7](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b7/README.md) | MB-0 MOUSE-BITE-12_HOLES (unmatched) |
| [B8 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501/README.md) | MB1 MOUSE-BITE-12_HOLES (unmatched) |
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b9](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b9/README.md) | MB10 MOUSE-BITE-12_HOLES (unmatched) |
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501/README.md) | MB2 MOUSE-BITE-12_HOLES (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b11](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b11/README.md) | MB3 MOUSE-BITE-12_HOLES (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b9](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b9/README.md) | MB4 MOUSE-BITE-12_HOLES (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b9](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b9/README.md) | MB5 MOUSE-BITE-12_HOLES (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b7](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b7/README.md) | MB6 MOUSE-BITE-12_HOLES (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b7](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b7/README.md) | MB7 MOUSE-BITE-12_HOLES (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b7](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b7/README.md) | MB8 MOUSE-BITE-12_HOLES (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_8d5501_b11](../../navigation/functional_block/connector/contact/sparkfun/spar_8d5501_b11/README.md) | MB9 MOUSE-BITE-12_HOLES (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/indicator/activity/sparkfun/spar_8d5501/README.md) | [LED1 WHITE](https://oom.lt/electronic_led_1206_white) · [R1 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_8d5501_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_8d5501_b3/README.md) | [LED2 WHITE](https://oom.lt/electronic_led_1206_white) · [R2 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_8d5501_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_8d5501_b3/README.md) | [LED3 WHITE](https://oom.lt/electronic_led_1206_white) · [R3 150](https://oom.lt/electronic_resistor_0603_150_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_8d5501/README.md) | BAT1 20mm coincell (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/input/switch/sparkfun/spar_8d5501/README.md) | S3 S3 (unmatched) |
| [B19 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8d5501_b19](../../navigation/functional_block/input/switch/sparkfun/spar_8d5501_b19/README.md) | S2 SWITCH-MOMENTARY-2SMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_8d5501](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_8d5501/README.md) | S1 S1 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Panel has open cut strokes and breakaway contacts. S1 switches coin power. BUTTON-0 is VCC. S2 feeds LED1 and S3 feeds LED2/3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 51 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

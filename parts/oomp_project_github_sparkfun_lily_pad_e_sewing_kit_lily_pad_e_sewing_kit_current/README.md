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
| S1 | S1 | AYZ0202 | check pole mapping |
| S2 | SWITCH-MOMENTARY-2SMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S3 | S3 | AYZ0202 | check pole mapping |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_E-Sewing_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_e_sewing_kit_lily_pad_e_sewing_kit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0022](../board_pattern_lighting/example/example_0022/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad E Sewing Kit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0454/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0507/README.md) |

[Sew tabs](#circuit-1) | [Activity](#circuit-2) | [Coin cell](#circuit-3) | [Contact](#circuit-4) | [Switch](#circuit-5) | [Input switch](#circuit-6)

<a name="circuit-1"></a>
### Sew tabs · BATB-0 · SEWTAP6

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs · BATB-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0043](../functional_block_connector_sew_tab/example/example_0043/README.md) | BATB-0 SEWTAP6 (unmatched) · BATB-2 SEWTAP6 (unmatched) · BATT+0 SEWTAP6 (unmatched) · BATT+2 SEWTAP6 (unmatched) · LED+1 SEWTAP6 (unmatched) · LED+2 SEWTAP6 (unmatched) · LED+3 SEWTAP6 (unmatched) · LED-1 SEWTAP6 (unmatched) · LED-2 SEWTAP6 (unmatched) · LED-3 SEWTAP6 (unmatched) · BUTTON-0 SEWTAP8 (unmatched) · BUTTONS0 SEWTAP8 (unmatched) · SLIDEOFF0 SEWTAP8 (unmatched) · SLIDEON0 SEWTAP8 (unmatched) |

<a name="circuit-2"></a>
### Activity · 3 × WHITE

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0691](../functional_block_indicator_activity/example/example_0691/README.md) | [LED1 WHITE](https://oom.lt/electronic_led_1206_white) · [R1 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B3 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0692](../functional_block_indicator_activity/example/example_0692/README.md) | [LED2 WHITE](https://oom.lt/electronic_led_1206_white) · [R2 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B4 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0692](../functional_block_indicator_activity/example/example_0692/README.md) | [LED3 WHITE](https://oom.lt/electronic_led_1206_white) · [R3 150](https://oom.lt/electronic_resistor_0603_150_ohm) |

<a name="circuit-3"></a>
### Coin cell · BAT1 · 20mm coincell

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0031](../functional_block_battery_coin_cell/example/example_0031/README.md) | BAT1 20mm coincell (unmatched) |

<a name="circuit-4"></a>
### Contact · 12 × MOUSE-BITE-12_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Contact · MB+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0331](../functional_block_connector_contact/example/example_0331/README.md) | MB+0 MOUSE-BITE-12_HOLES (unmatched) |
| [B7 · Contact · MB-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0333](../functional_block_connector_contact/example/example_0333/README.md) | MB-0 MOUSE-BITE-12_HOLES (unmatched) |
| [B8 · Contact · MB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0331](../functional_block_connector_contact/example/example_0331/README.md) | MB1 MOUSE-BITE-12_HOLES (unmatched) |
| [B9 · Contact · MB10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0334](../functional_block_connector_contact/example/example_0334/README.md) | MB10 MOUSE-BITE-12_HOLES (unmatched) |
| [B10 · Contact · MB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0331](../functional_block_connector_contact/example/example_0331/README.md) | MB2 MOUSE-BITE-12_HOLES (unmatched) |
| [B11 · Contact · MB3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0332](../functional_block_connector_contact/example/example_0332/README.md) | MB3 MOUSE-BITE-12_HOLES (unmatched) |
| [B12 · Contact · MB4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0334](../functional_block_connector_contact/example/example_0334/README.md) | MB4 MOUSE-BITE-12_HOLES (unmatched) |
| [B13 · Contact · MB5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0334](../functional_block_connector_contact/example/example_0334/README.md) | MB5 MOUSE-BITE-12_HOLES (unmatched) |
| [B14 · Contact · MB6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0333](../functional_block_connector_contact/example/example_0333/README.md) | MB6 MOUSE-BITE-12_HOLES (unmatched) |
| [B15 · Contact · MB7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0333](../functional_block_connector_contact/example/example_0333/README.md) | MB7 MOUSE-BITE-12_HOLES (unmatched) |
| [B16 · Contact · MB8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0333](../functional_block_connector_contact/example/example_0333/README.md) | MB8 MOUSE-BITE-12_HOLES (unmatched) |
| [B17 · Contact · MB9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0332](../functional_block_connector_contact/example/example_0332/README.md) | MB9 MOUSE-BITE-12_HOLES (unmatched) |

<a name="circuit-5"></a>
### Switch · S3 · SWITCH-MOMENTARY-2SMD

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0597](../functional_block_input_switch/example/example_0597/README.md) | [S3 S3](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |
| [B19 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0598](../functional_block_input_switch/example/example_0598/README.md) | S2 SWITCH-MOMENTARY-2SMD (unmatched) |

<a name="circuit-6"></a>
### Input switch · S1 · S1

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d5501&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0033](../functional_block_power_supply_input_switch/example/example_0033/README.md) | [S1 S1](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Panel has open cut strokes and breakaway contacts. S1 switches coin power. BUTTON-0 is VCC. S2 feeds LED1 and S3 feeds LED2/3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 51 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

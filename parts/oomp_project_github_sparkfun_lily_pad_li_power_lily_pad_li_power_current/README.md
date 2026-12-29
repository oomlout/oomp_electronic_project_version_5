# Hardware/LilyPad_LiPower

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

OOMP matched **7 of 12 eligible references (58.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C10 | 47uF | EIA3528-21 | Component family was inferred, but package size was not. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| L1 | 22uH | CR54 | Component family was inferred, but package size was not. |
| U1 | NCP1400-5V | SOT23-5 | No supported OOMP component family could be inferred. |
| UNK100MA0 | PTC | PTC-1206 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_LiPower)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_li_power_lily_pad_li_power_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [boost](../../navigation/board_pattern/power/converter/boost/README.md) / [example_0009](../board_pattern_power_converter_boost/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad Li Power modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0774/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0859/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0581/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0758/README.md) |

[Switching converter](#circuit-1) | [Sew tabs](#circuit-2) | [Activity](#circuit-3) | [Power · JST](#circuit-4) | [Input switch](#circuit-5) | [Overcurrent](#circuit-6) | [Series diode](#circuit-7)

<a name="circuit-1"></a>
### Switching converter · U1 · NCP1400-5V

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [ncp1400](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1400/README.md) / [example_0002](../functional_block_power_supply_switching_converter_boost_ncp1400/example/example_0002/README.md)<br>↳ Output bypass · C10 47uF · Net-(C10-+) to GND<br>↳ Output bypass · C2 0.1uF · Net-(C10-+) to GND | U1 NCP1400-5V (unmatched) · L1 22uH (unmatched) · [D2 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C11 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C10 47uF (unmatched) |

<a name="circuit-2"></a>
### Sew tabs · U$1 · SEWTAP10

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0054](../functional_block_connector_sew_tab/example/example_0054/README.md) | U$1 SEWTAP10 (unmatched) · U$2 SEWTAP10 (unmatched) · U$3 SEWTAP10 (unmatched) · U$4 SEWTAP10 (unmatched) · U$5 SEWTAP10 (unmatched) |

<a name="circuit-3"></a>
### Activity · LED1 · Red

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0928](../functional_block_indicator_activity/example/example_0928/README.md) | [LED1 Red](https://oom.lt/electronic_led_1206_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0078](../functional_block_connector_battery/example/example_0078/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 LiPo (unmatched) |

<a name="circuit-5"></a>
### Input switch · S1 · AYZ0202

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0039](../functional_block_power_supply_input_switch/example/example_0039/README.md) | [S1 AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-6"></a>
### Overcurrent · UNK100MA0 · PTC

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Overcurrent · UNK100MA0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0081](../functional_block_protection_overcurrent/example/example_0081/README.md) | UNK100MA0 PTC (unmatched) |

<a name="circuit-7"></a>
### Series diode · D1 · MBRA140

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Series diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [example_0009](../functional_block_protection_series_diode/example/example_0009/README.md) | [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D1 points from C to JP1 positive. S1 feeds B and L1. PTC 100MA becomes UNK100MA0 between boost output and +.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

# Hardware/Lilypad_Power_Supply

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

OOMP matched **6 of 11 eligible references (54.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | AAA | BATTERY-AAA | No supported OOMP component family could be inferred. |
| C10 | 68uF | EIA3528-21 | Component family was inferred, but package size was not. |
| F1 | PTC 5V/500mA | PTC-1206 | No supported OOMP component family could be inferred. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| U1 | NCP1402-5V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Power_Supply)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_power_supply_lilypad_power_supply_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [boost](../../navigation/board_pattern/power/converter/boost/README.md) / [example_0010](../board_pattern_power_converter_boost/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lilypad Power Supply modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0792/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0883/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0601/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0783/README.md) |

[Switching converter](#circuit-1) | [Sew tabs](#circuit-2) | [Indicator](#circuit-3) | [Holder](#circuit-4) | [Load switch](#circuit-5) | [Overcurrent](#circuit-6) | [Test contacts](#circuit-7)

<a name="circuit-1"></a>
### Switching converter · U1 · NCP1402-5V

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [ncp1402](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/README.md) / [example_0002](../functional_block_power_supply_switching_converter_boost_ncp1402/example/example_0002/README.md)<br>↳ Output bypass · C10 68uF · 5V to GND<br>↳ Output bypass · C2 0.1uF · 5V to GND | U1 NCP1402-5V (unmatched) · L1 47uH (unmatched) · [D2 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C11 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · C10 68uF (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Sew tabs · U$1 · SEWTAP10

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0055](../functional_block_connector_sew_tab/example/example_0055/README.md) | U$1 SEWTAP10 (unmatched) · U$2 SEWTAP10 (unmatched) · U$4 SEWTAP10 (unmatched) · U$5 SEWTAP10 (unmatched) |

<a name="circuit-3"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0357](../functional_block_indicator_status_power/example/example_0357/README.md) | [LED1 Red](https://oom.lt/electronic_led_1206_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Holder · BAT1 · AAA

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Holder · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [example_0009](../functional_block_battery_holder/example/example_0009/README.md) | BAT1 AAA (unmatched) |

<a name="circuit-5"></a>
### Load switch · S1 · AYZ0202

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Load switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0028](../functional_block_power_supply_load_switch/example/example_0028/README.md) | [S1 AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-6"></a>
### Overcurrent · F1 · PTC 5V/500mA

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0084](../functional_block_protection_overcurrent/example/example_0084/README.md) | F1 PTC 5V/500mA (unmatched) |

<a name="circuit-7"></a>
### Test contacts · TP1 · TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1159](../functional_block_test_contact/example/example_1159/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

BAT1 PWR@1 reaches S1 and TP1. GND@1 returns to ground. S1 feeds RAW. EN joins OUT. F1 feeds U$1 after LED1. The v18 revision explicitly replaces NCP1400 and 22uH with NCP1402 and 47uH despite old markings.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 34 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+` | polarity | 2 | B6, B2 | 4.21 |
| `5V` | control, supply | 7 | B1, B6, B3 | 24.26 |
| `BATT-INPUT` | supply | 4 | B4, B5, B7 | 38.31 |
| `GND` | return | 9 | B4, B1, B3, B2 | 83.99 |
| `Net-(L1-1)` | switch_node | 3 | B1 | 6.37 |
| `RAW` | supply | 4 | B1, B5 | 28.65 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

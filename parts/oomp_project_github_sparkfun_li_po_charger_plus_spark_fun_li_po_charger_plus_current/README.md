# Hardware/SparkFun_LiPo_Charger_Plus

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

OOMP matched **14 of 19 eligible references (73.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1 | 1 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J2 | USB_C16PIN | USB-C-16P | Component family was inferred, but package size was not. |
| R5 | PROG | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R7 | THERM | AXIAL-0.3 | Component family was inferred, but package size was not. |
| U1 | MCP73833 | DFN-10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LiPo_Charger_Plus)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0005](../board_pattern_power_battery_charger/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Li Po Charger Plus modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0123/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0144/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0143/README.md) |

[Charger](#circuit-1) | [Charge program](#circuit-2) | [Temperature sense](#circuit-3) | [Activity](#circuit-4) | [USB](#circuit-5) | [Power · JST](#circuit-6) | [Power header](#circuit-7) | [USB](#circuit-8)

<a name="circuit-1"></a>
### Charger · U1 · MCP73833

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73833](../../navigation/functional_block/battery/charger/mcp73833/README.md) / [example_0002](../functional_block_battery_charger_mcp73833/example/example_0002/README.md)<br>↳ Local bypass · C1 10uF · VDD to GND<br>↳ Local bypass · C2 10uF · V_BATT to GND | U1 MCP73833 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-2"></a>
### Charge program · R4 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge program · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0020](../functional_block_battery_charge_program/example/example_0020/README.md) | [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · R5 PROG (unmatched) |

<a name="circuit-3"></a>
### Temperature sense · R6 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Temperature sense · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [temperature_sense](../../navigation/functional_block/battery/temperature_sense/README.md) / [example_0008](../functional_block_battery_temperature_sense/example/example_0008/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · R7 THERM (unmatched) |

<a name="circuit-4"></a>
### Activity · GREEN · RED + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0435](../functional_block_indicator_activity/example/example_0435/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 1.5k](https://oom.lt/electronic_resistor_0603_1500_ohm) |
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0436](../functional_block_indicator_activity/example/example_0436/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1.5k](https://oom.lt/electronic_resistor_0603_1500_ohm) |
| [B6 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0437](../functional_block_indicator_activity/example/example_0437/README.md) | [D3 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R1 1.5k](https://oom.lt/electronic_resistor_0603_1500_ohm) |

<a name="circuit-5"></a>
### USB · 2 × 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · USB · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [example_0016](../functional_block_communication_usb_cc_pulldown/example/example_0016/README.md) | [R8 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B8 · USB · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [example_0017](../functional_block_communication_usb_cc_pulldown/example/example_0017/README.md) | [R9 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-6"></a>
### Power · JST · J1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0043](../functional_block_connector_battery/example/example_0043/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 JST_2MM_MALE (unmatched) |

<a name="circuit-7"></a>
### Power header · J3 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1582](../functional_block_connector_header/example/example_1582/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J3 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### USB · J2 · USB_C16PIN

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0211](../functional_block_connector_usb/example/example_0211/README.md) | J2 USB_C16PIN (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1.2 carries V_BATT and .1 GND. J3 reverses that order. Red D1 reports PG, yellow D3 STAT1 and green D2 STAT2. J2 data pads have no assigned groups. Each CC line has its own ground return. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 63 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 22 | B1, B9, B11, B10, B2, B3, B7, B8 | 0.00 |
| `PG` | control | 2 | B5, B1 | 7.65 |
| `PROG` | control | 3 | B2, B1 | 5.79 |
| `STAT1` | control | 2 | B6, B1 | 2.66 |
| `STAT2` | control | 2 | B4, B1 | 2.56 |
| `THERM` | control | 3 | B3, B1 | 15.85 |
| `VDD` | supply | 8 | B1, B5, B4, B6, B11 | 41.64 |
| `V_BATT` | supply | 5 | B1, B9, B10 | 20.42 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

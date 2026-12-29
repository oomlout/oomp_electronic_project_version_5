# Hardware/SparkFun_Lipo_Charger_Basic-microUSB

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

OOMP matched **8 of 11 eligible references (72.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D11 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | JST | JST-2-SMD | No supported OOMP component family could be inferred. |
| R1 | RESISTORPTH-1/4W-VERT-KIT | AXIAL-0.1EZ | Component family was inferred, but package size was not. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Lipo_Charger_Basic-microUSB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713775) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lipo_charger_basic_micro_usb_spark_fun_lipo_charger_basic_micro_usb_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0014](../board_pattern_power_battery_charger/example/example_0014/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Lipo Charger Basic micro USB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0354/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0398/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0410/README.md) |

[Charger](#circuit-1) | [Charge program](#circuit-2) | [Activity](#circuit-3) | [Power · JST](#circuit-4) | [Power header](#circuit-5) | [USB](#circuit-6)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713775&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0050](../functional_block_battery_charger_mcp73831/example/example_0050/README.md)<br>↳ Local bypass · C4 4.7uF · VCC to GND | U1 MCP73831 (unmatched) · [C3 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Charge program · R4 · 2.0k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge program · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713775&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0024](../functional_block_battery_charge_program/example/example_0024/README.md) | [R4 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) · R1 RESISTORPTH-1/4W-VERT-KIT (unmatched) |

<a name="circuit-3"></a>
### Activity · D11 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713775&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0612](../functional_block_indicator_activity/example/example_0612/README.md) | [D11 RED](https://oom.lt/electronic_led_0603_red) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713775&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0060](../functional_block_connector_battery/example/example_0060/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 JST (unmatched) |

<a name="circuit-5"></a>
### Power header · JP8 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713775&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2470](../functional_block_connector_header/example/example_2470/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP8 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-6"></a>
### USB · JP9 · Micro USB

| Circuit and taxonomy | Components |
|---|---|
| [B6 · USB · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713775&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0274](../functional_block_connector_usb/example/example_0274/README.md) | [JP9 Micro USB](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1.2 is VCC at U1 VBAT and .1 is GND. VIN feeds R3 and D11 to STAT. JP9 has five assigned or isolated contacts. R1 is a parallel axial option across R4. Its value is unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 28 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 8 | B1, B4, B5, B6, B2 | 0.00 |
| `PROG` | control | 3 | B2, B1 | 7.49 |
| `STAT` | control | 2 | B3, B1 | 8.53 |
| `VCC` | supply | 4 | B1, B4, B5 | 24.01 |
| `VIN` | supply | 4 | B1, B6, B3 | 5.67 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

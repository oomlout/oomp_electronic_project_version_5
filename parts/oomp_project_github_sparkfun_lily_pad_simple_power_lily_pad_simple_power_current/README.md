# Hardware/LilyPad_Simple_Power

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

OOMP matched **6 of 13 eligible references (46.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M02-JST-2MM-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP4 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| STANDOFF1 | SEW-HOLE-NO-PAD | SEW-HOLE-NO-PAD | Component family was inferred, but package size was not. |
| STANDOFF2 | SEW-HOLE-NO-PAD | SEW-HOLE-NO-PAD | Component family was inferred, but package size was not. |
| STANDOFF3 | SEW-HOLE-NO-PAD | SEW-HOLE-NO-PAD | Component family was inferred, but package size was not. |
| STANDOFF4 | SEW-HOLE-NO-PAD | SEW-HOLE-NO-PAD | Component family was inferred, but package size was not. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Simple_Power)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_simple_power_lily_pad_simple_power_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0016](../board_pattern_power_battery_charger/example/example_0016/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad Simple Power modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0383/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0428/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0435/README.md) |

[Charger](#circuit-1) | [Sew tabs](#circuit-2) | [Activity](#circuit-3) | [Charge program](#circuit-4) | [Power · JST](#circuit-5) | [USB](#circuit-6) | [Load switch](#circuit-7)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0052](../functional_block_battery_charger_mcp73831/example/example_0052/README.md)<br>↳ Local bypass · C2 4.7uF · N$1 to GND | U1 MCP73831 (unmatched) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Sew tabs · JP2 · SEWTAP9

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0040](../functional_block_connector_sew_tab/example/example_0040/README.md) | JP2 SEWTAP9 (unmatched) · JP3 SEWTAP9 (unmatched) |

<a name="circuit-3"></a>
### Activity · D1 · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0636](../functional_block_indicator_activity/example/example_0636/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Charge program · R4 · 2.0k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Charge program · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0026](../functional_block_battery_charge_program/example/example_0026/README.md) | [R4 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

<a name="circuit-5"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0062](../functional_block_connector_battery/example/example_0062/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 M02-JST-2MM-SMT (unmatched) |

<a name="circuit-6"></a>
### USB · JP4 · USB_MICROB_PLUGCONN-11752

| Circuit and taxonomy | Components |
|---|---|
| [B6 · USB · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0278](../functional_block_connector_usb/example/example_0278/README.md) | JP4 USB_MICROB_PLUGCONN-11752 (unmatched) |

<a name="circuit-7"></a>
### Load switch · S1 · DPDT

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Load switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0019](../functional_block_power_supply_load_switch/example/example_0019/README.md) | [S1 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1.2 shares VBAT with U1.3 and S1.5. S1.4 feeds JP2. JP1.1 and JP3 return to GND. S1.1 through .3 share SINK1. JP4 shields lack signal assignments. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 33 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 7 | B1, B5, B2, B6, B4 | 19.45 |
| `N$1` | supply | 4 | B1, B5, B7 | 13.82 |
| `N$3` | supply | 4 | B1, B6, B3 | 21.90 |
| `N$4` | control | 2 | B3, B1 | 10.28 |
| `N$7` | control | 2 | B4, B1 | 2.88 |
| `VCC` | supply | 2 | B2, B7 | 8.80 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

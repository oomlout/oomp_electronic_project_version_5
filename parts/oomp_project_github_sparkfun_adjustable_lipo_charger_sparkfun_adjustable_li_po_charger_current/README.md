# Hardware/Sparkfun_Adjustable_LiPo_Charger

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

OOMP matched **14 of 20 eligible references (70.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_2490_ohm`](https://oom.lt/electronic_resistor_0603_2490_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | BATTERY-24.5MM_SMD | BATTCON_24.5MM_SMD | No supported OOMP component family could be inferred. |
| J1 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J3 | USB_MICRO-B_HALF_PTH | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| R7 | PTH | AXIAL-0.3 | Component family was inferred, but package size was not. |
| SW1 | DIP-06 | DIPSWITCH-06-SMD | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Adjustable_Lipo_Charger)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adjustable_lipo_charger_sparkfun_adjustable_li_po_charger_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0029](../board_pattern_power_battery_charger/example/example_0029/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Sparkfun Adjustable Li Po Charger modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0713/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0792/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0777/README.md) |

[Charger](#circuit-1) | [Charge program](#circuit-2) | [Charge status](#circuit-3) | [Indicator](#circuit-4) | [Coin cell](#circuit-5) | [Power · JST](#circuit-6) | [Power header](#circuit-7) | [USB](#circuit-8)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0065](../functional_block_battery_charger_mcp73831/example/example_0065/README.md)<br>↳ Local bypass · C3 4.7uF · V_BATT to GND | U1 MCP73831 (unmatched) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C3 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Charge program · SW1 · DIP-06

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge program · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0028](../functional_block_battery_charge_program/example/example_0028/README.md) | SW1 DIP-06 (unmatched) · [R1 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) · [R2 2.49k](https://oom.lt/electronic_resistor_0603_2490_ohm) · [R3 3.3k](https://oom.lt/electronic_resistor_0603_3300_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · R7 PTH (unmatched) |

<a name="circuit-3"></a>
### Charge status · D1 · BLUE

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Charge status · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [example_0019](../functional_block_indicator_status_charge/example/example_0019/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R8 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Indicator · D2 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0336](../functional_block_indicator_status_power/example/example_0336/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R9 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-5"></a>
### Coin cell · BT1 · BATTERY-24.5MM_SMD

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell · BT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0037](../functional_block_battery_coin_cell/example/example_0037/README.md) | BT1 BATTERY-24.5MM_SMD (unmatched) |

<a name="circuit-6"></a>
### Power · JST · J1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0043](../functional_block_connector_battery/example/example_0043/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 JST_2MM_MALE (unmatched) |

<a name="circuit-7"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1582](../functional_block_connector_header/example/example_1582/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J2 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Power header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2763](../functional_block_connector_header/example/example_2763/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J4 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### USB · J3 · USB_MICRO-B_HALF_PTH

| Circuit and taxonomy | Components |
|---|---|
| [B9 · USB · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0362](../functional_block_connector_usb/example/example_0362/README.md) | J3 USB_MICRO-B_HALF_PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1.2 and BT1.3 reach V_BATT. J1.1 and BT1.2 are ground. BT1.1 lacks an assignment. R4 and R5 share one selector position. D1 reaches STAT and D2 monitors VCC. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 70 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 15 | B5, B1, B4, B6, B7, B9, B8, B2 | 0.00 |
| `N$1` | control | 2 | B3, B1 | 10.39 |
| `PROG` | control | 8 | B2, B1 | 25.13 |
| `VCC` | supply | 6 | B1, B3, B9, B8, B4 | 63.95 |
| `V_BATT` | supply | 5 | B5, B1, B6, B7 | 51.41 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

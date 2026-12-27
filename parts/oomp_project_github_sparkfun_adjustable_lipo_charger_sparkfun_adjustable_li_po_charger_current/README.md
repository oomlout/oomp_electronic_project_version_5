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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [charger](../../navigation/board_pattern/battery/charger/README.md) / [sparkfun](../../navigation/board_pattern/battery/charger/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Sparkfun Adjustable Li Po Charger modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Battery charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_d98f4f](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_d98f4f/README.md) | U1 MCP73831 (unmatched) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C3 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B2 · Charge selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [sparkfun](../../navigation/functional_block/battery/charge_program/sparkfun/README.md) / [spar_d98f4f](../../navigation/functional_block/battery/charge_program/sparkfun/spar_d98f4f/README.md) | SW1 DIP-06 (unmatched) · [R1 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) · [R2 2.49k](https://oom.lt/electronic_resistor_0603_2490_ohm) · [R3 3.3k](https://oom.lt/electronic_resistor_0603_3300_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · R7 PTH (unmatched) |
| [B5 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_d98f4f](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_d98f4f/README.md) | BT1 BATTERY-24.5MM_SMD (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Charge status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/charge/sparkfun/README.md) / [spar_d98f4f](../../navigation/functional_block/indicator/status/charge/sparkfun/spar_d98f4f/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R8 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_d98f4f](../../navigation/functional_block/indicator/status/power/sparkfun/spar_d98f4f/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R9 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_268023](../../navigation/functional_block/connector/battery/sparkfun/spar_268023/README.md) | J1 JST_2MM_MALE (unmatched) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_268023](../../navigation/functional_block/connector/header/sparkfun/spar_268023/README.md) | [J2 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d98f4f](../../navigation/functional_block/connector/header/sparkfun/spar_d98f4f/README.md) | [J4 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d98f4f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_d98f4f](../../navigation/functional_block/connector/usb/sparkfun/spar_d98f4f/README.md) | J3 USB_MICRO-B_HALF_PTH (unmatched) |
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

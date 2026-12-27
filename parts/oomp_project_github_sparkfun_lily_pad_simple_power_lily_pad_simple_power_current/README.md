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

OOMP matched **5 of 13 eligible references (38.5%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M02-JST-2MM-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP4 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| S1 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [charger](../../navigation/board_pattern/battery/charger/README.md) / [sparkfun](../../navigation/board_pattern/battery/charger/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Pad Simple Power modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MCP73831](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_76efbe](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_76efbe/README.md) | U1 MCP73831 (unmatched) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B4 · Charge program](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [sparkfun](../../navigation/functional_block/battery/charge_program/sparkfun/README.md) / [spar_76efbe](../../navigation/functional_block/battery/charge_program/sparkfun/spar_76efbe/README.md) | [R4 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_76efbe](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_76efbe/README.md) | JP2 SEWTAP9 (unmatched) · JP3 SEWTAP9 (unmatched) |
| [B5 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_76efbe](../../navigation/functional_block/connector/battery/sparkfun/spar_76efbe/README.md) | JP1 M02-JST-2MM-SMT (unmatched) |
| [B6 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_76efbe](../../navigation/functional_block/connector/usb/sparkfun/spar_76efbe/README.md) | JP4 USB_MICROB_PLUGCONN-11752 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_76efbe](../../navigation/functional_block/indicator/activity/sparkfun/spar_76efbe/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Load switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76efbe&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/load_switch/sparkfun/README.md) / [spar_76efbe](../../navigation/functional_block/power_supply/load_switch/sparkfun/spar_76efbe/README.md) | S1 DPDT (unmatched) |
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

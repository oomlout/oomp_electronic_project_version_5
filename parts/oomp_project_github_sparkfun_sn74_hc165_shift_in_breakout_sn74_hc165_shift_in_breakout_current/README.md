# hardware/SN74HC165 Shift-In Breakout-v12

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

OOMP matched **5 of 6 eligible references (83.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | 74HC165D | SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SN74HC165-Shift-In-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a42882) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sn74_hc165_shift_in_breakout_sn74_hc165_shift_in_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shift_register](../../navigation/board_pattern/shift_register/README.md) / [sparkfun](../../navigation/board_pattern/shift_register/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SN74 HC165 Shift In Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a42882&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_a42882](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_a42882/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a42882&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a42882](../../navigation/functional_block/connector/header/sparkfun/spar_a42882/README.md) | [JP2 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B3 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a42882&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a42882_b3](../../navigation/functional_block/connector/header/sparkfun/spar_a42882_b3/README.md) | [JP3 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a42882&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a42882_b4](../../navigation/functional_block/connector/header/sparkfun/spar_a42882_b4/README.md) | [JP1 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 74hc165](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a42882&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [74hc165](../../navigation/functional_block/logic/shift_register/74hc165/README.md) / [sparkfun](../../navigation/functional_block/logic/shift_register/74hc165/sparkfun/README.md) / [spar_a42882](../../navigation/functional_block/logic/shift_register/74hc165/sparkfun/spar_a42882/README.md) | U1 74HC165D (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a42882&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a42882](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a42882/README.md) | [C1 .1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

# hardware/Uh-Oh Battery Indicator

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

OOMP matched **7 of 13 eligible references (53.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP31, JP41, JP61 | 3 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| TP1, TP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | Battery | JST-2-PTH | No supported OOMP component family could be inferred. |
| JP2 | System | JST-2-PTH | No supported OOMP component family could be inferred. |
| LED1 | Green | LED10MM-2 | Component family was inferred, but package size was not. |
| R1 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| RADJ0 | 10K | 3386U | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | TL431 | TO-92 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Uh-Oh_Battery_Indicator)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_uh_oh_battery_indicator_uh_oh_battery_indicator_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [indicator](../../navigation/board_pattern/power/battery/indicator/README.md) / [example_0001](../board_pattern_power_battery_indicator/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Uh Oh Battery Indicator modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0838/README.md) |

[Shunt reference](#circuit-1) | [Shunt LED](#circuit-2) | [Power · JST](#circuit-3) | [Power header](#circuit-4) | [Test contacts](#circuit-5)

<a name="circuit-1"></a>
### Shunt reference · U1 · TL431

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Shunt reference · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [shunt_reference](../../navigation/functional_block/analog/shunt_reference/README.md) / [tl431](../../navigation/functional_block/analog/shunt_reference/tl431/README.md) / [example_0002](../functional_block_analog_shunt_reference_tl431/example/example_0002/README.md) | U1 TL431 (unmatched) · RADJ0 10K (unmatched) |

<a name="circuit-2"></a>
### Shunt LED · LED1 · Green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Shunt LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0420](../functional_block_indicator_status/example/example_0420/README.md) | LED1 Green (unmatched) · R1 330 (unmatched) |

<a name="circuit-3"></a>
### Power · JST · 2 × 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0077](../functional_block_connector_battery/example/example_0077/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 Battery (unmatched) |
| [B6 · Power · JST · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0034](../functional_block_connector_power/example/example_0034/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 System (unmatched) |

<a name="circuit-4"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2470](../functional_block_connector_header/example/example_2470/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B5 · Power header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2839](../functional_block_connector_header/example/example_2839/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP4 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-5"></a>
### Test contacts · TP1 · TP2

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1127](../functional_block_test_contact/example/example_1127/README.md) | [TP1 TP1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8110e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1128](../functional_block_test_contact/example/example_1128/README.md) | [TP2 TP2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP2 directly share VCC and GND. JP1.2 carries VCC. U1 cathode and LED1 anode share VOUT. TP1 exposes VCUTOFF. No switched load path appears.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 20 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 8 | B3, B6, B4, B5, B2, B1, B8 | 31.44 |
| `VCC` | supply | 6 | B3, B6, B4, B5, B2, B1 | 44.77 |
| `VCUTOFF` | reference_or_sense | 3 | B1, B7 | 12.50 |
| `VOUT` | supply | 3 | B2, B1 | 15.02 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

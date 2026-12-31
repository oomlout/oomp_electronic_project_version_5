# Hardware/Benchtop Power Supply

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_benchtop_power_board_kit_benchtop_power_supply_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

## Component matching

OOMP matched **4 of 20 eligible references (20.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 24 footprints. The last render placed 0 component models. Check model coverage for F2, F4, F3, LED1, F1, J1, S9. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2, JP3, JP4, JP5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | FUSEX20MM | FUSE_5MM | Component family was inferred, but package size was not. |
| F2 | FUSEX20MM | FUSE_5MM | Component family was inferred, but package size was not. |
| F3 | FUSEX20MM | FUSE_5MM | Component family was inferred, but package size was not. |
| F4 | FUSEX20MM | FUSE_5MM | Component family was inferred, but package size was not. |
| J1 | ATX24RH | ATX24_RIGHT_ANGLE | No supported OOMP component family could be inferred. |
| LED1 | RED | LED5MM | Component family was inferred, but package size was not. |
| R1 | 1K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S2 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S3 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S4 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S5 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S6 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S7 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S8 | BINDING_POST | BINDING_POST | No supported OOMP component family could be inferred. |
| S9 | SWITCH-SPDTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Benchtop_Power_Board_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_benchtop_power_board_kit_benchtop_power_supply_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [distribution](../../navigation/board_pattern/power/distribution/README.md) / [example_0001](../board_pattern_power_distribution/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Benchtop Power Supply modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0447/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0497/README.md) |

[Fuse](#circuit-1) | [Indicator](#circuit-2) | [Binding post](#circuit-3) | [Atx](#circuit-4) | [Enable](#circuit-5)

<a name="circuit-1"></a>
### Fuse · 4 × FUSEX20MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Fuse · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [output](../../navigation/functional_block/protection/fuse/output/README.md) / [example_0001](../functional_block_protection_fuse_output/example/example_0001/README.md) | F1 FUSEX20MM (unmatched) · S4 BINDING_POST (unmatched) |
| [B2 · Fuse · F2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [output](../../navigation/functional_block/protection/fuse/output/README.md) / [example_0002](../functional_block_protection_fuse_output/example/example_0002/README.md) | F2 FUSEX20MM (unmatched) · S2 BINDING_POST (unmatched) |
| [B3 · Fuse · F3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [output](../../navigation/functional_block/protection/fuse/output/README.md) / [example_0003](../functional_block_protection_fuse_output/example/example_0003/README.md) | F3 FUSEX20MM (unmatched) · S6 BINDING_POST (unmatched) |
| [B4 · Fuse · F4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [output](../../navigation/functional_block/protection/fuse/output/README.md) / [example_0004](../functional_block_protection_fuse_output/example/example_0004/README.md) | F4 FUSEX20MM (unmatched) · S8 BINDING_POST (unmatched) |

<a name="circuit-2"></a>
### Indicator · LED1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0275](../functional_block_indicator_status_power/example/example_0275/README.md) | LED1 RED (unmatched) · R1 1K (unmatched) |

<a name="circuit-3"></a>
### Binding post · 4 × BINDING_POST

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Binding post · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [binding_post](../../navigation/functional_block/connector/binding_post/README.md) / [example_0001](../functional_block_connector_binding_post/example/example_0001/README.md) | S1 BINDING_POST (unmatched) |
| [B7 · Binding post · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [binding_post](../../navigation/functional_block/connector/binding_post/README.md) / [example_0001](../functional_block_connector_binding_post/example/example_0001/README.md) | S3 BINDING_POST (unmatched) |
| [B8 · Binding post · S5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [binding_post](../../navigation/functional_block/connector/binding_post/README.md) / [example_0001](../functional_block_connector_binding_post/example/example_0001/README.md) | S5 BINDING_POST (unmatched) |
| [B9 · Binding post · S7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [binding_post](../../navigation/functional_block/connector/binding_post/README.md) / [example_0001](../functional_block_connector_binding_post/example/example_0001/README.md) | S7 BINDING_POST (unmatched) |

<a name="circuit-4"></a>
### Atx · J1 · ATX24RH

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Atx · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [atx](../../navigation/functional_block/connector/power/atx/README.md) / [example_0001](../functional_block_connector_power_atx/example/example_0001/README.md) | J1 ATX24RH (unmatched) |

<a name="circuit-5"></a>
### Enable · S9 · SWITCH-SPDTKIT

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Enable · S9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a645f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [example_0024](../functional_block_power_supply_enable/example/example_0024/README.md) | S9 SWITCH-SPDTKIT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1.16 reaches S9.2 and S9.3 is GND. LED1 monitors 5V before F1. F1 to F4 feed S4, S2, S6 and S8. Odd posts are grounded. Fuse pads 2 and 4 lack signal assignments.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 47 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `-12V` | supply | 2 | B4, B10 | 21.96 |
| `-12V_P` | supply | 2 | B4 | 7.71 |
| `12V` | supply | 3 | B3, B10 | 95.09 |
| `12V_P` | supply | 2 | B3 | 7.71 |
| `3.3V` | supply | 5 | B2, B10 | 75.99 |
| `3.3V_P` | supply | 2 | B2 | 13.65 |
| `5V` | supply | 7 | B1, B10, B5 | 71.73 |
| `5V_P` | supply | 2 | B1 | 18.82 |
| `GND` | return | 14 | B10, B5, B6, B7, B8, B9, B11 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

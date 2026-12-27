# Hardware/Benchtop Power Supply

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_benchtop_power_board_kit_benchtop_power_supply_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 20 eligible references (60.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 24 footprints. The last render placed 0 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2, JP3, JP4, JP5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| S1, S2, S3, S4, S5, S6, S7, S8 | 8 | [`mechanical_mounting_hole_1_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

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
| S9 | SWITCH-SPDTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Benchtop_Power_Board_Kit)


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

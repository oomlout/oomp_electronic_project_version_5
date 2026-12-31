# PiGRRL-ButtonPCB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_pi_grrl_pcb_pi_grrl_button_pcb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_pi_grrl_pcb_pi_grrl_button_pcb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **2 of 13 eligible references (15.4%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 17 footprints. The last render placed 2 component models. Check model coverage for X0, LEFT0, DOWN0, SELECT0, START0, Y0, B0, A0, UP0, RIGHT0, HEADER0.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BUMPERS0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| POWER0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| B0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| DOWN0 | 10-XX | B3F-10XX | Component family was inferred, but package size was not. |
| HEADER0 | PINHD-2X20 | 2X20 | No supported OOMP component family could be inferred. |
| LEFT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| RIGHT0 | 10-XX | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| START0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| UP0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| X0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| Y0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **141 DRC violations** (0 errors and 141 warnings) and **20 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiGRRL-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_grrl_pcb_pi_grrl_button_pcb_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [button](../../navigation/board_pattern/input/button/README.md) / [example_0009](../board_pattern_input_button/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Pi GRRL Button PCB modules">](oomp_normalized/presentation/module_square.svg)

[Power header](#circuit-1) | [Data only header](#circuit-2) | [Power and data header](#circuit-3) | [Switch](#circuit-4)

<a name="circuit-1"></a>
### Power header · POWER0 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power header · POWER0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0988](../functional_block_connector_header/example/example_0988/README.md)<br>POWER0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [POWER0 5V GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-2"></a>
### Data only header · BUMPERS0 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Data only header · BUMPERS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0989](../functional_block_connector_header/example/example_0989/README.md)<br>BUMPERS0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [BUMPERS0 PINHD-1X4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-3"></a>
### Power and data header · HEADER0 · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and data header · HEADER0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0990](../functional_block_connector_header/example/example_0990/README.md)<br>HEADER0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | HEADER0 PINHD-2X20 (unmatched) |

<a name="circuit-4"></a>
### Switch · 10 × 10-XX

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Switch · A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0311](../functional_block_input_switch/example/example_0311/README.md) | A0 10-XX (unmatched) |
| [B5 · Switch · B0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0316](../functional_block_input_switch/example/example_0316/README.md) | B0 10-XX (unmatched) |
| [B6 · Switch · DOWN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0317](../functional_block_input_switch/example/example_0317/README.md) | DOWN0 10-XX (unmatched) |
| [B7 · Switch · LEFT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0318](../functional_block_input_switch/example/example_0318/README.md) | LEFT0 10-XX (unmatched) |
| [B8 · Switch · RIGHT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0319](../functional_block_input_switch/example/example_0319/README.md) | RIGHT0 10-XX (unmatched) |
| [B9 · Switch · SELECT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0320](../functional_block_input_switch/example/example_0320/README.md) | SELECT0 10-XX (unmatched) |
| [B10 · Switch · START0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0312](../functional_block_input_switch/example/example_0312/README.md) | START0 10-XX (unmatched) |
| [B11 · Switch · UP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0313](../functional_block_input_switch/example/example_0313/README.md) | UP0 10-XX (unmatched) |
| [B12 · Switch · X0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0314](../functional_block_input_switch/example/example_0314/README.md) | X0 10-XX (unmatched) |
| [B13 · Switch · Y0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bfcb4b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0315](../functional_block_input_switch/example/example_0315/README.md) | Y0 10-XX (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 86 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

# mintyboostv3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 15 eligible references (13.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 15 footprints. The last render placed 0 component models. Check model coverage for C2, R4, R5, C1, +0, -0, C4, IC1, R2, X1, C3, R3, L1, D1, R1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| +0, -0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C3 | 220uF | E2,5-5 | Component family was inferred, but package size was not. |
| C4 | 220uF | E2,5-5 | Component family was inferred, but package size was not. |
| D1 | 1N5817 | DO41-7 | Component family was inferred, but package size was not. |
| IC1 | LT1302 | DIL08 | No supported OOMP component family could be inferred. |
| L1 | L | 6000 | No supported OOMP component family could be inferred. |
| R1 | 49.9K | 0204_5 | Component family was inferred, but package size was not. |
| R2 | 75K | 0204_5 | Component family was inferred, but package size was not. |
| R3 | 49.9K | 0204_5 | Component family was inferred, but package size was not. |
| R4 | 75K | 0204_5 | Component family was inferred, but package size was not. |
| R5 | 3.3k | 0204_5 | Component family was inferred, but package size was not. |
| X1 | PN87520 | PN87520 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **84 DRC violations** (2 errors and 82 warnings) and **21 unconnected items**. 13 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_MintyBoost_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [boost](../../navigation/board_pattern/power/converter/boost/README.md) / [example_0002](../board_pattern_power_converter_boost/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="mintyboostv3 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0095/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0151/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0202/README.md) |

[Switching converter](#circuit-1) | [USB](#circuit-2) | [Power header](#circuit-3) | [Return only header](#circuit-4) | [USB](#circuit-5)

<a name="circuit-1"></a>
### Switching converter · IC1 · LT1302

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [lt1302](../../navigation/functional_block/power_supply/switching_converter/boost/lt1302/README.md) / [example_0001](../functional_block_power_supply_switching_converter_boost_lt1302/example/example_0001/README.md)<br>↳ Input bypass · C1 0.1uF · BATT+ to GND<br>↳ Input bypass · C3 220uF · BATT+ to GND | IC1 LT1302 (unmatched) · L1 L (unmatched) · D1 1N5817 (unmatched) · C1 0.1uF (unmatched) · C3 220uF (unmatched) · C4 220uF (unmatched) · R5 3.3k (unmatched) · C2 0.1uF (unmatched) |

<a name="circuit-2"></a>
### USB · R2 · 75K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · USB · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [data_bias](../../navigation/functional_block/communication/usb/data_bias/README.md) / [example_0006](../functional_block_communication_usb_data_bias/example/example_0006/README.md) | R2 75K (unmatched) · R1 49.9K (unmatched) · R4 75K (unmatched) · R3 49.9K (unmatched) |

<a name="circuit-3"></a>
### Power header · +0 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power header · +0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1241](../functional_block_connector_header/example/example_1241/README.md)<br>+0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [+0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-4"></a>
### Return only header · -0 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Return only header · -0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1242](../functional_block_connector_header/example/example_1242/README.md)<br>-0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [-0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-5"></a>
### USB · X1 · PN87520

| Circuit and taxonomy | Components |
|---|---|
| [B5 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0165](../functional_block_connector_usb/example/example_0165/README.md) | X1 PN87520 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

C2 returns VC to GND. +0 feeds BATT+ and -0 is GND. R5 returns IT to GND. SHDN is grounded. SNS joins +5V. X1.2 and .3 carry D- and D+.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+5V` | supply | 6 | B1, B2, B5 | 24.45 |
| `BATT+` | supply | 5 | B3, B1 | 0.00 |
| `GND` | control, return | 12 | B4, B1, B2, B5 | 0.00 |
| `Net-(IC1-SW)` | switch_node | 3 | B1 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

# Hardware/NCP1402_3.3V_Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_ncp1402_3_3_v_ncp1402_3_3_v_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **3 of 6 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 12 footprints. The last render placed 1 component model. Check model coverage for C2, L1, D1, C1, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 68uF | EIA3528 | Component family was inferred, but package size was not. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| U1 | NCP1402 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/NCP1402-3.3V)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef78d0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ncp1402_3_3_v_ncp1402_3_3_v_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [example_0005](../board_pattern_power_converter/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="NCP1402 3.3 V Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Regulating element](../component_role_power_supply_regulating_element/example/example_0762/README.md) |

**Still to verify** · U1 3.3 V title, NCP1402 output suffix unspecified

[Diode](#circuit-1) | [Power header](#circuit-2) | [VIN rail bypass](#circuit-3) | [VOUT rail bypass](#circuit-4) | [Inductor](#circuit-5) | [Switching converter](#circuit-6)

<a name="circuit-1"></a>
### Diode · D1 · MBRA140

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef78d0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0593](../functional_block_analog_diode/example/example_0593/README.md) | [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |

<a name="circuit-2"></a>
### Power header · JP1 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef78d0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2900](../functional_block_connector_header/example/example_2900/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-3"></a>
### VIN rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · VIN rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef78d0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1407](../functional_block_power_supply_bypass/example/example_1407/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### VOUT rail bypass · C2 · 68uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · VOUT rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef78d0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1408](../functional_block_power_supply_bypass/example/example_1408/README.md) | C2 68uF (unmatched) |

<a name="circuit-5"></a>
### Inductor · L1 · 47uH

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef78d0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0088](../functional_block_power_supply_inductor/example/example_0088/README.md) | L1 47uH (unmatched) |

<a name="circuit-6"></a>
### Switching converter · U1 · NCP1402

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef78d0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [example_0017](../functional_block_power_supply_switching_converter_boost/example/example_0017/README.md) | U1 NCP1402 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 16 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U1 3.3 V title, NCP1402 output suffix unspecified
<!-- catalogue-blocks:end -->

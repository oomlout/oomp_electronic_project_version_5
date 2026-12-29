# Hardware/NCP1402-5V_Breakout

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

OOMP matched **3 of 6 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 68uF | EIA3528 | Component family was inferred, but package size was not. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| U1 | NCP1402 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/NCP1402-5V_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d80f43) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ncp1402_5_v_breakout_ncp1402_5_v_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [example_0004](../board_pattern_power_converter/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="NCP1402 5 V Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Regulating element](../component_role_power_supply_regulating_element/example/example_0679/README.md) |

**Still to verify** · U1 5 V title, NCP1402 output suffix unspecified

[Diode](#circuit-1) | [Power header](#circuit-2) | [VIN rail bypass](#circuit-3) | [VOUT rail bypass](#circuit-4) | [Inductor](#circuit-5) | [Switching converter](#circuit-6)

<a name="circuit-1"></a>
### Diode · D1 · MBRA140

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d80f43&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0578](../functional_block_analog_diode/example/example_0578/README.md) | [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |

<a name="circuit-2"></a>
### Power header · JP1 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d80f43&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2754](../functional_block_connector_header/example/example_2754/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-3"></a>
### VIN rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · VIN rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d80f43&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1360](../functional_block_power_supply_bypass/example/example_1360/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### VOUT rail bypass · C2 · 68uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · VOUT rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d80f43&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1361](../functional_block_power_supply_bypass/example/example_1361/README.md) | C2 68uF (unmatched) |

<a name="circuit-5"></a>
### Inductor · L1 · 47uH

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d80f43&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0082](../functional_block_power_supply_inductor/example/example_0082/README.md) | L1 47uH (unmatched) |

<a name="circuit-6"></a>
### Switching converter · U1 · NCP1402

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d80f43&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [example_0015](../functional_block_power_supply_switching_converter_boost/example/example_0015/README.md) | U1 NCP1402 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 16 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U1 5 V title, NCP1402 output suffix unspecified
<!-- catalogue-blocks:end -->

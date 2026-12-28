# Hardware/SparkFun_Energy_Harvester_Breakout-LTC3588

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_energy_harvester_breakout_ltc3588_spark_fun_energy_harvester_breakout_ltc3588_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 9 eligible references (55.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 11 footprints. The last render placed 4 component models. Check model coverage for C7, U2, U1, SJ1, SJ2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SJ1 | D1 | SJ_3_PASTE2&3 | No supported OOMP component family could be inferred. |
| SJ2 | D0 | SJ_3_PASTE1&2 | No supported OOMP component family could be inferred. |
| U1 | LTC3588 | MSOP-10-GNDPAD | No supported OOMP component family could be inferred. |
| U2 | 10uH | CDRH3D28 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Energy_Harvester_Breakout-LTC3588)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_energy_harvester_breakout_ltc3588_spark_fun_energy_harvester_breakout_ltc3588_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [example_0003](../board_pattern_power_converter/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Energy Harvester Breakout LTC3588 modules">](oomp_normalized/presentation/module_square.svg)

[Capacitor](#circuit-1) | [Strap](#circuit-2) | [Power and data header](#circuit-3) | [Power header](#circuit-4) | [VCC rail bypass](#circuit-5) | [Energy harvester](#circuit-6) | [Inductor](#circuit-7)

<a name="circuit-1"></a>
### Capacitor · 1uF · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1124](../functional_block_analog_capacitor/example/example_1124/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B2 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1125](../functional_block_analog_capacitor/example/example_1125/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-2"></a>
### Strap · D0 · D1

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0704](../functional_block_configuration_strap/example/example_0704/README.md) | SJ2 D0 (unmatched) |
| [B4 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0705](../functional_block_configuration_strap/example/example_0705/README.md) | SJ1 D1 (unmatched) |

<a name="circuit-3"></a>
### Power and data header · JP2 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1998](../functional_block_connector_header/example/example_1998/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 Control](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-4"></a>
### Power header · JP4 · 5 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1999](../functional_block_connector_header/example/example_1999/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP4 Input](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-5"></a>
### VCC rail bypass · C7 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · VCC rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-6"></a>
### Energy harvester · U1 · LTC3588

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Energy harvester · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [energy_harvester](../../navigation/functional_block/power_supply/energy_harvester/README.md) / [ltc3588](../../navigation/functional_block/power_supply/energy_harvester/ltc3588/README.md) / [example_0001](../functional_block_power_supply_energy_harvester_ltc3588/example/example_0001/README.md) | U1 LTC3588 (unmatched) |

<a name="circuit-7"></a>
### Inductor · U2 · 10uH

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Inductor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=66f9ca&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0055](../functional_block_power_supply_inductor/example/example_0055/README.md) | U2 10uH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 PGOOD appears on the net named EN. Treat this as a status output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 35 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

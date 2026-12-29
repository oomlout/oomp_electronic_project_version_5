# Hardware/SunnyBuddy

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

OOMP matched **17 of 30 eligible references (56.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_0_22_ohm`](https://oom.lt/electronic_resistor_0805_0_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6 | 2 | [`electronic_resistor_0603_220000_ohm`](https://oom.lt/electronic_resistor_0603_220000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| C4 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| D1 | ZLLS500 | SOT23 | Component family was inferred, but package size was not. |
| D2 | ZLLS500 | SOT23 | Component family was inferred, but package size was not. |
| J1 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| J2 | POWER_JACKPTH | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| J3 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J6 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| J7 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| J8 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| L1 | 68uH | CR75 | Component family was inferred, but package size was not. |
| R7 | 10k | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | LT3652 | MSOP-12_GND | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SunnyBuddy)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sunny_buddy_sunny_buddy_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0009](../board_pattern_power_battery_charger/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Sunny Buddy modules">](oomp_normalized/presentation/module_square.svg)

[Current sense](#circuit-1) | [Feedback](#circuit-2) | [Capacitor](#circuit-3) | [Diode](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Charger](#circuit-7) | [Strap](#circuit-8) | [Contact](#circuit-9) | [Power · JST](#circuit-10) | [Power header](#circuit-11) | [Data only header](#circuit-12) | [VIN rail bypass](#circuit-13) | [Inductor](#circuit-14)

<a name="circuit-1"></a>
### Current sense · R1 · 0.22

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sense · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0009](../functional_block_analog_current_sense/example/example_0009/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [R1 0.22](https://oom.lt/electronic_resistor_0805_0_22_ohm) · [JP4 R_SEN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-2"></a>
### Feedback · R2 · 47k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Feedback · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [example_0001](../functional_block_power_supply_feedback/example/example_0001/README.md) | [R2 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R3 220k](https://oom.lt/electronic_resistor_0603_220000_ohm) · [R6 220k](https://oom.lt/electronic_resistor_0603_220000_ohm) |

<a name="circuit-3"></a>
### Capacitor · 2 × 1.0uF · 2 × 47uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1043](../functional_block_analog_capacitor/example/example_1043/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B4 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1044](../functional_block_analog_capacitor/example/example_1044/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1045](../functional_block_analog_capacitor/example/example_1045/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B6 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1046](../functional_block_analog_capacitor/example/example_1046/README.md) | C3 47uF (unmatched) |
| [B7 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1046](../functional_block_analog_capacitor/example/example_1046/README.md) | C4 47uF (unmatched) |

<a name="circuit-4"></a>
### Diode · 2 × ZLLS500

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0412](../functional_block_analog_diode/example/example_0412/README.md) | D1 ZLLS500 (unmatched) |
| [B9 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0413](../functional_block_analog_diode/example/example_0413/README.md) | D2 ZLLS500 (unmatched) |

<a name="circuit-5"></a>
### Rail bias · R7 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1253](../functional_block_analog_rail_bias/example/example_1253/README.md) | R7 10k (unmatched) |

<a name="circuit-6"></a>
### Resistor · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0718](../functional_block_analog_resistor/example/example_0718/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0719](../functional_block_analog_resistor/example/example_0719/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Charger · U1 · LT3652

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [lt3652](../../navigation/functional_block/battery/charger/lt3652/README.md) / [example_0001](../functional_block_battery_charger_lt3652/example/example_0001/README.md) | U1 LT3652 (unmatched) |

<a name="circuit-8"></a>
### Strap · JUMPER-2SMD-NC · JUMPER-2SMD-NO + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0656](../functional_block_configuration_strap/example/example_0656/README.md) | JP1 JUMPER-2SMD-NC (unmatched) |
| [B15 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0657](../functional_block_configuration_strap/example/example_0657/README.md) | JP2 JUMPER-2SMD-NO (unmatched) |
| [B16 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0658](../functional_block_configuration_strap/example/example_0658/README.md) | JP3 JUMPER-PTH-2-NC (unmatched) |

<a name="circuit-9"></a>
### Contact · 3 × M023.5MM · 5.5x2.1mm Barrel + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0158](../functional_block_connector_contact/example/example_0158/README.md) | J1 5.5x2.1mm Barrel (unmatched) |
| [B19 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0160](../functional_block_connector_contact/example/example_0160/README.md) | J6 M023.5MM (unmatched) |
| [B20 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0161](../functional_block_connector_contact/example/example_0161/README.md) | J7 M023.5MM (unmatched) |
| [B21 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0162](../functional_block_connector_contact/example/example_0162/README.md) | J8 M023.5MM (unmatched) |
| [B22 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0163](../functional_block_connector_contact/example/example_0163/README.md) | J2 POWER_JACKPTH (unmatched) |

<a name="circuit-10"></a>
### Power · JST · J3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power · JST · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0159](../functional_block_connector_contact/example/example_0159/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 JST_2MM_MALE (unmatched) |

<a name="circuit-11"></a>
### Power header · J5 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3029](../functional_block_connector_header/example/example_3029/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### Data only header · J4 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Data only header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1831](../functional_block_connector_header/example/example_1831/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J4 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-13"></a>
### VIN rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · VIN rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1080](../functional_block_power_supply_bypass/example/example_1080/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) |

<a name="circuit-14"></a>
### Inductor · L1 · 68uH

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=505800&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0052](../functional_block_power_supply_inductor/example/example_0052/README.md) | L1 68uH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

L1 links SW to SENSE. JP4 parallels R1. JP3 links the sensed node to V_BATT. Check SET and the input links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 76 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B1) | Sense resistor | Two contacts across R1. Check the shunt before using the sense path. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B23) | Battery rail | V_BATT and ground. Check JP3. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B24) | Charge status | SET, CHRG and FAULT reach the setup and status branches. |
<!-- catalogue-blocks:end -->

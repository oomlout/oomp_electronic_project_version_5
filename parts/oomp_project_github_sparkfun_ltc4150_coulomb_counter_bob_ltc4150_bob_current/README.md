# Hardware/LTC4150_BOB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_ltc4150_coulomb_counter_bob_ltc4150_bob_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 15 eligible references (86.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 25 footprints. The last render placed 12 component models. Check model coverage for JP1, R1, SJ1, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_1206_0_05_ohm`](https://oom.lt/electronic_resistor_1206_0_05_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R3, R6 | 2 | [`electronic_resistor_0603_75000_ohm`](https://oom.lt/electronic_resistor_0603_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R8 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7, R9 | 3 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | JST | JST-2-SMD | No supported OOMP component family could be inferred. |
| U1 | LTC4150 | MSOP10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LTC4150_Coulomb_Counter_BOB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ltc4150_coulomb_counter_bob_ltc4150_bob_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [coulomb_counter](../../navigation/board_pattern/power/battery/coulomb_counter/README.md) / [example_0001](../board_pattern_power_battery_coulomb_counter/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="LTC4150 BOB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0696/README.md) |

[Coulomb counter](#circuit-1) | [Clear](#circuit-2) | [Shutdown](#circuit-3) | [Pullup](#circuit-4) | [Power · JST](#circuit-5) | [Power header](#circuit-6) | [Power and data header](#circuit-7)

<a name="circuit-1"></a>
### Coulomb counter · U1 · LTC4150

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Coulomb counter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coulomb_counter](../../navigation/functional_block/battery/coulomb_counter/README.md) / [ltc4150](../../navigation/functional_block/battery/coulomb_counter/ltc4150/README.md) / [example_0001](../functional_block_battery_coulomb_counter_ltc4150/example/example_0001/README.md)<br>↳ Local bypass · C1 4.7uF · OUT to GND | U1 LTC4150 (unmatched) · [R1 0.05](https://oom.lt/electronic_resistor_1206_0_05_ohm) · R2 DNP (unmatched) · [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Clear · SJ1 · SOLDERJUMPERNC

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Clear · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [clear](../../navigation/functional_block/configuration/clear/README.md) / [example_0001](../functional_block_configuration_clear/example/example_0001/README.md) | SJ1 SOLDERJUMPERNC (unmatched) · [R4 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R3 75K](https://oom.lt/electronic_resistor_0603_75000_ohm) · SJ2 SOLDERJUMPERNO (unmatched) |

<a name="circuit-3"></a>
### Shutdown · R8 · 47K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Shutdown · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [shutdown](../../navigation/functional_block/power_supply/shutdown/README.md) / [example_0002](../functional_block_power_supply_shutdown/example/example_0002/README.md) | [R8 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R6 75K](https://oom.lt/electronic_resistor_0603_75000_ohm) · [R9 3.3K](https://oom.lt/electronic_resistor_0603_3300_ohm) · SJ3 SOLDERJUMPERNO (unmatched) |

<a name="circuit-4"></a>
### Pullup · R5 · 3.3K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullup · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0050](../functional_block_configuration_pullup/example/example_0050/README.md) | [R5 3.3K](https://oom.lt/electronic_resistor_0603_3300_ohm) · [R7 3.3K](https://oom.lt/electronic_resistor_0603_3300_ohm) |

<a name="circuit-5"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0073](../functional_block_connector_battery/example/example_0073/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 JST (unmatched) |

<a name="circuit-6"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2606](../functional_block_connector_header/example/example_2606/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 IN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2608](../functional_block_connector_header/example/example_2608/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-7"></a>
### Power and data header · JP4 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2607](../functional_block_connector_header/example/example_2607/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1.2 is IN and JP1.1 is GND. SENSE- reads IN and SENSE+ reads OUT with VDD. C2 spans CF+ to CF-. R2 parallels R1 and is marked DNP. JP4 exposes VIO and control lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 50 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 8 | B1, B5, B6, B8, B7, B2, B3 | 5.78 |
| `IN` | feedback | 5 | B5, B6, B1 | 14.32 |
| `Net-(U1-~{SHDN})` | control | 4 | B3, B1 | 15.09 |
| `OUT` | feedback, supply | 6 | B1, B8 | 21.87 |
| `VIO` | supply | 4 | B7, B4, B3 | 45.87 |
| `~{SHDN}` | control | 4 | B7, B3 | 17.06 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

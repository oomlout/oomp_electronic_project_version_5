# Hardware/SparkFun_Buck-Boost

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_buck_boost_spark_fun_buck_boost_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 27 eligible references (77.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 67 footprints. The last render placed 14 component models. Check model coverage for R4, R3, R2, U1, S1, J1, J4, L1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C5, C9 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C8 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R7 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_68100_ohm`](https://oom.lt/electronic_resistor_0603_68100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R3 | 1 | [`electronic_resistor_0603_213000_ohm`](https://oom.lt/electronic_resistor_0603_213000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R4 | 1 | [`electronic_resistor_0603_365000_ohm`](https://oom.lt/electronic_resistor_0603_365000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R6 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | CONN_023.5MM-NO_SILK | SCREWTERMINAL-3.5MM-2-NS | Component family was inferred, but package size was not. |
| J4 | CONN_023.5MM-NO_SILK | SCREWTERMINAL-3.5MM-2-NS | Component family was inferred, but package size was not. |
| L1 | 1.5uH | XFL4020 | Component family was inferred, but package size was not. |
| R5 | CUSTOM | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-SP3T-SMD | SWITCH_SP3T_SMD | No supported OOMP component family could be inferred. |
| U1 | TPS63070 | VQFN-15-HR(3X2.5) | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Buck-Boost)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_buck_boost_spark_fun_buck_boost_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [buck_boost](../../navigation/board_pattern/power/converter/buck_boost/README.md) / [example_0002](../board_pattern_power_converter_buck_boost/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Buck Boost modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0396/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0442/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0389/README.md) |

[Switching converter](#circuit-1) | [Feedback](#circuit-2) | [VIN rail bypass](#circuit-3) | [VOUT rail bypass](#circuit-4) | [Indicator](#circuit-5) | [Power and data header](#circuit-6) | [Terminal](#circuit-7)

<a name="circuit-1"></a>
### Switching converter · U1 · TPS63070

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck_boost](../../navigation/functional_block/power_supply/switching_converter/buck_boost/README.md) / [tps63070](../../navigation/functional_block/power_supply/switching_converter/buck_boost/tps63070/README.md) / [example_0002](../functional_block_power_supply_switching_converter_buck_boost_tps63070/example/example_0002/README.md) | U1 TPS63070 (unmatched) · L1 1.5uH (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Feedback · S1 · SWITCH-SP3T-SMD

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Feedback · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [selectable](../../navigation/functional_block/power_supply/feedback/divider/selectable/README.md) / [example_0003](../functional_block_power_supply_feedback_divider_selectable/example/example_0003/README.md) | S1 SWITCH-SP3T-SMD (unmatched) · [R3 213k](https://oom.lt/electronic_resistor_0603_213000_ohm) · [R4 365k](https://oom.lt/electronic_resistor_0603_365000_ohm) · R5 CUSTOM (unmatched) · [R2 68.1k](https://oom.lt/electronic_resistor_0603_68100_ohm) |

<a name="circuit-3"></a>
### VIN rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · VIN rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [parallel](../../navigation/functional_block/power_supply/bypass/parallel/README.md) / [example_0002](../functional_block_power_supply_bypass_parallel/example/example_0002/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### VOUT rail bypass · C5 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · VOUT rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [parallel](../../navigation/functional_block/power_supply/bypass/parallel/README.md) / [example_0003](../functional_block_power_supply_bypass_parallel/example/example_0003/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-5"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0262](../functional_block_indicator_status_power/example/example_0262/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP1 JUMPER-SMT_2_NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-6"></a>
### Power and data header · J3 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2167](../functional_block_connector_header/example/example_2167/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J3 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-7"></a>
### Terminal · 2 × CONN_023.5MM-NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0214](../functional_block_connector_terminal/example/example_0214/README.md) | J1 CONN_023.5MM-NO_SILK (unmatched) |
| [B8 · Terminal · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b93a2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0215](../functional_block_connector_terminal/example/example_0215/README.md) | J4 CONN_023.5MM-NO_SILK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

L1 bridges the two switch nodes. FB2 and VSEL are grounded. R1 and R7 bias EN and PS from VIN. J3 exposes PG independently of the JP1 output indicator.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 66 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `FB` | feedback | 5 | B2, B1 | 17.67 |
| `GND` | control, feedback, return | 19 | B3, B1, B4, B5, B7, B6, B8, B2 | 3.63 |
| `Net-(U1-VAUX)` | supply | 2 | B1 | 4.72 |
| `PG` | control | 2 | B6, B1 | 27.97 |
| `VIN` | supply | 9 | B3, B6, B8, B1 | 26.47 |
| `VOUT` | supply | 9 | B4, B7, B6, B5, B2, B1 | 38.45 |
| `~{EN}` | control | 3 | B6, B1 | 24.61 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

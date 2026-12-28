# Hardware/SparkFun_Breadboard_Power_Supply_5_3.3V

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_breadboard_power_supply_5_v_3_3_v_spark_fun_breadboard_power_supply_5_3_3_v_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 19 eligible references (31.6%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 20 footprints. The last render placed 1 component model. Check model coverage for LED2, C2, S2, D1, S1, JP1, JP4, JP2, JP3, U1, C1, J1, C3. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| F1 | 1 | [`mechanical_mounting_hole_0_8_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_0_8_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C2 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C3 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| D1 | 1N4001 | DIODE-0.4 | Component family was inferred, but package size was not. |
| J1 | POWER_JACKPTH | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| LED2 | Power | LED5MM | Component family was inferred, but package size was not. |
| R1 | 240 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 390 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | On/Off | SWITCH-SPST | No supported OOMP component family could be inferred. |
| S2 | Voltage | SWITCH-SPST | No supported OOMP component family could be inferred. |
| U1 | LM317 | TO220-ADJ | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Breadboard_Power_Supply_5V_3.3V)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_breadboard_power_supply_5_v_3_3_v_spark_fun_breadboard_power_supply_5_3_3_v_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [linear](../../navigation/board_pattern/power_converter/linear/README.md) / [example_0003](../board_pattern_power_converter_linear/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Breadboard Power Supply 5 3.3 V modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0137/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0160/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0144/README.md) |

[Linear regulator](#circuit-1) | [Feedback](#circuit-2) | [Indicator](#circuit-3) | [Header](#circuit-4) | [Power header](#circuit-5) | [Return only header](#circuit-6) | [Power header](#circuit-7) | [Power](#circuit-8) | [Input switch](#circuit-9) | [Fuse](#circuit-10) | [Series diode](#circuit-11)

<a name="circuit-1"></a>
### Linear regulator · U1 · LM317

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adjustable](../../navigation/functional_block/power_supply/linear_regulator/adjustable/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_adjustable/example/example_0003/README.md) | U1 LM317 (unmatched) · C1 100uF (unmatched) · C2 10uF (unmatched) · C3 0.1uF (unmatched) |

<a name="circuit-2"></a>
### Feedback · R1 · 240

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Feedback · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [switched](../../navigation/functional_block/power_supply/feedback/divider/switched/README.md) / [example_0002](../functional_block_power_supply_feedback_divider_switched/example/example_0002/README.md) | R1 240 (unmatched) · R2 390 (unmatched) · R3 330 (unmatched) · S2 Voltage (unmatched) |

<a name="circuit-3"></a>
### Indicator · LED2 · Power

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0190](../functional_block_indicator_status_power/example/example_0190/README.md) | LED2 Power (unmatched) · R4 330 (unmatched) |

<a name="circuit-4"></a>
### Header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1601](../functional_block_connector_header/example/example_1601/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B5 · Header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1601](../functional_block_connector_header/example/example_1601/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP2 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-5"></a>
### Power header · JP3 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1439](../functional_block_connector_header/example/example_1439/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP3 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-6"></a>
### Return only header · JP4 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Return only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1440](../functional_block_connector_header/example/example_1440/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-7"></a>
### Power header · JP5 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1602](../functional_block_connector_header/example/example_1602/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### Power · J1 · POWER_JACKPTH

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0016](../functional_block_connector_power/example/example_0016/README.md) | J1 POWER_JACKPTH (unmatched) |

<a name="circuit-9"></a>
### Input switch · S1 · On/Off

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0024](../functional_block_power_supply_input_switch/example/example_0024/README.md) | S1 On/Off (unmatched) |

<a name="circuit-10"></a>
### Fuse · F1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Fuse · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [example_0016](../functional_block_protection_fuse/example/example_0016/README.md) | [F1 500mA](https://oom.lt/mechanical_mounting_hole_0_8_mm_round_plated) |

<a name="circuit-11"></a>
### Series diode · D1 · 1N4001

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Series diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2c11ac&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [example_0006](../functional_block_protection_series_diode/example/example_0006/README.md) | D1 1N4001 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S1, D1 then F1 feed RAW. R1 spans VCC to ADJ. S2 can ground the R2/R3 tap. Switch positions unknown. JP1 and JP2 are unassigned.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 10 | B1, B9, B7, B8, B3, B2 | 0.00 |
| `RAW` | supply | 3 | B1, B11 | 23.69 |
| `VCC` | supply | 6 | B1, B6, B2, B3 | 39.99 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

# Hardware/SparkFun_Breadboard_Power_Supply-3.3-1.8SMD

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

OOMP matched **17 of 23 eligible references (73.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4, JP6, JP7, JP8, JP9 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_105_ohm`](https://oom.lt/electronic_resistor_0603_105_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_287_ohm`](https://oom.lt/electronic_resistor_0603_287_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | EIA7343 | Component family was inferred, but package size was not. |
| D1 | 1N4001 | SMA-DIODE-TYLERALT1 | Component family was inferred, but package size was not. |
| F1 | PTCSMD-W | PTC-1206-WIDE | No supported OOMP component family could be inferred. |
| J1 | POWER_JACKOVERPASTE_REDBOARD_0603 | POWER_JACK_SMD_OVERPASTE_REDBOARD_0603 | No supported OOMP component family could be inferred. |
| S2 | Voltage | AYZ0202 | check pole mapping |
| U1 | V_REG_317SMD | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Breadboard_Power_Supply_Stick_3.3V-1.8V)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_breadboard_power_supply_stick_3_3_v_1_8_v_spark_fun_breadboard_power_supply_3_3_1_8_smd_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [linear](../../navigation/board_pattern/power/converter/linear/README.md) / [example_0001](../board_pattern_power_converter_linear/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Breadboard Power Supply 3.3 1.8 SMD modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0009/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0011/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0014/README.md) |

[Linear regulator](#circuit-1) | [Feedback](#circuit-2) | [Indicator](#circuit-3) | [Diode](#circuit-4) | [Return only header](#circuit-5) | [Power header](#circuit-6) | [Power header](#circuit-7) | [Power](#circuit-8) | [Load switch](#circuit-9) | [Overcurrent](#circuit-10)

<a name="circuit-1"></a>
### Linear regulator · U1 · V_REG_317SMD

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adjustable](../../navigation/functional_block/power_supply/linear_regulator/adjustable/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_adjustable/example/example_0001/README.md) | U1 V_REG_317SMD (unmatched) · C1 100uF (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Feedback · R1 · 240

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Feedback · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [selectable](../../navigation/functional_block/power_supply/feedback/divider/selectable/README.md) / [example_0001](../functional_block_power_supply_feedback_divider_selectable/example/example_0001/README.md) | [R1 240](https://oom.lt/electronic_resistor_0603_240_ohm) · [R2 105](https://oom.lt/electronic_resistor_0603_105_ohm) · [R3 287](https://oom.lt/electronic_resistor_0603_287_ohm) · [S2 Voltage](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |

<a name="circuit-3"></a>
### Indicator · LED2 · Power

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0157](../functional_block_indicator_status_power/example/example_0157/README.md) | [LED2 Power](https://oom.lt/electronic_led_1206) · [R4 240](https://oom.lt/electronic_resistor_0603_240_ohm) |

<a name="circuit-4"></a>
### Diode · D1 · 1N4001

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0338](../functional_block_analog_diode/example/example_0338/README.md) | D1 1N4001 (unmatched) |

<a name="circuit-5"></a>
### Return only header · 4 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Return only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1440](../functional_block_connector_header/example/example_1440/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Return only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1440](../functional_block_connector_header/example/example_1440/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Return only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1440](../functional_block_connector_header/example/example_1440/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP6 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Return only header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1440](../functional_block_connector_header/example/example_1440/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP9 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-6"></a>
### Power header · 4 × 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1439](../functional_block_connector_header/example/example_1439/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP2 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1439](../functional_block_connector_header/example/example_1439/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP3 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Power header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1439](../functional_block_connector_header/example/example_1439/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP7 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Power header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1439](../functional_block_connector_header/example/example_1439/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP8 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-7"></a>
### Power header · JP5 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Power header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1334](../functional_block_connector_header/example/example_1334/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### Power · J1 · POWER_JACKOVERPASTE_REDBOARD_0603

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0014](../functional_block_connector_power/example/example_0014/README.md) | J1 POWER_JACKOVERPASTE_REDBOARD_0603 (unmatched) |

<a name="circuit-9"></a>
### Load switch · S1 · On/Off

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Load switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0016](../functional_block_power_supply_load_switch/example/example_0016/README.md) | [S1 On/Off](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-10"></a>
### Overcurrent · F1 · PTCSMD-W

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0012](../functional_block_protection_overcurrent/example/example_0012/README.md) | F1 PTCSMD-W (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S1 takes VIN from J1 or JP5 through D1 and F1 to RAW. R1 links VCC to ADJ. S2 can bypass R3 below R2. LED2 monitors VCC. U1 tab pad 4 lacks a net.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 45 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 13 | B1, B14, B5, B8, B13, B9, B12, B3, B2 | 14.28 |
| `RAW` | supply | 3 | B1, B16 | 24.40 |
| `VCC` | supply | 9 | B1, B6, B7, B10, B11, B2, B3 | 80.09 |
| `VIN` | supply | 4 | B14, B13, B15 | 35.98 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

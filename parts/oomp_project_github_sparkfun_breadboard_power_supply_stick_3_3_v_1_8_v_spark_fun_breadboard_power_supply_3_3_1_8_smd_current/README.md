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

OOMP matched **14 of 23 eligible references (60.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4, JP6, JP7, JP8, JP9 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | EIA7343 | Component family was inferred, but package size was not. |
| D1 | 1N4001 | SMA-DIODE-TYLERALT1 | Component family was inferred, but package size was not. |
| F1 | PTCSMD-W | PTC-1206-WIDE | No supported OOMP component family could be inferred. |
| J1 | POWER_JACKOVERPASTE_REDBOARD_0603 | POWER_JACK_SMD_OVERPASTE_REDBOARD_0603 | No supported OOMP component family could be inferred. |
| R2 | 105 | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 287 | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| S1 | On/Off | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | Voltage | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | V_REG_317SMD | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Breadboard_Power_Supply_Stick_3.3V-1.8V)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_breadboard_power_supply_stick_3_3_v_1_8_v_spark_fun_breadboard_power_supply_3_3_1_8_smd_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [linear](../../navigation/board_pattern/power_converter/linear/README.md) / [sparkfun](../../navigation/board_pattern/power_converter/linear/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Breadboard Power Supply 3.3 1.8 SMD modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ADJUSTABLE](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adjustable](../../navigation/functional_block/power_supply/linear_regulator/adjustable/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/adjustable/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/power_supply/linear_regulator/adjustable/sparkfun/spar_037203/README.md) | U1 V_REG_317SMD (unmatched) · C1 100uF (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Feedback](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [selectable](../../navigation/functional_block/power_supply/feedback/divider/selectable/README.md) / [sparkfun](../../navigation/functional_block/power_supply/feedback/divider/selectable/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/power_supply/feedback/divider/selectable/sparkfun/spar_037203/README.md) | [R1 240](https://oom.lt/electronic_resistor_0603_240_ohm) · [R2 105](https://oom.lt/electronic_resistor_0603_105_ohm) (candidate) · [R3 287](https://oom.lt/electronic_resistor_0603_287_ohm) (candidate) · S2 Voltage (unmatched) |
| [B15 · Load switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/load_switch/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/power_supply/load_switch/sparkfun/spar_037203/README.md) | S1 On/Off (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/indicator/status/power/sparkfun/spar_037203/README.md) | [LED2 Power](https://oom.lt/electronic_led_1206) · [R4 240](https://oom.lt/electronic_resistor_0603_240_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/analog/diode/sparkfun/spar_037203/README.md) | D1 1N4001 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b9](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b9/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b8](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b8/README.md) | [JP2 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b8](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b8/README.md) | [JP3 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b9](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b9/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b9](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b9/README.md) | [JP6 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b8](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b8/README.md) | [JP7 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b8](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b8/README.md) | [JP8 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b9](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b9/README.md) | [JP9 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/connector/header/sparkfun/spar_037203/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/connector/power/sparkfun/spar_037203/README.md) | J1 POWER_JACKOVERPASTE_REDBOARD_0603 (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=037203&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_037203](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_037203/README.md) | F1 PTCSMD-W (unmatched) |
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

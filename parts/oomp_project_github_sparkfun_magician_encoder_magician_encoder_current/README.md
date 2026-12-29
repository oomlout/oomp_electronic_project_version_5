# Hardware/Magician_encoder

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

OOMP matched **22 of 27 eligible references (81.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C6, C8 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C7 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R7, R12 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R9 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R10 | 2 | [`electronic_resistor_0603_6800_ohm`](https://oom.lt/electronic_resistor_0603_6800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R11 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M03X22X3_SILK_SM | 2X3 | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222A | SOT23 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | SOT23 | Component family was inferred, but package size was not. |
| U1 | QRE1113 | QRE1113 | No supported OOMP component family could be inferred. |
| U2 | QRE1113 | QRE1113 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Magician_Encoder)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=906b14) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_magician_encoder_magician_encoder_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [reflective](../../navigation/board_pattern/sensor/optical/reflective/README.md) / [example_0005](../board_pattern_sensor_optical_reflective/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Magician encoder modules">](oomp_normalized/presentation/module_square.svg)

[Optical sensor](#circuit-1) | [Power and data header](#circuit-2) | [5V rail bypass](#circuit-3)

<a name="circuit-1"></a>
### Optical sensor · 2 × QRE1113

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Optical sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=906b14&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [reflective](../../navigation/functional_block/sensor/optical/reflective/README.md) / [qre1113](../../navigation/functional_block/sensor/optical/reflective/qre1113/README.md) / [example_0004](../functional_block_sensor_optical_reflective_qre1113/example/example_0004/README.md) | U1 QRE1113 (unmatched) · Q1 MMBT2222A (unmatched) · [R1 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R4 6.8K](https://oom.lt/electronic_resistor_0603_6800_ohm) · [R5 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Optical sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=906b14&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [reflective](../../navigation/functional_block/sensor/optical/reflective/README.md) / [qre1113](../../navigation/functional_block/sensor/optical/reflective/qre1113/README.md) / [example_0005](../functional_block_sensor_optical_reflective_qre1113/example/example_0005/README.md) | U2 QRE1113 (unmatched) · Q2 MMBT2222A (unmatched) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R9 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R10 6.8K](https://oom.lt/electronic_resistor_0603_6800_ohm) · [R11 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Power and data header · JP1 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=906b14&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [encoder](../../navigation/functional_block/connector/header/encoder/README.md) / [example_0001](../functional_block_connector_header_encoder/example/example_0001/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | JP1 M03X22X3_SILK_SM (unmatched) |

<a name="circuit-3"></a>
### 5V rail bypass · 0.1uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · 5V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=906b14&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · 5V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=906b14&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1219](../functional_block_power_supply_bypass/example/example_1219/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two optical paths. C2 and C5 AC-couple the detector emitters to biased NPN bases. Collectors have 4.7k pull-ups.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Optical outputs | Pins 1 and 2 take OUTA and OUTB. Pins 3 and 4 are 5V and pins 5 and 6 ground. |
<!-- catalogue-blocks:end -->

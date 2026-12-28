# Adafruit Cupcade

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

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| AUDIO0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| BUTTON_A0, BUTTON_B0, BUTTON_CREDIT0, BUTTON_START0, SPEAKER0 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JOYSTICK0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | PANASONIC_C | Component family was inferred, but package size was not. |
| IC1 | LM339D | SO14 | No supported OOMP component family could be inferred. |
| IC2 | TS922 | SO08 | No supported OOMP component family could be inferred. |
| JP1 | RASBERRYPI_IDC | RASBERRYPI_IDC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Cupcade-Adapter-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_cupcade_adapter_pcb_adafruit_cupcade_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mixed](../../navigation/board_pattern/mixed/README.md) / [adafruit](../../navigation/board_pattern/mixed/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Cupcade modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0548](../functional_block_analog_capacitor/example/example_0548/README.md) | C1 100uF (unmatched) |
| [B2 · Comparator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [comparator](../../navigation/functional_block/analog/comparator/README.md) / [example_0002](../functional_block_analog_comparator/example/example_0002/README.md) | IC1 LM339D (unmatched) |
| [B3 · Op amp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [op_amp](../../navigation/functional_block/analog/op_amp/README.md) / [example_0001](../functional_block_analog_op_amp/example/example_0001/README.md) | IC2 TS922 (unmatched) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0667](../functional_block_analog_rail_bias/example/example_0667/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0668](../functional_block_analog_rail_bias/example/example_0668/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0669](../functional_block_analog_rail_bias/example/example_0669/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0670](../functional_block_analog_rail_bias/example/example_0670/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0328](../functional_block_analog_resistor/example/example_0328/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0076](../functional_block_connector_contact/example/example_0076/README.md) | JP1 RASBERRYPI_IDC (unmatched) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1209](../functional_block_connector_header/example/example_1209/README.md) | [SPEAKER0 8Ohm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1210](../functional_block_connector_header/example/example_1210/README.md) | [BUTTON_A0 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1211](../functional_block_connector_header/example/example_1211/README.md) | [BUTTON_B0 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1212](../functional_block_connector_header/example/example_1212/README.md) | [BUTTON_CREDIT0 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1213](../functional_block_connector_header/example/example_1213/README.md) | [BUTTON_START0 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1214](../functional_block_connector_header/example/example_1214/README.md) | [AUDIO0 HEADER-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B16 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1215](../functional_block_connector_header/example/example_1215/README.md) | [JOYSTICK0 HEADER-1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0768](../functional_block_power_supply_bypass/example/example_0768/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1f7d9&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->

# Adafruit AD849x_Thermo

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

OOMP matched **12 of 15 eligible references (80.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_amplifier_thermocouple_amplifier_msop_8_texas_instruments_ad8495armz`](https://oom.lt/electronic_ic_amplifier_thermocouple_amplifier_msop_8_texas_instruments_ad8495armz) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$11, U$12 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | TLVH431 | SOT23-R | Component family was inferred, but package size was not. |
| FB1 | ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| X1 | 3.5mm terminal | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AD8495-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e6547) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ad8495_breakout_pcb_adafruit_ad849x_thermo_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [temperature](../../navigation/board_pattern/sensor/temperature/README.md) / [thermocouple](../../navigation/board_pattern/sensor/temperature/thermocouple/README.md) / [example_0006](../board_pattern_sensor_temperature_thermocouple/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit AD849x Thermo modules">](oomp_normalized/presentation/module_square.svg)

[Thermocouple sensor](#circuit-1) | [Shunt reference](#circuit-2) | [Power and data header](#circuit-3) | [Terminal](#circuit-4) | [Ferrite](#circuit-5)

<a name="circuit-1"></a>
### Thermocouple sensor · U1 · AD8495ARMZ 

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Thermocouple sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e6547&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [thermocouple](../../navigation/functional_block/sensor/thermocouple/README.md) / [ad8495](../../navigation/functional_block/sensor/thermocouple/ad8495/README.md) / [example_0001](../functional_block_sensor_thermocouple_ad8495/example/example_0001/README.md) | [U1 AD8495ARMZ ](https://oom.lt/electronic_ic_amplifier_thermocouple_amplifier_msop_8_texas_instruments_ad8495armz) · [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R3 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) · [C2 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C4 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · [C1 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### Shunt reference · D1 · TLVH431

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Shunt reference · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e6547&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [shunt_reference](../../navigation/functional_block/analog/shunt_reference/README.md) / [tlvh431](../../navigation/functional_block/analog/shunt_reference/tlvh431/README.md) / [example_0001](../functional_block_analog_shunt_reference_tlvh431/example/example_0001/README.md) | D1 TLVH431 (unmatched) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Power and data header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e6547&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0768](../functional_block_connector_header/example/example_0768/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Terminal · X1 · 3.5mm terminal

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Terminal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e6547&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0090](../functional_block_connector_terminal/example/example_0090/README.md) | X1 3.5mm terminal (unmatched) |

<a name="circuit-5"></a>
### Ferrite · FB1 · ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e6547&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0079](../functional_block_power_supply_ferrite/example/example_0079/README.md) | FB1 ferrite (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

AD8495ARMZ in MSOP8. OUT and SENSE share VOUT. R3 returns the negative terminal to ground. Verify the matched vendor separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 35 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Amplified output | Pin 3 takes VOUT. Pin 1 feeds VCC via FB1. Pins 2 and 4 are ground. |
<!-- catalogue-blocks:end -->

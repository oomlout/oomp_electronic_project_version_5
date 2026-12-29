# Adafruit MAX31856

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

OOMP matched **20 of 21 eligible references (95.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C5 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U2 | 1 | [`electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856`](https://oom.lt/electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$13, U$14 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| X1 | 3.5mm term | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-MAX31856-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [temperature](../../navigation/board_pattern/sensor/temperature/README.md) / [thermocouple](../../navigation/board_pattern/sensor/temperature/thermocouple/README.md) / [example_0005](../board_pattern_sensor_temperature_thermocouple/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit MAX31856 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0323/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0521/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0346/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0449/README.md) |

[Thermocouple sensor](#circuit-1) | [RC filter](#circuit-2) | [Diode](#circuit-3) | [Linear regulator](#circuit-4) | [SPI header](#circuit-5) | [Terminal](#circuit-6)

<a name="circuit-1"></a>
### Thermocouple sensor · U2 · MAX31856

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Thermocouple sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [thermocouple](../../navigation/functional_block/sensor/thermocouple/README.md) / [max31856](../../navigation/functional_block/sensor/thermocouple/max31856/README.md) / [example_0001](../functional_block_sensor_thermocouple_max31856/example/example_0001/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND<br>↳ Local bypass · C5 0.1uF · 3.3V to GND | [U2 MAX31856](https://oom.lt/electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### RC filter · R1 · 100

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RC filter · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [differential](../../navigation/functional_block/analog/rc_filter/differential/README.md) / [example_0004](../functional_block_analog_rc_filter_differential/example/example_0004/README.md) | [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [C1 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C3 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) |

<a name="circuit-3"></a>
### Diode · D1 · 1N4148

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [example_0011](../functional_block_level_translation_diode/example/example_0011/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U1 · mic5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0016](../functional_block_power_supply_linear_regulator_mic522533/example/example_0016/README.md)<br>↳ Input bypass · C6 10uF · VIN to GND<br>↳ Output bypass · C7 10uF · 3.3V to GND | [U1 mic5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### SPI header · JP1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0712](../functional_block_connector_header/example/example_0712/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-6"></a>
### Terminal · X1 · 3.5mm term

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Terminal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0081](../functional_block_connector_terminal/example/example_0081/README.md) | X1 3.5mm term (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

THERM- reaches BIAS before R1. SDI uses D3 to reach the net called SDO_3V at U2 SDI. SDO is direct. DRDY and FAULT reach JP1. Diode networks do not establish voltage ratings.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Thermocouple SPI and status | SCK, SDI and CS reach U2 via D2, D3 and D1. U2 SDI uses the SDO_3V net. SDO, DRDY and FAULT are direct. VIN, 3.3V and GND are present. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.8 | 3.3V | U1.5 (OUT), U2.5 (AVDD), U2.8 (DVDD) | C4 0.1uF to GND, C5 0.1uF to GND, C7 10uF to GND, R3 10K to SDO_3V, R4 10K to SCK_3V, R5 10K to ~{CS_3V} | 55.24 |
| JP1.1 | DRDY | U2.7 (~{DRDY}) | — | 22.68 |
| JP1.6 | SCK | D2.C | — | 10.82 |
| JP1.4 | SDI | D3.C | — | 8.22 |
| JP1.5 | SDO | U2.11 (SDO) | — | 2.90 |
| JP1.3 | ~{CS} | D1.C | — | 7.71 |
| JP1.2 | ~{FAULT} | U2.13 (~{FAULT}) | — | 12.19 |
<!-- catalogue-blocks:end -->

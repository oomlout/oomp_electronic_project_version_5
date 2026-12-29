# Hardware/SparkFun_Thermocouple_Breakout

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

OOMP matched **5 of 9 eligible references (55.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | PCB_THERMOCOUPLE | PCC-SMP | No supported OOMP component family could be inferred. |
| L1 | 470OHM | 0603 | No supported OOMP component family could be inferred. |
| L2 | 470OHM | 0603 | No supported OOMP component family could be inferred. |
| U1 | MAX31855K | SOIC8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MAX31855K_Thermocouple_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9afe0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_max31855_k_thermocouple_breakout_spark_fun_thermocouple_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [temperature](../../navigation/board_pattern/sensor/temperature/README.md) / [thermocouple](../../navigation/board_pattern/sensor/temperature/thermocouple/README.md) / [example_0010](../board_pattern_sensor_temperature_thermocouple/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Thermocouple Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0735/README.md) |

[Thermocouple sensor](#circuit-1) | [SPI header](#circuit-2) | [Sensor](#circuit-3) | [Test contacts](#circuit-4)

<a name="circuit-1"></a>
### Thermocouple sensor · U1 · MAX31855K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Thermocouple sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9afe0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [thermocouple](../../navigation/functional_block/sensor/thermocouple/README.md) / [max31855](../../navigation/functional_block/sensor/thermocouple/max31855/README.md) / [example_0001](../functional_block_sensor_thermocouple_max31855/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND | U1 MAX31855K (unmatched) · L2 470OHM (unmatched) · L1 470OHM (unmatched) · [C2 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### SPI header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9afe0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2680](../functional_block_connector_header/example/example_2680/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 DNP (unmatched) |

<a name="circuit-3"></a>
### Sensor · JP2 · PCB_THERMOCOUPLE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sensor · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9afe0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sensor](../../navigation/functional_block/connector/sensor/README.md) / [example_0004](../functional_block_connector_sensor/example/example_0004/README.md) | JP2 PCB_THERMOCOUPLE (unmatched) |

<a name="circuit-4"></a>
### Test contacts · 2 × TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9afe0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1065](../functional_block_test_contact/example/example_1065/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B5 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9afe0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1066](../functional_block_test_contact/example/example_1066/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MAX31855K exposes read-only SPI on a DNP header. JP2 + and − reach TP1 and TP2 then L2 and L1 respectively. The inductors are marked 470OHM. Clip pads have no nets.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 29 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Thermocouple SPI, DNP | DNP header. Pins 1–4 carry GND, VCC, SCK and U1 serial output. Pin 5 is open. Pin 6 is CS with R1 to VCC. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.4 | Net-(U1-(MI)SO) | U1.7 ((MI)SO) | — | 6.28 |
| JP1.3 | Net-(U1-SCK) | U1.5 (SCK) | — | 6.28 |
| JP1.6 | Net-(U1-~{CS}) | U1.6 (~{CS}) | R1 10K to VCC | 19.19 |
<!-- catalogue-blocks:end -->

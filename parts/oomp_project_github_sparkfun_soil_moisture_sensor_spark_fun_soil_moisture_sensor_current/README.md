# Hardware/SparkFun_Soil_Moisture_Sensor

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

OOMP matched **4 of 6 eligible references (66.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | M03SCREW_LOCK | SCREWTERMINAL-3.5MM-3_LOCK.007S | No supported OOMP component family could be inferred. |
| Q1 | 2N3904 | SOT23-3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Soil_Moisture_Sensor)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ed95c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_soil_moisture_sensor_spark_fun_soil_moisture_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [moisture](../../navigation/board_pattern/sensor/moisture/README.md) / [soil](../../navigation/board_pattern/sensor/moisture/soil/README.md) / [example_0002](../board_pattern_sensor_moisture_soil/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Soil Moisture Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Environmental sensor](#circuit-1) | [Power and data header](#circuit-2) | [Terminal](#circuit-3)

<a name="circuit-1"></a>
### Environmental sensor · Q1 · 2N3904

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Environmental sensor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ed95c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [soil_moisture](../../navigation/functional_block/sensor/environmental/soil_moisture/README.md) / [example_0002](../functional_block_sensor_environmental_soil_moisture/example/example_0002/README.md) | Q1 2N3904 (unmatched) · [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Power and data header · JP1 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ed95c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1970](../functional_block_connector_header/example/example_1970/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 DNP (unmatched) |

<a name="circuit-3"></a>
### Terminal · JP2 · M03SCREW_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Terminal · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ed95c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0195](../functional_block_connector_terminal/example/example_0195/README.md) | JP2 M03SCREW_LOCK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

PROBE1 at Q1 base and PROBE2 at R2 each have two polygons and 21 vias. SIG is the emitter with R1 to GND. Q1 value 2N3904 conflicts with MMBT2222A symbol. JP1 is DNP and reverses SIG/VCC order relative to JP2. R1 is marked 10k despite the 100OHM library name.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 13 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Soil signal, optional header | DNP polar header. Pins 1–3 carry VCC, GND and SIG from Q1 emitter. JP2 uses the opposite outer pin order. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.3 | SIG | JP2.1, Q1.2 (E) | R1 10k to GND | 12.44 |
<!-- catalogue-blocks:end -->

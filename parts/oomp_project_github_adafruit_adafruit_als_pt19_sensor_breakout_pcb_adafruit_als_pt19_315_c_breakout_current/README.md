# Adafruit ALS-PT19-315C Breakout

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

OOMP matched **4 of 4 eligible references (100.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 7 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8`](https://oom.lt/electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$2 | 1 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-ALS-PT19-Sensor-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761310) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_als_pt19_sensor_breakout_pcb_adafruit_als_pt19_315_c_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [ambient_light](../../navigation/board_pattern/sensor/optical/ambient_light/README.md) / [example_0010](../board_pattern_sensor_optical_ambient_light/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit ALS PT19 315 C Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Optical sensor](#circuit-1) | [Power and data header](#circuit-2)

<a name="circuit-1"></a>
### Optical sensor · U1 · ALS-PT19-315C

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Optical sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761310&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [alspt19](../../navigation/functional_block/sensor/optical/alspt19/README.md) / [example_0001](../functional_block_sensor_optical_alspt19/example/example_0001/README.md) | [U1 ALS-PT19-315C](https://oom.lt/electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Power and data header · JP2 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761310&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0577](../functional_block_connector_header/example/example_0577/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ALS-PT19 collector on VCC and emitter on OUT. R1 returns OUT to GND, like the TEMT6000 topology on 78439c.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 7 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B2) | Ambient light output | Pin 2 is U1 emitter OUT with R1 to GND. Pins 1 and 3 are GND and VCC. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.2 | OUT | U1.E | R1 10K to GND | 4.29 |
<!-- catalogue-blocks:end -->

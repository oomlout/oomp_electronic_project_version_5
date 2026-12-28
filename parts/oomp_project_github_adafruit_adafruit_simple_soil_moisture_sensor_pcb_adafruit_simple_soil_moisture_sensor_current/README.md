# Adafruit Simple Soil Moisture Sensor

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_simple_soil_moisture_sensor_pcb_adafruit_simple_soil_moisture_sensor_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_simple_soil_moisture_sensor_pcb_adafruit_simple_soil_moisture_sensor_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **5 of 7 eligible references (71.4%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 21 footprints. The last render placed 2 component models. Check model coverage for CN1, Q1. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| TP1, TP2, TP3 | 3 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | JST_SH3 | JST_SH3 | Component family was inferred, but package size was not. |
| Q1 | MMBT3904 | SOT23-WIDE | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **85 DRC violations** (28 errors and 57 warnings) and **25 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Simple-Soil-Moisture-Sensor-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d27863) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_simple_soil_moisture_sensor_pcb_adafruit_simple_soil_moisture_sensor_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [example_0061](../board_pattern_sensor_breakout/example/example_0061/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Simple Soil Moisture Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Environmental sensor](#circuit-1) | [Contact](#circuit-2) | [Power and data · JST SH](#circuit-3)

<a name="circuit-1"></a>
### Environmental sensor · Q1 · MMBT3904

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Environmental sensor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d27863&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [soil_moisture](../../navigation/functional_block/sensor/environmental/soil_moisture/README.md) / [example_0001](../functional_block_sensor_environmental_soil_moisture/example/example_0001/README.md) | Q1 MMBT3904 (unmatched) · SOIL2 TESTPOINTROUND2MMNO (unmatched) · [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) · SOIL1 TESTPOINTROUND2MMNO (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Contact · 3 × SEWTAPPCB_ALLIGATOR

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Contact · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d27863&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0070](../functional_block_connector_contact/example/example_0070/README.md) | [TP1 SEWTAPPCB_ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) |
| [B3 · Contact · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d27863&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0071](../functional_block_connector_contact/example/example_0071/README.md) | [TP2 SEWTAPPCB_ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) |
| [B4 · Contact · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d27863&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0072](../functional_block_connector_contact/example/example_0072/README.md) | [TP3 SEWTAPPCB_ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) |

<a name="circuit-3"></a>
### Power and data · JST SH · CN1 · 3 pads · 1 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data · JST SH · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d27863&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0069](../functional_block_connector_jst/example/example_0069/README.md)<br>CN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [sh](../../navigation/functional_block/connector/power_and_data/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/power_and_data/jst/sh/1_mm/README.md) | CN1 JST_SH3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SOIL1 receives V+ via R1. Separate SOIL2 goes to Q1 base. SIGNAL is Q1 emitter with R2 to GND, shared by CN1 and TP2. No conductive path assumed between probes.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 17 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

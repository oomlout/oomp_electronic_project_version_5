# Hardware/Kicad/archive/SparkFun_APDS-9960_RGB_and_Gesture_Sensor_2

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_apds_9960_rgb_and_gesture_sensor_spark_fun_apds_9960_rgb_and_gesture_sensor_2_current/board_explorer.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **8 of 12 eligible references (66.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 19 footprints. The last render placed 5 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| U1 | 1 | [`electronic_sensor_apds_9960_broadcom_apds_9960`](https://oom.lt/electronic_sensor_apds_9960_broadcom_apds_9960) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | APDS_9960:EIA7343 | Component family was inferred, but package size was not. |
| JP1 | M06SIP | APDS_9960:1X06 | No supported OOMP component family could be inferred. |
| SJ1 | SOLDERJUMPER_2WAYPASTE1&2&3 | APDS_9960:SJ_3_PASTE1&2&3 | No supported OOMP component family could be inferred. |
| SJ2 | SOLDERJUMPERNC | APDS_9960:SJ_2S | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/APDS-9960_RGB_and_Gesture_Sensor)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_apds_9960_rgb_and_gesture_sensor_spark_fun_apds_9960_rgb_and_gesture_sensor_2_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun APDS 9960 RGB and Gesture Sensor 2 modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Mechanical](#mechanical-blocks) | [Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Sensor](#sensor-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_7ca623](../../navigation/functional_block/analog/capacitor/sparkfun/spar_7ca623/README.md) | C1 100uF (unmatched) |
| [B2 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_7ca623_b2](../../navigation/functional_block/analog/capacitor/sparkfun/spar_7ca623_b2/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_7ca623](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_7ca623/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_7ca623](../../navigation/functional_block/analog/resistor/sparkfun/spar_7ca623/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_7ca623_b8](../../navigation/functional_block/analog/resistor/sparkfun/spar_7ca623_b8/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_7ca623_b9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_7ca623_b9/README.md) | R4  (unmatched) |

### Mechanical blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Fiducial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [mechanical](../../navigation/functional_block/mechanical/README.md) / [fiducial](../../navigation/functional_block/mechanical/fiducial/README.md) / [sparkfun](../../navigation/functional_block/mechanical/fiducial/sparkfun/README.md) / [spar_7ca623](../../navigation/functional_block/mechanical/fiducial/sparkfun/spar_7ca623/README.md) | FID1  (unmatched) |
| [B4 · Fiducial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [mechanical](../../navigation/functional_block/mechanical/README.md) / [fiducial](../../navigation/functional_block/mechanical/fiducial/README.md) / [sparkfun](../../navigation/functional_block/mechanical/fiducial/sparkfun/README.md) / [spar_7ca623_b4](../../navigation/functional_block/mechanical/fiducial/sparkfun/spar_7ca623_b4/README.md) | FID2  (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7ca623](../../navigation/functional_block/connector/header/sparkfun/spar_7ca623/README.md) | JP1 M06SIP (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7ca623](../../navigation/functional_block/configuration/strap/sparkfun/spar_7ca623/README.md) | SJ1 SOLDERJUMPER_2WAYPASTE1&amp;2&amp;3 (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7ca623_b11](../../navigation/functional_block/configuration/strap/sparkfun/spar_7ca623_b11/README.md) | SJ2 SOLDERJUMPERNC (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Optical](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ca623&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/sparkfun/README.md) / [spar_7ca623_b12](../../navigation/functional_block/sensor/optical/sparkfun/spar_7ca623_b12/README.md) | [U1 APDS-9960](https://oom.lt/electronic_sensor_apds_9960_broadcom_apds_9960) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The archived APDS-9960 PCB uses C1.C on GND. Preserve pad labels separately from 365ef9.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 35 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Obtain the matching schematic for the recorded upstream design and compare every terminal group.
<!-- catalogue-blocks:end -->

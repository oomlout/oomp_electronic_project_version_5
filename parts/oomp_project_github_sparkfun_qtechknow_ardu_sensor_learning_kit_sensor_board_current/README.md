# ArduSensor PCB/Hardware/SensorBoard-v11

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

OOMP matched **19 of 31 eligible references (61.3%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP17, JP18, JP19 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R1 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R6 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R7 | PHOTOCELLPTH | PHOTOCELL | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2PTH | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | SWITCH-MOMENTARY-2PTH_REED2 | REED_SWITCH_PLASTIC | No supported OOMP component family could be inferred. |
| U1 | TMP36GT9 | TO-92 | No supported OOMP component family could be inferred. |
| U2 | METHANE_SENSOR | MQ-3 | No supported OOMP component family could be inferred. |
| UNK1_R1 | 10k | AXIAL-0.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qtechknow_ArduSensor_Learning_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_sensor_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Sensor Board modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Input](#input-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Gas branch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [gas](../../navigation/functional_block/sensor/gas/README.md) / [mq_series](../../navigation/functional_block/sensor/gas/mq_series/README.md) / [sparkfun](../../navigation/functional_block/sensor/gas/mq_series/sparkfun/README.md) / [spar_161694](../../navigation/functional_block/sensor/gas/mq_series/sparkfun/spar_161694/README.md) | U2 METHANE_SENSOR (unmatched) · UNK1_R1 10k (unmatched) |
| [B2 · Light divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [light](../../navigation/functional_block/sensor/light/README.md) / [photoresistor](../../navigation/functional_block/sensor/light/photoresistor/README.md) / [sparkfun](../../navigation/functional_block/sensor/light/photoresistor/sparkfun/README.md) / [spar_161694](../../navigation/functional_block/sensor/light/photoresistor/sparkfun/spar_161694/README.md) | R7 PHOTOCELLPTH (unmatched) · R5 10K (unmatched) |
| [B5 · TMP36GT9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [tmp36](../../navigation/functional_block/sensor/environmental/tmp36/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/tmp36/sparkfun/README.md) / [spar_161694](../../navigation/functional_block/sensor/environmental/tmp36/sparkfun/spar_161694/README.md) | U1 TMP36GT9 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Push button](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_161694](../../navigation/functional_block/input/switch/sparkfun/spar_161694/README.md) | S1 SWITCH-MOMENTARY-2PTH (unmatched) · R1 10k (unmatched) |
| [B4 · Reed switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [reed](../../navigation/functional_block/input/switch/reed/README.md) / [sparkfun](../../navigation/functional_block/input/switch/reed/sparkfun/README.md) / [spar_161694](../../navigation/functional_block/input/switch/reed/sparkfun/spar_161694/README.md) | S2 SWITCH-MOMENTARY-2PTH_REED2 (unmatched) · R4 10K (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_161694](../../navigation/functional_block/analog/resistor/sparkfun/spar_161694/README.md) | R2 10K (unmatched) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_161694_b7](../../navigation/functional_block/analog/resistor/sparkfun/spar_161694_b7/README.md) | R3 10K (unmatched) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_161694_b8](../../navigation/functional_block/analog/resistor/sparkfun/spar_161694_b8/README.md) | R6 1M (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Button signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694](../../navigation/functional_block/connector/header/sparkfun/spar_161694/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Flex signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b10](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b10/README.md) | [JP2 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Force signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b11](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b11/README.md) | [JP3 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Reed signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b12](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b12/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Temperature signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b13](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b13/README.md) | [JP5 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B14 · Light signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b14](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b14/README.md) | [JP6 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Knock signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b15](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b15/README.md) | [JP7 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Gas signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b16](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b16/README.md) | [JP8 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Flex element](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b17](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b17/README.md) | [JP17 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · Force element](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b18](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b18/README.md) | [JP18 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B19 · Knock element](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b19](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b19/README.md) | [JP19 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B20 · Flex connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b20](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b20/README.md) | [JP10 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B21 · Force connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b21](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b21/README.md) | [JP11 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B22 · Reed connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b22](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b22/README.md) | [JP12 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B23 · Temperature connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b23](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b23/README.md) | [JP13 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B24 · Light connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b24](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b24/README.md) | [JP14 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B25 · Knock connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b25](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b25/README.md) | [JP15 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B26 · Gas connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b26](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b26/README.md) | [JP16 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B27 · Button connections](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=161694&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161694_b27](../../navigation/functional_block/connector/header/sparkfun/spar_161694_b27/README.md) | [JP9 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Eight separate button, flex, force, reed, TMP36, light, knock and gas circuits. Raw 1_R1 maps to UNK1_R1 at U2.A2 and U2.HA. Gas A1 is separate from A2. MQ-3 lands and METHANE_SENSOR name leave the fitted gas device uncertain.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Button signal | Single contact at S1 and R1. The button section is electrically separate from the other seven. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Flex signal | Single contact at JP17 pin 2 and R2. The flex section is electrically separate from the other seven. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Force signal | Single contact at JP18 pin 2 and R3. The force section is electrically separate from the other seven. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Reed signal | Single contact at S2 and R4. The reed section is electrically separate from the other seven. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | Temperature signal | Single contact at TMP36 VOUT. The temperature section is electrically separate from the other seven. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Light signal | Single contact at photocell R7 and R5. The light section is electrically separate from the other seven. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | Knock signal | Single contact at JP19 pin 2 and R6. The knock section is electrically separate from the other seven. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | Gas signal | Single contact at U2 A1. The gas section is electrically separate from the other seven. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B17) | Flex element | Pins 1 and 2 reach JP10 pin 4 and JP2 at R2, respectively. The external element is unspecified. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B18) | Force element | Pins 1 and 2 reach JP11 pin 4 and JP3 at R3, respectively. The external element is unspecified. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B19) | Knock element | Pins 1 and 2 reach JP15 pins 2/3 and JP7 across R6, respectively. The external element is unspecified. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B20) | Flex connections | Pins 2/3 share a node. That pair and pin 4 reach R2 and JP17 pin 1, respectively. Pin 1 is unassigned. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B21) | Force connections | Pins 2/3 share a node. That pair and pin 4 reach R3 and JP18 pin 1, respectively. Pin 1 is unassigned. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B22) | Reed connections | Pins 2/3 share a node. That pair and pin 4 reach R4 and S2, respectively. Pin 1 is unassigned. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B23) | Temperature connections | Pins 2/3 share a node. That pair and pin 4 reach U1 GND and VCC, respectively. Pin 1 is unassigned. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B24) | Light connections | Pins 2/3 share a node. That pair and pin 4 reach R5 and R7, respectively. Pin 1 is unassigned. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B25) | Knock connections | Pins 2/3 join JP19 pin 1 and R6. Pins 1 and 4 are unassigned. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B26) | Gas connections | Pins 2/3 share a node. That pair and pin 4 reach U2 HA and the B1/B2/HB group, respectively. Pin 1 is unassigned. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B27) | Button connections | Pins 2/3 share a node. That pair and pin 4 reach R1 and S1, respectively. Pin 1 is unassigned. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.1 | 2_1_N$1 | S1.1 | R1 10k to 2_1_N$2 | 23.47 |
| JP2.1 | 2_2_N$1 | JP17.2 | R2 10K to 2_2_N$2 | 11.01 |
| JP3.1 | 2_3_N$1 | JP18.2 | R3 10K to 2_3_N$2 | 11.01 |
| JP4.1 | 2_6_N$1 | S2.P$1 (1) | R4 10K to 2_6_N$2 | 15.47 |
| JP5.1 | 2_7_N$1 | U1.2 (VOUT) | — | 14.76 |
| JP6.1 | 2_5_N$1 | — | R5 10K to 2_5_N$2, R7 PHOTOCELLPTH to 2_5_N$3 | 10.75 |
| JP7.1 | 2_4_N$1 | JP19.2 | R6 1M to 2_4_N$2 | 10.99 |
| JP8.1 | 1_N$1 | U2.A1 | — | 11.34 |
| JP17.2 | 2_2_N$1 | JP2.1 | R2 10K to 2_2_N$2 | 11.01 |
| JP17.1 | 2_2_N$3 | JP10.4 | — | 13.23 |
| JP18.2 | 2_3_N$1 | JP3.1 | R3 10K to 2_3_N$2 | 11.01 |
| JP18.1 | 2_3_N$3 | JP11.4 | — | 12.99 |
| JP19.2 | 2_4_N$1 | JP7.1 | R6 1M to 2_4_N$2 | 10.99 |
| JP19.1 | 2_4_N$2 | JP15.2, JP15.3 | R6 1M to 2_4_N$1 | 12.48 |
| JP10.2 | 2_2_N$2 | — | R2 10K to 2_2_N$1 | 7.95 |
| JP10.3 | 2_2_N$2 | — | R2 10K to 2_2_N$1 | 7.95 |
| JP10.4 | 2_2_N$3 | JP17.1 | — | 13.23 |
| JP11.2 | 2_3_N$2 | — | R3 10K to 2_3_N$1 | 7.95 |
| JP11.3 | 2_3_N$2 | — | R3 10K to 2_3_N$1 | 7.95 |
| JP11.4 | 2_3_N$3 | JP18.1 | — | 12.99 |
| JP12.2 | 2_6_N$2 | — | R4 10K to 2_6_N$1 | 7.62 |
| JP12.3 | 2_6_N$2 | — | R4 10K to 2_6_N$1 | 7.62 |
| JP12.4 | 2_6_N$3 | S2.P$2 (2) | — | 9.94 |
| JP13.2 | 2_7_N$2 | U1.3 (GND) | — | 11.21 |
| JP13.3 | 2_7_N$2 | U1.3 (GND) | — | 11.21 |
| JP13.4 | 2_7_N$3 | U1.1 (VCC) | — | 9.72 |
| JP14.2 | 2_5_N$2 | — | R5 10K to 2_5_N$1 | 7.68 |
| JP14.3 | 2_5_N$2 | — | R5 10K to 2_5_N$1 | 7.68 |
| JP14.4 | 2_5_N$3 | — | R7 PHOTOCELLPTH to 2_5_N$1 | 10.79 |
| JP15.2 | 2_4_N$2 | JP19.1 | R6 1M to 2_4_N$1 | 12.48 |
| JP15.3 | 2_4_N$2 | JP19.1 | R6 1M to 2_4_N$1 | 12.48 |
| JP16.4 | 1_N$2 | U2.B1, U2.B2, U2.HB | — | 19.32 |
| JP16.2 | 1_N$3 | U2.HA, UNK1_R1.P$2 (2) | — | 31.73 |
| JP16.3 | 1_N$3 | U2.HA, UNK1_R1.P$2 (2) | — | 31.73 |
| JP9.2 | 2_1_N$2 | — | R1 10k to 2_1_N$1 | 8.67 |
| JP9.3 | 2_1_N$2 | — | R1 10k to 2_1_N$1 | 8.67 |
| JP9.4 | 2_1_N$3 | S1.3 (2) | — | 17.71 |
<!-- catalogue-blocks:end -->

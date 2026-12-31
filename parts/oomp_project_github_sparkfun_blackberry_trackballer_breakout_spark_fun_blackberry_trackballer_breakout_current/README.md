# Hardware/SparkFun_Blackberry_Trackballer_Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_blackberry_trackballer_breakout_spark_fun_blackberry_trackballer_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 30 eligible references (80.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 35 footprints. The last render placed 20 component models. Check model coverage for U4, S1, U3, U2, U1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_white`](https://oom.lt/electronic_led_0603_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_180_ohm`](https://oom.lt/electronic_resistor_0603_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6, R7, R8, R9 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$8, U$11, U$14 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| S1 | SWITCH-MOMENTARY-2SMD-2 | TACTILE_SWITCH_SMD-2 | No supported OOMP component family could be inferred. |
| U1 | HALL-EFFECTSMD | SC70 | No supported OOMP component family could be inferred. |
| U2 | HALL-EFFECTSMD | SC70 | No supported OOMP component family could be inferred. |
| U3 | HALL-EFFECTSMD | SC70 | No supported OOMP component family could be inferred. |
| U4 | HALL-EFFECTSMD | SC70 | No supported OOMP component family could be inferred. |
| U$3 | TRACKBALLMECH | TRACKBALL | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Blackberry_Trackballer_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_blackberry_trackballer_breakout_spark_fun_blackberry_trackballer_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [trackball](../../navigation/board_pattern/input/trackball/README.md) / [example_0001](../board_pattern_input_trackball/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Blackberry Trackballer Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0835/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0932/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0924/README.md) |

[Magnetic sensor](#circuit-1) | [Activity](#circuit-2) | [Pullup](#circuit-3) | [Power and data header](#circuit-4) | [Lighting control header](#circuit-5) | [Data only header](#circuit-6) | [Switch](#circuit-7)

<a name="circuit-1"></a>
### Magnetic sensor · 4 × HALL-EFFECTSMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Magnetic sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [magnetic](../../navigation/functional_block/sensor/magnetic/README.md) / [hall](../../navigation/functional_block/sensor/magnetic/hall/README.md) / [example_0001](../functional_block_sensor_magnetic_hall/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND | U1 HALL-EFFECTSMD (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Magnetic sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [magnetic](../../navigation/functional_block/sensor/magnetic/README.md) / [hall](../../navigation/functional_block/sensor/magnetic/hall/README.md) / [example_0002](../functional_block_sensor_magnetic_hall/example/example_0002/README.md)<br>↳ Local bypass · C2 0.1uF · VCC to GND | U2 HALL-EFFECTSMD (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Magnetic sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [magnetic](../../navigation/functional_block/sensor/magnetic/README.md) / [hall](../../navigation/functional_block/sensor/magnetic/hall/README.md) / [example_0003](../functional_block_sensor_magnetic_hall/example/example_0003/README.md)<br>↳ Local bypass · C3 0.1uF · VCC to GND | U3 HALL-EFFECTSMD (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Magnetic sensor · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [magnetic](../../navigation/functional_block/sensor/magnetic/README.md) / [hall](../../navigation/functional_block/sensor/magnetic/hall/README.md) / [example_0004](../functional_block_sensor_magnetic_hall/example/example_0004/README.md)<br>↳ Local bypass · C4 0.1uF · VCC to GND | U4 HALL-EFFECTSMD (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Activity · BLU · GRN + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0997](../functional_block_indicator_activity/example/example_0997/README.md) | [D1 BLU](https://oom.lt/electronic_led_0603_blue) · [R4 180](https://oom.lt/electronic_resistor_0603_180_ohm) |
| [B6 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0998](../functional_block_indicator_activity/example/example_0998/README.md) | [D3 GRN](https://oom.lt/electronic_led_0603_green) · [R2 180](https://oom.lt/electronic_resistor_0603_180_ohm) |
| [B7 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0999](../functional_block_indicator_activity/example/example_0999/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R3 180](https://oom.lt/electronic_resistor_0603_180_ohm) |
| [B8 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_1000](../functional_block_indicator_activity/example/example_1000/README.md) | [D4 WHT](https://oom.lt/electronic_led_0603_white) · [R1 180](https://oom.lt/electronic_resistor_0603_180_ohm) |

<a name="circuit-3"></a>
### Pullup · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Pullup · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0052](../functional_block_configuration_pullup/example/example_0052/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Power and data header · JP1 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3045](../functional_block_connector_header/example/example_3045/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-5"></a>
### Lighting control header · JP2 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Lighting control header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3046](../functional_block_connector_header/example/example_3046/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### Data only header · JP3 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3047](../functional_block_connector_header/example/example_3047/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP3 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-7"></a>
### Switch · S1 · SWITCH-MOMENTARY-2SMD-2

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff6def&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0750](../functional_block_input_switch/example/example_0750/README.md) | S1 SWITCH-MOMENTARY-2SMD-2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Four Hall sensors supply direction signals independently. R5 biases BTN. R1 through R4 feed white, green, red and blue respectively.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 59 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Trackball switch | BTN reaches the button and R5 to VCC. The other contacts supply VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Lighting control | BLU, RED, GRN and WHT each feed one LED through 180 ohms. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Direction outputs | UP, DWN, LFT and RHT come from U1 through U4 respectively. |
<!-- catalogue-blocks:end -->

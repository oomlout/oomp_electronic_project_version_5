# Hardware/SparkFun-OpenPIR-NCS36000

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_open_pir_spark_fun_open_pir_ncs36000_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 25 eligible references (76.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 35 footprints. The last render placed 13 component models. Check model coverage for U1, R7, D1, S1, SJ1, R5, J2, R4, U2. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6, C7 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_1206_bottom_green`](https://oom.lt/electronic_led_1206_bottom_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_560000_ohm`](https://oom.lt/electronic_resistor_0603_560000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_43000_ohm`](https://oom.lt/electronic_resistor_0603_43000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R6 | 1 | [`electronic_resistor_0603_51000_ohm`](https://oom.lt/electronic_resistor_0603_51000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | CONN_04JST-PTH-VERT-NS | JST-4-PTH-VERT-NS | Component family was inferred, but package size was not. |
| R4 | 1M | TRIMPOT-TC33X | PCB pad count or mounting type conflicts with the inferred part. |
| R7 | 1M | TRIMPOT-TC33X | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | SWITCH-SPDT-SMD-A | SWITCH-SPST-SMD-A | No supported OOMP component family could be inferred. |
| U1 | NCS36000 | SO14 | No supported OOMP component family could be inferred. |
| U2 | PIR | PIR | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/OpenPIR)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_open_pir_spark_fun_open_pir_ncs36000_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [presence](../../navigation/board_pattern/sensor/motion/presence/README.md) / [example_0003](../board_pattern_sensor_motion_presence/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Open PIR NCS36000 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0495/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0554/README.md) |

[Motion sensor](#circuit-1) | [Motion sensor](#circuit-2) | [RC filter](#circuit-3) | [Oscillator](#circuit-4) | [Activity](#circuit-5) | [Enable](#circuit-6) | [Power and data header](#circuit-7) | [Power and data · JST](#circuit-8) | [Switch](#circuit-9) | [Test contacts](#circuit-10)

<a name="circuit-1"></a>
### Motion sensor · U2 · PIR

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Motion sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [pir](../../navigation/functional_block/sensor/motion/pir/README.md) / [example_0001](../functional_block_sensor_motion_pir/example/example_0001/README.md) | U2 PIR (unmatched) · [R5 43k](https://oom.lt/electronic_resistor_0603_43000_ohm) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Motion sensor · U1 · NCS36000

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [ncs36000](../../navigation/functional_block/sensor/motion/ncs36000/README.md) / [example_0001](../functional_block_sensor_motion_ncs36000/example/example_0001/README.md) | U1 NCS36000 (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [R2 560k](https://oom.lt/electronic_resistor_0603_560000_ohm) · [C2 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-3"></a>
### RC filter · R4 · 1M

| Circuit and taxonomy | Components |
|---|---|
| [B3 · RC filter · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [example_0011](../functional_block_analog_rc_filter/example/example_0011/README.md) | R4 1M (unmatched) · [C4 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-4"></a>
### Oscillator · R7 · 1M

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Oscillator · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [rc](../../navigation/functional_block/clock/oscillator/rc/README.md) / [example_0001](../functional_block_clock_oscillator_rc/example/example_0001/README.md) | R7 1M (unmatched) · [R6 51k](https://oom.lt/electronic_resistor_0603_51000_ohm) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Activity · D1 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0735](../functional_block_indicator_activity/example/example_0735/README.md) | [D1 Green](https://oom.lt/electronic_led_1206_bottom_green) · [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Enable · SJ1 · LED-EN

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Enable · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [example_0009](../functional_block_configuration_enable/example/example_0009/README.md) | SJ1 LED-EN (unmatched) |

<a name="circuit-7"></a>
### Power and data header · J8 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2419](../functional_block_connector_header/example/example_2419/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J8 CONN_04NO_SILK_ALL_ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### Power and data · JST · J2 · 4 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data · JST · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0113](../functional_block_connector_jst/example/example_0113/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/2_mm/README.md) | J2 CONN_04JST-PTH-VERT-NS (unmatched) |

<a name="circuit-9"></a>
### Switch · S1 · SWITCH-SPDT-SMD-A

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0623](../functional_block_input_switch/example/example_0623/README.md) | S1 SWITCH-SPDT-SMD-A (unmatched) |

<a name="circuit-10"></a>
### Test contacts · 2 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0870](../functional_block_test_contact/example/example_0870/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B11 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=994c76&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0688](../functional_block_test_contact/example/example_0688/README.md) | TP2 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 S feeds OP1_P. U1 OP2_O and OUT reach both the 2 mm J2 and 2.54 mm J8. S1 can ground MODE. Its SPDT symbol names an SPST footprint with the third signal unassigned. SJ1 controls LED_EN. R7 adjusts the OSC network.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 66 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B7) | PIR analog and motion outputs | A_OUT reaches U1 OP2_O and OUT reaches the separate motion output. J2 repeats both signals, VCC and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J8.1 | A_OUT | J2.1, R4.1 (CCW), U1.1 (OP2_O) | C4 10nF to Net-(R4-CW) | 40.61 |
| J8.4 | OUT | J2.4, U1.8 (OUT) | — | 14.40 |
<!-- catalogue-blocks:end -->

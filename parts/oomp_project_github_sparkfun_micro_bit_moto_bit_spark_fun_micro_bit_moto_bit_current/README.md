# Hardware/SparkFun_Micro_Bit_Moto_Bit

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_micro_bit_moto_bit_spark_fun_micro_bit_moto_bit_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 36 eligible references (66.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 51 footprints. The last render placed 17 component models. Check model coverage for U1, J6, J2, J3, L1, J8, S1, U4, C10, J1, U3, U2, C3, J7, J9. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C7 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5, C6, C8, C11 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C10 | 2 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| C9 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J4, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr`](https://oom.lt/electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| J2 | CORTEX_DEBUGPTH | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| J3 | CONN_04SMD_STRAIGHT_COMBO | 1X04_SMD_VERTICAL_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| J6 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| J7 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| J8 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| J9 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| L1 | 2.2µH | INDUCTOR_2.2UH | Component family was inferred, but package size was not. |
| S1 | SWITCH-SPDT-PTH-11.6X4.0MM | SWITCH_SPDT_PTH_11.6X4.0MM | No supported OOMP component family could be inferred. |
| U1 | CY8C4245LQI-483 | QFN-40 | No supported OOMP component family could be inferred. |
| U3 | micro:bit | MICRO_BIT_RA_PTH | Component family was inferred, but package size was not. |
| U4 | DRV8835 | WSON-12 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Micro_Bit_Moto_Bit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_bit_moto_bit_spark_fun_micro_bit_moto_bit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [motor](../../navigation/board_pattern/drive/motor/README.md) / [example_0009](../board_pattern_drive_motor/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Micro Bit Moto Bit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0288/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0215/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0250/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0171/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0227/README.md) |

[Switching converter](#circuit-1) | [Activity](#circuit-2) | [Microcontroller](#circuit-3) | [Motor](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Bridge B outputs header](#circuit-7) | [Power and data header](#circuit-8) | [GPIO header](#circuit-9) | [I²C header](#circuit-10) | [Microbit](#circuit-11) | [Power](#circuit-12) | [Switch](#circuit-13) | [Debug port](#circuit-14) | [Reset](#circuit-15) | [Test contacts](#circuit-16)

<a name="circuit-1"></a>
### Switching converter · U2 · TPS62172

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [example_0002](../functional_block_power_supply_switching_converter_buck/example/example_0002/README.md)<br>↳ Input bypass · C3 10uF · VCC to GND | [U2 TPS62172](https://oom.lt/electronic_ic_power_management_buck_converter_3_3_volt_wson_8_texas_instruments_tps62172dsgr) · L1 2.2µH (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) · [C9 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-2"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0829](../functional_block_indicator_activity/example/example_0829/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R2 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-3"></a>
### Microcontroller · U1 · CY8C4245LQI-483

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [cy8c4245](../../navigation/functional_block/controller/microcontroller/cy8c4245/README.md) / [example_0001](../functional_block_controller_microcontroller_cy8c4245/example/example_0001/README.md) | U1 CY8C4245LQI-483 (unmatched) |

<a name="circuit-4"></a>
### Motor · U4 · DRV8835

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Motor · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8835](../../navigation/functional_block/drive/motor/drv8835/README.md) / [example_0001](../functional_block_drive_motor_drv8835/example/example_0001/README.md) | U4 DRV8835 (unmatched) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · 3 × 0.1uF · 3 × 1.0uF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1014](../functional_block_analog_capacitor/example/example_1014/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1016](../functional_block_analog_capacitor/example/example_1016/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1017](../functional_block_analog_capacitor/example/example_1017/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1018](../functional_block_analog_capacitor/example/example_1018/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1019](../functional_block_analog_capacitor/example/example_1019/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1015](../functional_block_analog_capacitor/example/example_1015/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### Rail bias · 2 × 1 · 2 × 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1203](../functional_block_analog_rail_bias/example/example_1203/README.md) | [R1 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B12 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1204](../functional_block_analog_rail_bias/example/example_1204/README.md) | [R3 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B13 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1205](../functional_block_analog_rail_bias/example/example_1205/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B14 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1206](../functional_block_analog_rail_bias/example/example_1206/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-7"></a>
### Bridge B outputs header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Bridge B outputs header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1755](../functional_block_connector_header/example/example_1755/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J4 CONN_02PTH_RA_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · Bridge A outputs header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1756](../functional_block_connector_header/example/example_1756/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J5 CONN_02PTH_RA_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### Power and data header · 2 × 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power and data header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1757](../functional_block_connector_header/example/example_1757/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | J6 CONN_03X2SMT (unmatched) |
| [B20 · Power and data header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1760](../functional_block_connector_header/example/example_1760/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | J9 CONN_03X2SMT (unmatched) |

<a name="circuit-9"></a>
### GPIO header · 2 × 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · GPIO header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1758](../functional_block_connector_header/example/example_1758/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | J7 CONN_03X2SMT (unmatched) |
| [B19 · GPIO header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1759](../functional_block_connector_header/example/example_1759/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | J8 CONN_03X2SMT (unmatched) |

<a name="circuit-10"></a>
### I²C header · J3 · 4 pads

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · I²C header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1761](../functional_block_connector_header/example/example_1761/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) | J3 CONN_04SMD_STRAIGHT_COMBO (unmatched) |

<a name="circuit-11"></a>
### Microbit · U3 · micro:bit

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Microbit · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microbit](../../navigation/functional_block/connector/microbit/README.md) / [example_0002](../functional_block_connector_microbit/example/example_0002/README.md) | U3 micro:bit (unmatched) |

<a name="circuit-12"></a>
### Power · J1 · POWER_JACKPTH_LOCK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0019](../functional_block_connector_power/example/example_0019/README.md) | J1 POWER_JACKPTH_LOCK (unmatched) |

<a name="circuit-13"></a>
### Switch · S1 · SWITCH-SPDT-PTH-11.6X4.0MM

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0513](../functional_block_input_switch/example/example_0513/README.md) | S1 SWITCH-SPDT-PTH-11.6X4.0MM (unmatched) |

<a name="circuit-14"></a>
### Debug port · J2 · CORTEX_DEBUGPTH

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Debug port · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0026](../functional_block_programming_debug_port/example/example_0026/README.md) | J2 CORTEX_DEBUGPTH (unmatched) |

<a name="circuit-15"></a>
### Reset · C8 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Reset · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0135](../functional_block_programming_reset/example/example_0135/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-16"></a>
### Test contacts · 4 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0694](../functional_block_test_contact/example/example_0694/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B28 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0695](../functional_block_test_contact/example/example_0695/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B29 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1117](../functional_block_test_contact/example/example_1117/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B30 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0696](../functional_block_test_contact/example/example_0696/README.md) | TP4 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 supplies host signals. S1 grounds a controller input in one position. J9 carries VCC instead of the 3.3V on J6 to J8. U1 drives DRV8835 MODE and both input pairs via P2.0 through P2.4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

30 blocks · 191 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B15) | Bridge B outputs | BO1 and BO2 reach U4 bridge B. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B16) | Bridge A outputs | AO1 and AO2 reach U4 bridge A. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B17) | Host analog inputs | ANALOG_0 and ANALOG_1 reach U3 with 3.3V and GND contacts. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B18) | Host mixed I/O | ANALOG_2 and DIGITAL_8 reach U3 with 3.3V and GND contacts. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B19) | Host digital I/O | DIGITAL_12 and DIGITAL_14 reach U3 with 3.3V and GND contacts. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B20) | Servo control | SERVO_15 and SERVO_16 reach U3 with VCC and GND contacts. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B21) | Host I²C | SDA and SCL reach both the micro:bit interface and U1 with 3.3V and GND. |
<!-- catalogue-blocks:end -->

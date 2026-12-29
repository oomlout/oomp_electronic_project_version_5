# Hardware/Serial Controlled Motor Driver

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

OOMP matched **25 of 29 eligible references (86.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C8, C9 | 6 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C11 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C12 | 2 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R7, R8 | 5 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J8 | CORTEX_DEBUGPTH | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| U1 | CY8C4245LQI-483 | QFN-40 | No supported OOMP component family could be inferred. |
| U2 | DRV8835 | WSON-12 | No supported OOMP component family could be inferred. |
| U$3 | SPX3819M5_3_3 | SOT-23-5-VREG | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Controlled_Motor_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [motor](../../navigation/board_pattern/drive/motor/README.md) / [example_0017](../board_pattern_drive_motor/example/example_0017/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Serial Controlled Motor Driver modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0782/README.md) · [UART](../interface_digital_uart/example/example_0400/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0369/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0632/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0710/README.md) |

[Linear regulator](#circuit-1) | [Pullups · I²C](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Motor](#circuit-5) | [Capacitor](#circuit-6) | [Rail bias](#circuit-7) | [Strap](#circuit-8) | [Bridge A outputs header](#circuit-9) | [Data only header](#circuit-10) | [I²C header](#circuit-11) | [Power header](#circuit-12) | [Return only header](#circuit-13) | [Power header](#circuit-14) | [VIN rail bypass](#circuit-15) | [Debug port](#circuit-16) | [Reset](#circuit-17)

<a name="circuit-1"></a>
### Linear regulator · U$3 · SPX3819M5_3_3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [spx3819](../../navigation/functional_block/power_supply/linear_regulator/spx3819/README.md) / [example_0004](../functional_block_power_supply_linear_regulator_spx3819/example/example_0004/README.md) | U$3 SPX3819M5_3_3 (unmatched) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · JP5 JUMPER-PAD-2 (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · 2 × 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0293](../functional_block_communication_i2c_pullups/example/example_0293/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP6 JUMPER-PAD-3-NOYES_SILK (unmatched) |
| [B3 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0294](../functional_block_communication_i2c_pullups/example/example_0294/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP7 JUMPER-PAD-3-NOYES_SILK (unmatched) |

<a name="circuit-3"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0829](../functional_block_indicator_activity/example/example_0829/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R6 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · CY8C4245LQI-483

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [cy8c4245](../../navigation/functional_block/controller/microcontroller/cy8c4245/README.md) / [example_0002](../functional_block_controller_microcontroller_cy8c4245/example/example_0002/README.md) | U1 CY8C4245LQI-483 (unmatched) |

<a name="circuit-5"></a>
### Motor · U2 · DRV8835

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Motor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8835](../../navigation/functional_block/drive/motor/drv8835/README.md) / [example_0004](../functional_block_drive_motor_drv8835/example/example_0004/README.md) | U2 DRV8835 (unmatched) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-6"></a>
### Capacitor · 4 × 1.0uF · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1511](../functional_block_analog_capacitor/example/example_1511/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B8 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1515](../functional_block_analog_capacitor/example/example_1515/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B9 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1516](../functional_block_analog_capacitor/example/example_1516/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B10 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1512](../functional_block_analog_capacitor/example/example_1512/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1513](../functional_block_analog_capacitor/example/example_1513/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B12 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1514](../functional_block_analog_capacitor/example/example_1514/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-7"></a>
### Rail bias · 2 × 1 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1810](../functional_block_analog_rail_bias/example/example_1810/README.md) | [R1 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B14 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1811](../functional_block_analog_rail_bias/example/example_1811/README.md) | [R2 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B15 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1812](../functional_block_analog_rail_bias/example/example_1812/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-8"></a>
### Strap · 4 × JUMPER-PAD-2

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0932](../functional_block_configuration_strap/example/example_0932/README.md) | JP1 JUMPER-PAD-2 (unmatched) |
| [B17 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0933](../functional_block_configuration_strap/example/example_0933/README.md) | JP2 JUMPER-PAD-2 (unmatched) |
| [B18 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0934](../functional_block_configuration_strap/example/example_0934/README.md) | JP3 JUMPER-PAD-2 (unmatched) |
| [B19 · Strap · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0935](../functional_block_configuration_strap/example/example_0935/README.md) | JP4 JUMPER-PAD-2 (unmatched) |

<a name="circuit-9"></a>
### Bridge A outputs header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Bridge A outputs header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2619](../functional_block_connector_header/example/example_2619/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J1 DNP (unmatched) |
| [B22 · Bridge B outputs header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2621](../functional_block_connector_header/example/example_2621/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J3 DNP (unmatched) |

<a name="circuit-10"></a>
### Data only header · J2 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Data only header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2620](../functional_block_connector_header/example/example_2620/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J2 DNP (unmatched) |

<a name="circuit-11"></a>
### I²C header · J4 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · I²C header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2622](../functional_block_connector_header/example/example_2622/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J4 DNP (unmatched) |

<a name="circuit-12"></a>
### Power header · J5 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Power header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2623](../functional_block_connector_header/example/example_2623/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J5 DNP (unmatched) |

<a name="circuit-13"></a>
### Return only header · J6 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Return only header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2624](../functional_block_connector_header/example/example_2624/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J6 DNP (unmatched) |

<a name="circuit-14"></a>
### Power header · J7 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Power header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2625](../functional_block_connector_header/example/example_2625/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | J7 DNP (unmatched) |

<a name="circuit-15"></a>
### VIN rail bypass · 2 × 10uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · VIN rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1301](../functional_block_power_supply_bypass/example/example_1301/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B28 · VIN rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1302](../functional_block_power_supply_bypass/example/example_1302/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
| [B29 · VIN rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1302](../functional_block_power_supply_bypass/example/example_1302/README.md) | [C12 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-16"></a>
### Debug port · J8 · CORTEX_DEBUGPTH

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Debug port · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0049](../functional_block_programming_debug_port/example/example_0049/README.md) | J8 CORTEX_DEBUGPTH (unmatched) |

<a name="circuit-17"></a>
### Reset · C7 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Reset · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0195](../functional_block_programming_reset/example/example_0195/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 to JP4 ground mode inputs. JP5 can feed VCC from the local regulator. J1 to J7 are DNP. U1 drives DRV8835 MODE and both input pairs via P2.0 through P2.4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 146 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B20) | Bridge A outputs | DNP row carries U2 AOUT1 and AOUT2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B21) | Selectable serial bus | DNP row shares TX/SDA/MISO and RX/SCL/MOSI at U1. CLK_IN and SS_IN support SPI. Check mode and JP6. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B22) | Bridge B outputs | DNP row carries U2 BOUT1 and BOUT2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B23) | Expansion and configuration | DNP row has SDA_OUT, SCL_OUT, CONFIG_IN and CONFIG_OUT on U1. Check JP7 pull-ups. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B24) | Bridge supply | Both DNP contacts share VIN with U2 and the regulator. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B25) | Bridge return | Both DNP contacts share GND with U2. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B26) | Logic supply | DNP contact shares VCC with U2 logic. JP5 selects local regulator feed. |
<!-- catalogue-blocks:end -->

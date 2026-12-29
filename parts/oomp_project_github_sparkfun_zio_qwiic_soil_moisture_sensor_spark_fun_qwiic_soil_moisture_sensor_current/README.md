# EAGLE/SparkFun Qwiic Soil Moisture Sensor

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6 | 2 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ICSP1 | 3x2 M | 2X03 | No supported OOMP component family could be inferred. |
| J1 | JST-SH-4P-1.0 | JST-SH-4P | No supported OOMP component family could be inferred. |
| U1 | Tiny85-20-SMT | SO08-EIAJ_MCU | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Zio-Qwiic-Soil-Moisture-Sensor)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [moisture](../../navigation/board_pattern/sensor/moisture/README.md) / [soil](../../navigation/board_pattern/sensor/moisture/soil/README.md) / [example_0004](../board_pattern_sensor_moisture_soil/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Qwiic Soil Moisture Sensor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0818/README.md) · [SPI](../interface_digital_spi/example/example_0360/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0388/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0659/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0737/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0731/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0290/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[I²C · JST SH](#circuit-1) | [Pullups · I²C](#circuit-2) | [Activity](#circuit-3) | [Indicator](#circuit-4) | [Microcontroller](#circuit-5) | [Rail bias](#circuit-6) | [Debug port](#circuit-7) | [Reset bias](#circuit-8)

<a name="circuit-1"></a>
### I²C · JST SH · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0166](../functional_block_connector_i2c_qwiic/example/example_0166/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | J1 JST-SH-4P-1.0 (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R4 · 4.7K ±1%

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0307](../functional_block_communication_i2c_pullups/example/example_0307/README.md) | [R4 4.7K ±1%](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7K ±1%](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP3 SMT-JUMPER_3_2-NC_TRACE (unmatched) |

<a name="circuit-3"></a>
### Activity · D2 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0850](../functional_block_indicator_activity/example/example_0850/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 1.5K ±1%](https://oom.lt/electronic_resistor_0603_1500_ohm) |

<a name="circuit-4"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0327](../functional_block_indicator_status_power/example/example_0327/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1.5K ±1%](https://oom.lt/electronic_resistor_0603_1500_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · Tiny85-20-SMT

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [example_0013](../functional_block_controller_microcontroller_attiny85/example/example_0013/README.md)<br>↳ Local bypass · C1 100nF ±10% 50V · +3V3 to GND (inferred, 1.68 mm) | U1 Tiny85-20-SMT (unmatched) |
| [B7 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1331](../functional_block_power_supply_bypass/example/example_1331/README.md) | [C1 100nF ±10% 50V](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Rail bias · R7 · 100K ±1%

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1865](../functional_block_analog_rail_bias/example/example_1865/README.md) | [R7 100K ±1%](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-7"></a>
### Debug port · ICSP1 · 3x2 M

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Debug port · ICSP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0053](../functional_block_programming_debug_port/example/example_0053/README.md) | ICSP1 3x2 M (unmatched) |

<a name="circuit-8"></a>
### Reset bias · R8 · 10K ±1%

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c89b5c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0155](../functional_block_programming_reset_bias/example/example_0155/README.md) | [R8 10K ±1%](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 shares SCL/SCK and SDA/MOSI with ICSP1. ICSP1 adds RST and MISO. R7 biases ADC and R8 biases reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 41 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

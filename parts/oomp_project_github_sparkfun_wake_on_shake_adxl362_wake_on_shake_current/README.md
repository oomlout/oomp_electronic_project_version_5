# Hardware/ADXL362WakeOnShake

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

OOMP matched **11 of 20 eligible references (55.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | RB751 | SOD-523 | Component family was inferred, but package size was not. |
| D2 | RB751 | SOD-523 | Component family was inferred, but package size was not. |
| J1 | PROG_HDR | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | FTDI_DEVICE | FTDI_DEVICE_SIDE | No supported OOMP component family could be inferred. |
| JP2 | M02-JST-2MM-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | IRF7509 | MSOP8 | Component family was inferred, but package size was not. |
| U1 | ADXL362 | ADXL362-1_1 | No supported OOMP component family could be inferred. |
| U2 | ATTINY2313A | SOP20W | No supported OOMP component family could be inferred. |
| U3 | ADP160-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Wake_on_shake)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [acceleration](../../navigation/board_pattern/sensor/motion/acceleration/README.md) / [example_0032](../board_pattern_sensor_motion_acceleration/example/example_0032/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ADXL362 Wake On Shake modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0446/README.md) · [UART](../interface_digital_uart/example/example_0528/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0913/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0628/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0816/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0368/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Load switch](#circuit-1) | [Microcontroller](#circuit-2) | [Linear regulator](#circuit-3) | [Motion sensor](#circuit-4) | [Rail bias](#circuit-5) | [Power · JST](#circuit-6) | [Power header](#circuit-7) | [Power and data header](#circuit-8) | [GPIO header](#circuit-9) | [Uart](#circuit-10) | [V_BATT rail bypass](#circuit-11) | [Isp](#circuit-12) | [Reset bias](#circuit-13)

<a name="circuit-1"></a>
### Load switch · Q1 · IRF7509

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load switch · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0029](../functional_block_power_supply_load_switch/example/example_0029/README.md) | Q1 IRF7509 (unmatched) · [R1 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R2 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · D1 RB751 (unmatched) · D2 RB751 (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · U2 · ATTINY2313A

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny2313](../../navigation/functional_block/controller/microcontroller/attiny2313/README.md) / [example_0001](../functional_block_controller_microcontroller_attiny2313/example/example_0001/README.md) | U2 ATTINY2313A (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U3 · ADP160-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adp160](../../navigation/functional_block/power_supply/linear_regulator/adp160/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_adp160/example/example_0003/README.md)<br>↳ Output bypass · C3 1uF · 3.3V to GND<br>↳ Output bypass · C4 .1uF · 3.3V to GND | U3 ADP160-3.3 (unmatched) · [C4 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Motion sensor · U1 · ADXL362

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [adxl362](../../navigation/functional_block/sensor/motion/adxl362/README.md) / [example_0002](../functional_block_sensor_motion_adxl362/example/example_0002/README.md)<br>↳ Local bypass · C1 .1uF · 3.3V to GND (inferred, 2.75 mm) | U1 ADXL362 (unmatched) |
| [B11 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1455](../functional_block_power_supply_bypass/example/example_1455/README.md) | [C1 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2213](../functional_block_analog_rail_bias/example/example_2213/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Power · JST · JP2 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power · JST · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0080](../functional_block_connector_battery/example/example_0080/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 M02-JST-2MM-SMT (unmatched) |

<a name="circuit-7"></a>
### Power header · JP5 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3029](../functional_block_connector_header/example/example_3029/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### Power and data header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3030](../functional_block_connector_header/example/example_3030/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-9"></a>
### GPIO header · JP7 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · GPIO header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3031](../functional_block_connector_header/example/example_3031/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP7 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-10"></a>
### Uart · JP1 · FTDI_DEVICE

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Uart · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0042](../functional_block_connector_uart/example/example_0042/README.md) | JP1 FTDI_DEVICE (unmatched) |

<a name="circuit-11"></a>
### V_BATT rail bypass · C2 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · V_BATT rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1456](../functional_block_power_supply_bypass/example/example_1456/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-12"></a>
### Isp · J1 · PROG_HDR

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Isp · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0032](../functional_block_programming_isp/example/example_0032/README.md) | J1 PROG_HDR (unmatched) |

<a name="circuit-13"></a>
### Reset bias · R3 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0182](../functional_block_programming_reset_bias/example/example_0182/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 exposes SPI shared with ADXL362 plus reset. JP1 takes UART, JP7 GPIO and JP3 VOUT and OVERRIDE. ACTIVE and OVERRIDE reach Q1 independently.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 87 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | Battery access | Access the battery connections · Exposes GND, V_BATT |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Switched output and override | VOUT comes from Q1. OVERRIDE reaches the gate through D1. Ground is shared. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | AVR digital I/O | The five pins reach PB0 through PB3 and PD6. |
<!-- catalogue-blocks:end -->

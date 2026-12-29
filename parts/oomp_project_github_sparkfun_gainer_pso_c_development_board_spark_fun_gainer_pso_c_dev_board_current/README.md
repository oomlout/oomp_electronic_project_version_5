# Hardware/SparkFun_Gainer_PSoC_Dev_Board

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

OOMP matched **28 of 32 eligible references (87.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3, JP5, JP6, JP7, JP8 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R5, R6 | 5 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel`](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$12, U$13, U$14, U$15 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTC | PTC-1206 | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | CY8C29466-24SOIC | SOIC28 | No supported OOMP component family could be inferred. |
| X2 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Gainer_PSoC_Development_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [psoc](../../navigation/board_pattern/mcu/psoc/README.md) / [example_0001](../board_pattern_mcu_psoc/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Gainer PSo C Dev Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0393/README.md) · [UART](../interface_digital_uart/example/example_0204/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0307/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0344/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0350/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Indicator](#circuit-2) | [Microcontroller](#circuit-3) | [Resistor](#circuit-4) | [Usb uart](#circuit-5) | [Data only header](#circuit-6) | [GPIO header](#circuit-7) | [I²C header](#circuit-8) | [Return only header](#circuit-9) | [Power header](#circuit-10) | [UART header](#circuit-11) | [USB](#circuit-12) | [Switch](#circuit-13) | [5V rail bypass](#circuit-14) | [3.3V rail bypass](#circuit-15) | [Overcurrent](#circuit-16)

<a name="circuit-1"></a>
### Activity · LED1206 · RX + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0576](../functional_block_indicator_activity/example/example_0576/README.md) | [LED2 LED1206](https://oom.lt/electronic_led_1206) · [R2 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B3 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0577](../functional_block_indicator_activity/example/example_0577/README.md) | [LED4 RX](https://oom.lt/electronic_led_0603) · [R4 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B4 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0578](../functional_block_indicator_activity/example/example_0578/README.md) | [LED3 TX](https://oom.lt/electronic_led_0603) · [R3 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Indicator · LED1 · Power

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0235](../functional_block_indicator_status_power/example/example_0235/README.md) | [LED1 Power](https://oom.lt/electronic_led_1206) · [R1 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-3"></a>
### Microcontroller · U1 · CY8C29466-24SOIC

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [cy8c29466](../../navigation/functional_block/controller/microcontroller/cy8c29466/README.md) / [example_0001](../functional_block_controller_microcontroller_cy8c29466/example/example_0001/README.md) | U1 CY8C29466-24SOIC (unmatched) |

<a name="circuit-4"></a>
### Resistor · 2 × 1K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0765](../functional_block_analog_resistor/example/example_0765/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B7 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0766](../functional_block_analog_resistor/example/example_0766/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-5"></a>
### Usb uart · U2 · FT232RL

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Usb uart · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0010](../functional_block_communication_usb_uart_ft232/example/example_0010/README.md)<br>↳ Local bypass · C2 0.1uF · 5V to GND (inferred, 2.72 mm) | [U2 FT232RL](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) |
| [B21 · Local bypass for U2 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1359](../functional_block_power_supply_bypass/example/example_1359/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-6"></a>
### Data only header · 2 × 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1971](../functional_block_connector_header/example/example_1971/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP5 AIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1972](../functional_block_connector_header/example/example_1972/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP7 AOUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-7"></a>
### GPIO header · 2 × 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1973](../functional_block_connector_header/example/example_1973/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP6 DIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B12 · GPIO header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1974](../functional_block_connector_header/example/example_1974/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP8 DOUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### I²C header · JP9 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · I²C header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1975](../functional_block_connector_header/example/example_1975/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP9 ISSP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-9"></a>
### Return only header · JP2 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Return only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1976](../functional_block_connector_header/example/example_1976/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### Power header · 2 × 4 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1977](../functional_block_connector_header/example/example_1977/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B16 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1977](../functional_block_connector_header/example/example_1977/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-11"></a>
### UART header · JP4 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · UART header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0022](../functional_block_connector_uart/example/example_0022/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP4 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### USB · X2 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B18 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0260](../functional_block_connector_usb/example/example_0260/README.md) | X2 USBSMD (unmatched) |

<a name="circuit-13"></a>
### Switch · S1 · TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0532](../functional_block_input_switch/example/example_0532/README.md) | S1 TAC_SWITCHSMD (unmatched) |

<a name="circuit-14"></a>
### 5V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1359](../functional_block_power_supply_bypass/example/example_1359/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B23 · 5V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1146](../functional_block_power_supply_bypass/example/example_1146/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-15"></a>
### 3.3V rail bypass · C5 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1220](../functional_block_power_supply_bypass/example/example_1220/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-16"></a>
### Overcurrent · F1 · PTC

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0041](../functional_block_protection_overcurrent/example/example_0041/README.md) | F1 PTC (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP5 to JP8 expose analog inputs, digital inputs, analog outputs and digital outputs respectively. JP5.2 to .4 are distinct. JP9 has I2C and XRES. JP4 repeats the FT232 serial link. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 116 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Analog signals | Measure or supply an analog signal · Exposes AIN1, AIN2, AIN3, AIN4 · connects to U1 CY8C29466-24SOIC |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B10) | Analog signals | Measure or supply an analog signal · Exposes AOUT1, AOUT2, AOUT3, AOUT4 · connects to U1 CY8C29466-24SOIC |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B11) | Digital inputs | DIN1 through DIN4 reach four independent PSoC pins. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Digital outputs | DOUT1 through DOUT4 reach four independent PSoC pins. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B13) | I2C and reset | I2CSCL and I2CSDA accompany XRES, 5V and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Ground access | Connect the common return · Exposes GND |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Exposes 3.3V, 5V, GND |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Power rails | Exposes 3.3V, 5V, GND |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | UART serial | Connect serial transmit and receive lines · Exposes RX, TX · connects to U1 CY8C29466-24SOIC |
<!-- catalogue-blocks:end -->

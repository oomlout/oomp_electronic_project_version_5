# Hardware/Geiger_Counter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 50 eligible references (44.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 55 footprints. The last render placed 13 component models. Check model coverage for U$6, D2, Q3, LED2, Q1, D4, C2, LED1, U17, D3, X1, Q4, S2, U7, C5, U$7, Q2, C10, U$8, U10, F1, C6, D1, U8, S1, C4. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C7, C11 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C10 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q3 | 1 | [`electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403`](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R2 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_150000_ohm`](https://oom.lt/electronic_resistor_0603_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_1800_ohm`](https://oom.lt/electronic_resistor_0603_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12, R13 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2, U$3, U$4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 0.01uF | CAP-PTH-LARGE | Component family was inferred, but package size was not. |
| C5 | 0.01uF | CAP-PTH-LARGE | Component family was inferred, but package size was not. |
| C6 | 0.01uF | CAP-PTH-LARGE | Component family was inferred, but package size was not. |
| D1 | 1N4007 | DIODE-HV | Component family was inferred, but package size was not. |
| D2 | 1N4007 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| D3 | 1N4007 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| D4 | 1N4007 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| Q1 | MPSA42 | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MPSA18 | TO-92 | Component family was inferred, but package size was not. |
| Q4 | MPSA18 | TO-92 | Component family was inferred, but package size was not. |
| R6 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R8 | 10M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R9 | 10M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R14 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R15 | 10M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R16 | 15k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R17 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-DPDTGPI | GPI-152-3013 | No supported OOMP component family could be inferred. |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U7 | TRANSFORMERAUDIO | TRANSFORMER | No supported OOMP component family could be inferred. |
| U8 | ATMEGA328_SMT | TQFP32-08 | No supported OOMP component family could be inferred. |
| U10 | FT232RL-BASICSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U17 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| U$6 | DIODE-ZENERSMB | SMB-DIODE | No supported OOMP component family could be inferred. |
| U$7 | DIODE-ZENERSMB | SMB-DIODE | No supported OOMP component family could be inferred. |
| U$8 | GEIGER_TUBELND712 | GEIGER_TUBE | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Geiger_Counter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [radiation](../../navigation/board_pattern/sensor/radiation/README.md) / [example_0001](../board_pattern_sensor_radiation/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Geiger Counter modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0149/README.md) · [UART](../interface_digital_uart/example/example_0175/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0252/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0287/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0294/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0262/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0111/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0108/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Switching converter](#circuit-2) | [Charge pump](#circuit-3) | [Radiation sensor](#circuit-4) | [Activity](#circuit-5) | [Indicator](#circuit-6) | [Microcontroller](#circuit-7) | [Capacitor](#circuit-8) | [Rail bias](#circuit-9) | [Usb uart](#circuit-10) | [UART header](#circuit-11) | [USB](#circuit-12) | [Switch](#circuit-13) | [5V rail bypass](#circuit-14) | [Isp](#circuit-15) | [Overcurrent](#circuit-16)

<a name="circuit-1"></a>
### Reset · S2 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0141](../functional_block_programming_reset/example/example_0141/README.md) | S2 Reset (unmatched) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Switching converter · U7 · TRANSFORMERAUDIO

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switching converter · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [transformer](../../navigation/functional_block/power_supply/switching_converter/transformer/README.md) / [example_0001](../functional_block_power_supply_switching_converter_transformer/example/example_0001/README.md) | U7 TRANSFORMERAUDIO (unmatched) · Q1 MPSA42 (unmatched) · [Q3 MMBT4403](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) · Q4 MPSA18 (unmatched) · D1 1N4007 (unmatched) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R4 150k](https://oom.lt/electronic_resistor_0603_150000_ohm) · [R5 1.8k](https://oom.lt/electronic_resistor_0603_1800_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-3"></a>
### Charge pump · D2 · 1N4007

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Charge pump · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0019](../functional_block_power_supply_charge_pump/example/example_0019/README.md) | D2 1N4007 (unmatched) · D3 1N4007 (unmatched) · D4 1N4007 (unmatched) · C4 0.01uF (unmatched) · C5 0.01uF (unmatched) · C6 0.01uF (unmatched) · R9 10M (unmatched) · U$6 DIODE-ZENERSMB (unmatched) · U$7 DIODE-ZENERSMB (unmatched) |

<a name="circuit-4"></a>
### Radiation sensor · U$8 · GEIGER_TUBELND712

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Radiation sensor · U$8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [radiation](../../navigation/functional_block/sensor/radiation/README.md) / [geiger](../../navigation/functional_block/sensor/radiation/geiger/README.md) / [example_0001](../functional_block_sensor_radiation_geiger/example/example_0001/README.md) | U$8 GEIGER_TUBELND712 (unmatched) · R8 10M (unmatched) · R14 1M (unmatched) · R15 10M (unmatched) · Q2 MPSA18 (unmatched) · R16 15k (unmatched) · R17 1M (unmatched) |

<a name="circuit-5"></a>
### Activity · LED2 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0535](../functional_block_indicator_activity/example/example_0535/README.md) | [LED2 Green](https://oom.lt/electronic_led_1206_green) · [R13 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-6"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0219](../functional_block_indicator_status_power/example/example_0219/README.md) | [LED1 Red](https://oom.lt/electronic_led_1206_red) · [R12 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-7"></a>
### Microcontroller · U8 · ATMEGA328_SMT

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microcontroller · U8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0017](../functional_block_controller_microcontroller_atmega328/example/example_0017/README.md) | U8 ATMEGA328_SMT (unmatched) |

<a name="circuit-8"></a>
### Capacitor · C7 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1047](../functional_block_analog_capacitor/example/example_1047/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Rail bias · R6 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1254](../functional_block_analog_rail_bias/example/example_1254/README.md) | R6 10k (unmatched) |

<a name="circuit-10"></a>
### Usb uart · U10 · FT232RL-BASICSSOP

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Usb uart · U10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0009](../functional_block_communication_usb_uart_ft232/example/example_0009/README.md)<br>↳ Local bypass · C10 10uF · 5V to GND (inferred, 2.73 mm) | U10 FT232RL-BASICSSOP (unmatched) |
| [B15 · Local bypass for U10 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1146](../functional_block_power_supply_bypass/example/example_1146/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-11"></a>
### UART header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1834](../functional_block_connector_header/example/example_1834/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP2 debug](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### USB · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0251](../functional_block_connector_usb/example/example_0251/README.md) | X1 USBSMD (unmatched) |

<a name="circuit-13"></a>
### Switch · S1 · SWITCH-DPDTGPI

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0518](../functional_block_input_switch/example/example_0518/README.md) | S1 SWITCH-DPDTGPI (unmatched) |

<a name="circuit-14"></a>
### 5V rail bypass · C11 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 5V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1081](../functional_block_power_supply_bypass/example/example_1081/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-15"></a>
### Isp · U17 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Isp · U17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0014](../functional_block_programming_isp/example/example_0014/README.md) | U17 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-16"></a>
### Overcurrent · F1 · PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0038](../functional_block_protection_overcurrent/example/example_0038/README.md) | F1 PTCSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 exposes UART, pulse OUT and reset while U17 carries ISP. C3 couples DTR. S1 switches the converter feed and HV branch. C7 pad 2 is isolated on N$13 in both originals. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 159 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | UART serial | Connect serial transmit and receive lines · Exposes 5V, GND, MCU_RX, MCU_TX, OUT, RST · connects to U8 ATMEGA328_SMT / U10 FT232RL-BASICSSOP |
<!-- catalogue-blocks:end -->

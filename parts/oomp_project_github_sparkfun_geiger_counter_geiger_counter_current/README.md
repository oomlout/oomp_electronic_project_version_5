# Hardware/Geiger_Counter

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 50 eligible references (44.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 55 footprints. The last render placed 13 component models.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radiation_counter](../../navigation/board_pattern/radiation_counter/README.md) / [sparkfun](../../navigation/board_pattern/radiation_counter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Geiger Counter modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Protection](#protection-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/programming/reset/sparkfun/spar_510018/README.md) | S2 Reset (unmatched) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/programming/isp/sparkfun/spar_510018/README.md) | U17 AVR_SPI_PRG_6PTH (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Oscillator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [transformer](../../navigation/functional_block/power_supply/switching_converter/transformer/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/transformer/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/power_supply/switching_converter/transformer/sparkfun/spar_510018/README.md) | U7 TRANSFORMERAUDIO (unmatched) · Q1 MPSA42 (unmatched) · [Q3 MMBT4403](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) · Q4 MPSA18 (unmatched) · D1 1N4007 (unmatched) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R4 150k](https://oom.lt/electronic_resistor_0603_150000_ohm) · [R5 1.8k](https://oom.lt/electronic_resistor_0603_1800_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B3 · High voltage rail](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [sparkfun](../../navigation/functional_block/power_supply/charge_pump/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/power_supply/charge_pump/sparkfun/spar_510018/README.md) | D2 1N4007 (unmatched) · D3 1N4007 (unmatched) · D4 1N4007 (unmatched) · C4 0.01uF (unmatched) · C5 0.01uF (unmatched) · C6 0.01uF (unmatched) · R9 10M (unmatched) · U$6 DIODE-ZENERSMB (unmatched) · U$7 DIODE-ZENERSMB (unmatched) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_510018/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_701cca_b9](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_701cca_b9/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pulse output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [radiation](../../navigation/functional_block/sensor/radiation/README.md) / [geiger](../../navigation/functional_block/sensor/radiation/geiger/README.md) / [sparkfun](../../navigation/functional_block/sensor/radiation/geiger/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/sensor/radiation/geiger/sparkfun/spar_510018/README.md) | U$8 GEIGER_TUBELND712 (unmatched) · R8 10M (unmatched) · R14 1M (unmatched) · R15 10M (unmatched) · Q2 MPSA18 (unmatched) · R16 15k (unmatched) · R17 1M (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/indicator/activity/sparkfun/spar_510018/README.md) | [LED2 Green](https://oom.lt/electronic_led_1206_green) · [R13 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/indicator/status/power/sparkfun/spar_510018/README.md) | [LED1 Red](https://oom.lt/electronic_led_1206_red) · [R12 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ATMEGA328_SMT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_510018/README.md) | U8 ATMEGA328_SMT (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/analog/capacitor/sparkfun/spar_510018/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_510018/README.md) | R6 10k (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_510018/README.md) | U10 FT232RL-BASICSSOP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/connector/header/sparkfun/spar_510018/README.md) | [JP2 debug](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B12 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/connector/usb/sparkfun/spar_510018/README.md) | X1 USBSMD (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/input/switch/sparkfun/spar_510018/README.md) | S1 SWITCH-DPDTGPI (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510018&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_510018](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_510018/README.md) | F1 PTCSMD (unmatched) |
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

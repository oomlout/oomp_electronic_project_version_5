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

OOMP matched **27 of 32 eligible references (84.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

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
| U$12, U$13, U$14, U$15 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTC | PTC-1206 | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | CY8C29466-24SOIC | SOIC28 | No supported OOMP component family could be inferred. |
| U2 | FT232RL | SSOP28DB | No supported OOMP component family could be inferred. |
| X2 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Gainer_PSoC_Development_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [psoc](../../navigation/board_pattern/mcu_breakout/psoc/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/psoc/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Gainer PSo C Dev Board modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/indicator/activity/sparkfun/spar_5fa4ef/README.md) | [LED2 LED1206](https://oom.lt/electronic_led_1206) · [R2 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/indicator/status/power/sparkfun/spar_5fa4ef/README.md) | [LED1 Power](https://oom.lt/electronic_led_1206) · [R1 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5fa4ef_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_5fa4ef_b3/README.md) | [LED4 RX](https://oom.lt/electronic_led_0603) · [R4 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5fa4ef_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_5fa4ef_b4/README.md) | [LED3 TX](https://oom.lt/electronic_led_0603) · [R3 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · CY8C29466-24SOIC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [cy8c29466](../../navigation/functional_block/controller/microcontroller/cy8c29466/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/cy8c29466/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/controller/microcontroller/cy8c29466/sparkfun/spar_5fa4ef/README.md) | U1 CY8C29466-24SOIC (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/analog/resistor/sparkfun/spar_5fa4ef/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_5fa4ef_b7](../../navigation/functional_block/analog/resistor/sparkfun/spar_5fa4ef_b7/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_5fa4ef/README.md) | U2 FT232RL (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Analog signals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef/README.md) | [JP5 AIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Analog signals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef_b10](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef_b10/README.md) | [JP7 AOUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Digital inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef_b11](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef_b11/README.md) | [JP6 DIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B12 · Digital outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef_b12](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef_b12/README.md) | [JP8 DOUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B13 · I2C and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef_b13](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef_b13/README.md) | [JP9 ISSP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B14 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef_b14](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef_b14/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B15 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef_b15](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef_b15/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B16 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5fa4ef_b15](../../navigation/functional_block/connector/header/sparkfun/spar_5fa4ef_b15/README.md) | [JP3 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B17 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/connector/uart/sparkfun/spar_5fa4ef/README.md) | [JP4 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/connector/usb/sparkfun/spar_5fa4ef/README.md) | X2 USBSMD (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/input/switch/sparkfun/spar_5fa4ef/README.md) | S1 TAC_SWITCHSMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_d7f939](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_d7f939/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_d7f939](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_d7f939/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_90b4c5](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_90b4c5/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_701cca_b9](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_701cca_b9/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fa4ef&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_5fa4ef](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_5fa4ef/README.md) | F1 PTC (unmatched) |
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

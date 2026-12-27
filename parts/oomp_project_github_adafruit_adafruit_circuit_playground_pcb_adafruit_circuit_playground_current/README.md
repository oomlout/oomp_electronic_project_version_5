# Adafruit Circuit Playground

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

OOMP matched **30 of 56 eligible references (53.6%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 110 other references. The PCB contains 83 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C6, C7, C9 | 6 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC4 | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R8 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6, R7, R10, R13, R14 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15, R22 | 2 | [`electronic_resistor_array_4_x_0603_convex_1000000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R21 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | 3-6VDC | JSTPH2 | No supported OOMP component family could be inferred. |
| CN1 | MicroB USB | 4UCONN_20329_V2 | Component family was inferred, but package size was not. |
| D1 | SCHOTTKY (1A) | SOD-123 | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY (1A) | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | ATMEGA32U4-MU | TQFN44_7MM | No supported OOMP component family could be inferred. |
| IC2 | LMV358?MM | MSOP08 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED2 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED3 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED4 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED5 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED6 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED7 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED8 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED9 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED10 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| Q1 | MMBT2222 | SOT23-WIDE | Component family was inferred, but package size was not. |
| RESET0 | KMR2 | BTN_KMR2_4.6X2.8 | PCB pad count or mounting type conflicts with the inferred part. |
| SP1 | 8MM | BUZZER_SMT_5MM | No supported OOMP component family could be inferred. |
| SW1 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW2 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SWITCH0 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| THM1 | 10K | _0402 | No supported OOMP component family could be inferred. |
| U1 | SPW2430 | SPW2430HR5H-B | No supported OOMP component family could be inferred. |
| U2 | ALS-PT19-315C | ALS-PT19-315C | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Circuit-Playground-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wearable](../../navigation/board_pattern/mcu_breakout/wearable/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/wearable/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Circuit Playground modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Clock](#clock-blocks) | [Input](#input-blocks) | [Test](#test-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Temperature](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [thermistor](../../navigation/functional_block/sensor/thermistor/README.md) / [adafruit](../../navigation/functional_block/sensor/thermistor/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/sensor/thermistor/adafruit/adaf_6c20dd/README.md) | THM1 10K (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Light sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [light](../../navigation/functional_block/sensor/light/README.md) / [adafruit](../../navigation/functional_block/sensor/light/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/sensor/light/adafruit/adaf_6c20dd/README.md) | U2 ALS-PT19-315C (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · LIS3DH](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis3dh](../../navigation/functional_block/sensor/motion/lis3dh/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/lis3dh/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/sensor/motion/lis3dh/adafruit/adaf_6c20dd/README.md) | [IC4 LIS3DH](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_6c20dd/README.md) | D6 SEWTAP-ALLIGATOR (unmatched) · GND3TAP0 SEWTAP-ALLIGATOR (unmatched) · GNDTAP0 SEWTAP-ALLIGATOR (unmatched) · GNDTAP2 SEWTAP-ALLIGATOR (unmatched) · IO10 SEWTAP-ALLIGATOR (unmatched) · IO12 SEWTAP-ALLIGATOR (unmatched) · IO9 SEWTAP-ALLIGATOR (unmatched) · RX0 SEWTAP-ALLIGATOR (unmatched) · SCL0 SEWTAP-ALLIGATOR (unmatched) · SDA0 SEWTAP-ALLIGATOR (unmatched) · TX0 SEWTAP-ALLIGATOR (unmatched) · UNK3.3VTAP0 SEWTAP-ALLIGATOR (unmatched) · UNK3V3TAP2 SEWTAP-ALLIGATOR (unmatched) · VCC2 SEWTAP-ALLIGATOR (unmatched) |
| [B31 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/connector/jst/adafruit/adaf_6c20dd/README.md) | BATT0 3-6VDC (unmatched) |
| [B32 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/connector/usb/adafruit/adaf_6c20dd/README.md) | CN1 MicroB USB (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_6c20dd/README.md) | [R15 1M](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000000_ohm_8_pin) |
| [B5 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_6c20dd_b5](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_6c20dd_b5/README.md) | [R22 1M](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000000_ohm_8_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/indicator/status/power/adafruit/adaf_6c20dd/README.md) | [PWR0 GREEN](https://oom.lt/electronic_led_0805_green) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/indicator/activity/adafruit/adaf_6c20dd/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B33 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd/README.md) | LED1 WS2812B3535 (unmatched) |
| [B34 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b34](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b34/README.md) | LED10 WS2812B3535 (unmatched) |
| [B35 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b35](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b35/README.md) | LED2 WS2812B3535 (unmatched) |
| [B36 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b36](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b36/README.md) | LED3 WS2812B3535 (unmatched) |
| [B37 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b37](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b37/README.md) | LED4 WS2812B3535 (unmatched) |
| [B38 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b38](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b38/README.md) | LED5 WS2812B3535 (unmatched) |
| [B39 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b39](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b39/README.md) | LED6 WS2812B3535 (unmatched) |
| [B40 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b40](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b40/README.md) | LED7 WS2812B3535 (unmatched) |
| [B41 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b41](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b41/README.md) | LED8 WS2812B3535 (unmatched) |
| [B42 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_6c20dd_b42](../../navigation/functional_block/indicator/status/adafruit/adaf_6c20dd_b42/README.md) | LED9 WS2812B3535 (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · ATMEGA32U4-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/adaf_6c20dd/README.md) | IC1 ATMEGA32U4-MU (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_6c20dd/README.md) | [U3 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B47 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6c20dd/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B48 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6c20dd_b48](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6c20dd_b48/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B49 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6c20dd_b49](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6c20dd_b49/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B50 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6c20dd_b50](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6c20dd_b50/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B51 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6c20dd_b51](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6c20dd_b51/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B52 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6c20dd_b52](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6c20dd_b52/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [adafruit](../../navigation/functional_block/analog/amplifier/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/analog/amplifier/adafruit/adaf_6c20dd/README.md) | IC2 LMV358MM (unmatched) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6c20dd/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6c20dd_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6c20dd_b13/README.md) | [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B14 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/analog/diode/adafruit/adaf_6c20dd/README.md) | [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B15 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6c20dd_b15](../../navigation/functional_block/analog/diode/adafruit/adaf_6c20dd_b15/README.md) | [D1 SCHOTTKY (1A)](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B16 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_6c20dd_b16](../../navigation/functional_block/analog/diode/adafruit/adaf_6c20dd_b16/README.md) | [D2 SCHOTTKY (1A)](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6c20dd/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6c20dd_b18](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6c20dd_b18/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6c20dd_b19](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6c20dd_b19/README.md) | [R14 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6c20dd_b20](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6c20dd_b20/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6c20dd_b21](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6c20dd_b21/README.md) | [R11 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/analog/resistor/adafruit/adaf_6c20dd/README.md) | [R21 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_6c20dd_b23](../../navigation/functional_block/analog/resistor/adafruit/adaf_6c20dd_b23/README.md) | [R9 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_6c20dd_b24](../../navigation/functional_block/analog/resistor/adafruit/adaf_6c20dd_b24/README.md) | [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B25 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_6c20dd_b25](../../navigation/functional_block/analog/resistor/adafruit/adaf_6c20dd_b25/README.md) | [R1 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B26 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_6c20dd_b26](../../navigation/functional_block/analog/resistor/adafruit/adaf_6c20dd_b26/README.md) | [R2 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B27 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/analog/transistor/adafruit/adaf_6c20dd/README.md) | Q1 MMBT2222 (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Microphone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [adafruit](../../navigation/functional_block/audio/microphone/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/audio/microphone/adafruit/adaf_6c20dd/README.md) | U1 SPW2430 (unmatched) |
| [B29 · Speaker](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speaker](../../navigation/functional_block/audio/speaker/README.md) / [adafruit](../../navigation/functional_block/audio/speaker/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/audio/speaker/adafruit/adaf_6c20dd/README.md) | SP1 8MM (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/clock/crystal/adafruit/adaf_6c20dd/README.md) | Y1 8MHz (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B43 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/input/switch/adafruit/adaf_6c20dd/README.md) | SWITCH0 EG1390 (unmatched) |
| [B44 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6c20dd_b44](../../navigation/functional_block/input/switch/adafruit/adaf_6c20dd_b44/README.md) | SW1 EVQQ (unmatched) |
| [B45 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6c20dd_b45](../../navigation/functional_block/input/switch/adafruit/adaf_6c20dd_b45/README.md) | SW2 EVQQ (unmatched) |
| [B46 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6c20dd_b46](../../navigation/functional_block/input/switch/adafruit/adaf_6c20dd_b46/README.md) | RESET0 KMR2 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B53 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_6c20dd](../../navigation/functional_block/test/contact/adafruit/adaf_6c20dd/README.md) | TP1 MISO (unmatched) |
| [B54 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_6c20dd_b54](../../navigation/functional_block/test/contact/adafruit/adaf_6c20dd_b54/README.md) | TP4 MOSI (unmatched) |
| [B55 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_6c20dd_b55](../../navigation/functional_block/test/contact/adafruit/adaf_6c20dd_b55/README.md) | TP3 RST (unmatched) |
| [B56 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_6c20dd_b56](../../navigation/functional_block/test/contact/adafruit/adaf_6c20dd_b56/README.md) | TP2 SCK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SPI motion sensor, analog microphone through IC2 and Q1 speaker drive. The outer contacts are sewing tabs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

56 blocks · 250 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check SP1 fit. Its 8MM value uses BUZZER_SMT_5MM lands.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED6](oomp_normalized/presentation/functional_blocks.html#B39) → [LED7](oomp_normalized/presentation/functional_blocks.html#B40) → [LED8](oomp_normalized/presentation/functional_blocks.html#B41) → [LED9](oomp_normalized/presentation/functional_blocks.html#B42) → [LED10](oomp_normalized/presentation/functional_blocks.html#B34) → [LED2](oomp_normalized/presentation/functional_blocks.html#B35) → [LED1](oomp_normalized/presentation/functional_blocks.html#B33) → [LED3](oomp_normalized/presentation/functional_blocks.html#B36) → [LED4](oomp_normalized/presentation/functional_blocks.html#B37) → [LED5](oomp_normalized/presentation/functional_blocks.html#B38)

Input side · IC1.8

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

# Hardware/Interactive_SparkFun_Badge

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

OOMP matched **13 of 24 eligible references (54.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 20mm coincell | BATTCON_20MM_4LEGS | No supported OOMP component family could be inferred. |
| D3 | DIODE-ZENER3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | DIODE-ZENER3.3V | SOD-323 | Component family was inferred, but package size was not. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPDTSMD | AYZ0202 | check pole mapping |
| SG1 | BUZZERSMD2 | BUZZER-CCV | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U$1 | LED-TRICOLOR-NO-COMPLCC-6-SMD | PLCC-6-LED | Component family was inferred, but package size was not. |
| U$3 | ALPHABET | INITIALS | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Interactive_Badges)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_interactive_badges_interactive_spark_fun_badge_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [badge](../../navigation/board_pattern/controller/badge/README.md) / [example_0002](../board_pattern_controller_badge/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Interactive Spark Fun Badge modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0429/README.md) · [SPI](../interface_digital_spi/example/example_0191/README.md) · [UART](../interface_digital_uart/example/example_0227/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0341/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0382/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0388/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0155/README.md) |

[Rgb led](#circuit-1) | [Reset](#circuit-2) | [Activity](#circuit-3) | [Indicator](#circuit-4) | [Microcontroller](#circuit-5) | [Diode](#circuit-6) | [Reference filter](#circuit-7) | [Buzzer](#circuit-8) | [Coin cell](#circuit-9) | [GPIO header](#circuit-10) | [I²C header](#circuit-11) | [Uart](#circuit-12) | [Contact array](#circuit-13) | [Input switch](#circuit-14) | [Isp](#circuit-15)

<a name="circuit-1"></a>
### Rgb led · U$1 · LED-TRICOLOR-NO-COMPLCC-6-SMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rgb led · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0006](../functional_block_indicator_rgb_led/example/example_0006/README.md) | U$1 LED-TRICOLOR-NO-COMPLCC-6-SMD (unmatched) · [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R5 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R3 300](https://oom.lt/electronic_resistor_0603_300_ohm) |

<a name="circuit-2"></a>
### Reset · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0155](../functional_block_programming_reset/example/example_0155/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Activity · D2 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0595](../functional_block_indicator_activity/example/example_0595/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0246](../functional_block_indicator_status_power/example/example_0246/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ATMEGA328P

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0025](../functional_block_controller_microcontroller_atmega328/example/example_0025/README.md)<br>↳ Local bypass · C5 0.1uF · VCC to GND | U1 ATMEGA328P (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Diode · 2 × DIODE-ZENER3.3V

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0429](../functional_block_analog_diode/example/example_0429/README.md) | D3 DIODE-ZENER3.3V (unmatched) |
| [B7 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0430](../functional_block_analog_diode/example/example_0430/README.md) | D4 DIODE-ZENER3.3V (unmatched) |

<a name="circuit-7"></a>
### Reference filter · C4 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Reference filter · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0015](../functional_block_analog_reference_filter/example/example_0015/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Buzzer · SG1 · BUZZERSMD2

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Buzzer · SG1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0015](../functional_block_audio_buzzer/example/example_0015/README.md) | SG1 BUZZERSMD2 (unmatched) |

<a name="circuit-9"></a>
### Coin cell · BAT1 · 20mm coincell

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0025](../functional_block_battery_coin_cell/example/example_0025/README.md) | BAT1 20mm coincell (unmatched) |

<a name="circuit-10"></a>
### GPIO header · JP3 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2030](../functional_block_connector_header/example/example_2030/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### I²C header · JP2 · 8 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2031](../functional_block_connector_header/example/example_2031/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-12"></a>
### Uart · JP1 · FTDI_BASICPTH

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Uart · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0023](../functional_block_connector_uart/example/example_0023/README.md) | JP1 FTDI_BASICPTH (unmatched) |

<a name="circuit-13"></a>
### Contact array · U$3 · ALPHABET

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact array · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [contact_array](../../navigation/functional_block/input/contact_array/README.md) / [example_0001](../functional_block_input_contact_array/example/example_0001/README.md) | U$3 ALPHABET (unmatched) |

<a name="circuit-14"></a>
### Input switch · SWITCH-SPDTSMD · TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Input switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0028](../functional_block_power_supply_input_switch/example/example_0028/README.md) | [S2 SWITCH-SPDTSMD](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |
| [B16 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0029](../functional_block_power_supply_input_switch/example/example_0029/README.md) | S1 TAC_SWITCHSMD (unmatched) |

<a name="circuit-15"></a>
### Isp · J1 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Isp · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0019](../functional_block_programming_isp/example/example_0019/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 brings out UART with DTR reset. JP2 exposes I2C and analog signals, JP3 has D3 to D8 and J1 has ISP. ALPHABET shares MOSI and the three LED channels. S1 parallels the supply switch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 113 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | Connect external digital inputs or outputs · Exposes D3, D4, D5, D6, D7, D8 · connects to U1 ATMEGA328P |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | I²C access | Connect a controller to the clock and data pair · Exposes A0, A1, A2, A3, A6, A7, SCL and more · connects to U1 ATMEGA328P |
<!-- catalogue-blocks:end -->

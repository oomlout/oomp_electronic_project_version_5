# Adafruit Pro Trinket 3v3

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

OOMP matched **19 of 24 eligible references (79.2%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| B1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CN1 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | awaiting render |
| FTDI0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_68_ohm`](https://oom.lt/electronic_resistor_0603_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | CON_JST_PH_2PIN | JSTPH2 | No supported OOMP component family could be inferred. |
| D2 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| D3 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| IC1 | ATmega328P | MLF32-TH | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Pro-Trinket-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_3v3_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0034](../board_pattern_mcu_avr/example/example_0034/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Pro Trinket 3v3 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0269/README.md) · [USB data](../interface_digital_usb/example/example_0184/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0293/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0309/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0400/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0187/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0162/README.md) |

[Reset](#circuit-1) | [Usb filter](#circuit-2) | [Diode or](#circuit-3) | [Indicator](#circuit-4) | [Activity](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [Capacitor](#circuit-8) | [Resonator](#circuit-9) | [Power · JST PH](#circuit-10) | [Data only header](#circuit-11) | [UART header](#circuit-12) | [GPIO header](#circuit-13)

<a name="circuit-1"></a>
### Reset · Q1 · reset

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0051](../functional_block_programming_reset/example/example_0051/README.md) | [Q1 reset](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) · [R6 10K (0603)](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### Usb filter · CN1 · USBMICRO_20329

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [example_0009](../functional_block_communication_usb_filter/example/example_0009/README.md) | [CN1 USBMICRO_20329](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) · [R1 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R2 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R3 1.5K (0603)](https://oom.lt/electronic_resistor_0603_1500_ohm) |

<a name="circuit-3"></a>
### Diode or · D2 · SCHOTTKY

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Diode or · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0011](../functional_block_power_supply_diode_or/example/example_0011/README.md) | D2 SCHOTTKY (unmatched) · D3 SCHOTTKY (unmatched) |

<a name="circuit-4"></a>
### Indicator · PWR0 · green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0033](../functional_block_indicator_status_power/example/example_0033/README.md) | [PWR0 green](https://oom.lt/electronic_led_0805_green) · [R4 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-5"></a>
### Activity · B1 · red

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0177](../functional_block_indicator_activity/example/example_0177/README.md) | [B1 red](https://oom.lt/electronic_led_0805_red) · [R5 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-6"></a>
### Microcontroller · IC1 · ATmega328P

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0004](../functional_block_controller_microcontroller_atmega328/example/example_0004/README.md) | IC1 ATmega328P (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · IC2 · MIC5225-3.3v

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0013](../functional_block_power_supply_linear_regulator_mic522533/example/example_0013/README.md)<br>↳ Input bypass · C1 10uF · Net-(IC2-EN) to GND<br>↳ Output bypass · C8 10uF · +3V3 to GND | [IC2 MIC5225-3.3v](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### Capacitor · C2 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0253](../functional_block_analog_capacitor/example/example_0253/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-9"></a>
### Resonator · Y1 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0007](../functional_block_clock_resonator/example/example_0007/README.md) | Y1 12MHz (unmatched) |

<a name="circuit-10"></a>
### Power · JST PH · BAT0 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power · JST PH · BAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0038](../functional_block_connector_battery/example/example_0038/README.md)<br>BAT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | BAT0 CON_JST_PH_2PIN (unmatched) |

<a name="circuit-11"></a>
### Data only header · JP2 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0633](../functional_block_connector_header/example/example_0633/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### UART header · 12 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0634](../functional_block_connector_header/example/example_0634/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 PINHD-1X12-CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B14 · UART header · FTDI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0002](../functional_block_connector_uart/example/example_0002/README.md)<br>FTDI0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [FTDI0 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-13"></a>
### GPIO header · JP4 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0635](../functional_block_connector_header/example/example_0635/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 PINHD-1X12-CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 adds A6 and A7. FTDI0 exposes UART with DTR/RTS reset coupling. USB D- and D+ reach D7 and D2. 12 MHz Y1, diode paths from VBUS and VBAT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 118 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Analog channels A6 and A7 | Connect analog inputs to the two extra ADC channels on the ATmega328P. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | UART serial | Connect serial transmit and receive lines · Exposes +3V3, D3, D4, D5, D6, D8, GND and more · connects to IC1 ATmega328P / Q1 reset |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, A4, A5, AREF and more · connects to IC1 ATmega328P |
| [FTDI0](oomp_normalized/presentation/functional_blocks.html#B14) | UART serial | Connect serial transmit and receive lines · Exposes DTR/RTS, GND, RXD, TXD, VBUS · connects to IC1 ATmega328P / C3 0.1uF |
<!-- catalogue-blocks:end -->

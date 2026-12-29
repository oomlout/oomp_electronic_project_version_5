# Hardware/RedBot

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

OOMP matched **39 of 62 eligible references (62.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 53 other references. The PCB contains 69 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C5, C6, C7 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C9 | 2 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D1, D2 | 2 | [`electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f`](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D3, D4, D5, D6 | 4 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP14, JP15, JP16 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R9, R10, R11, R12, R13 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8 | 7 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1, S2, S3 | 3 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el`](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U5 | 1 | [`electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel`](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | 1x3 RA Female .1" | 1X03_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | 1x3 RA Female .1" | 1X03_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| JP4 | USB-B | USB-MINIB | No supported OOMP component family could be inferred. |
| JP5 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP6 | M05X2NO_SILK | 2X5_NOSILK | No supported OOMP component family could be inferred. |
| JP7 | M05X2NO_SILK | 2X5_NOSILK | No supported OOMP component family could be inferred. |
| JP8 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP9 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP10 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP11 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP12 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP13 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| MOD1 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| Q1 | IRF7509 | MSOP8 | Component family was inferred, but package size was not. |
| S4 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S5 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | MIC5219 5V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U6 | 7408SE | SOT353 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBot)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_bot_red_bot_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [robotics](../../navigation/board_pattern/controller/robotics/README.md) / [example_0007](../board_pattern_controller_robotics/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Red Bot modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0338/README.md) · [UART](../interface_digital_uart/example/example_0395/README.md) · [In-system programming](../interface_programming_isp/example/example_0025/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0025/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0627/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0702/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0700/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0467/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0609/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0280/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0242/README.md) |

[Activity](#circuit-1) | [Indicator](#circuit-2) | [Microcontroller](#circuit-3) | [Motor](#circuit-4) | [Linear regulator](#circuit-5) | [Linear regulator](#circuit-6) | [Capacitor](#circuit-7) | [Diode](#circuit-8) | [Rail bias](#circuit-9) | [Resistor](#circuit-10) | [Transistor](#circuit-11) | [Crystal](#circuit-12) | [Usb uart](#circuit-13) | [Contact](#circuit-14) | [Power header](#circuit-15) | [Io header](#circuit-16) | [GPIO header](#circuit-17) | [Power and data header](#circuit-18) | [Power header](#circuit-19) | [ISP header](#circuit-20) | [UART header](#circuit-21) | [USB](#circuit-22) | [Switch](#circuit-23) | [And](#circuit-24) | [Reset bias](#circuit-25) | [Overcurrent](#circuit-26)

<a name="circuit-1"></a>
### Activity · 3 × GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0596](../functional_block_indicator_activity/example/example_0596/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0597](../functional_block_indicator_activity/example/example_0597/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0598](../functional_block_indicator_activity/example/example_0598/README.md) | [D5 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Indicator · D6 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0247](../functional_block_indicator_status_power/example/example_0247/README.md) | [D6 GREEN](https://oom.lt/electronic_led_0603_green) · [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Microcontroller · U1 · ATMEGA328P

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0027](../functional_block_controller_microcontroller_atmega328/example/example_0027/README.md)<br>↳ Local bypass · C2 0.1uF · 5V to GND<br>↳ Local bypass · C3 0.1uF · 5V to GND | U1 ATMEGA328P (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Motor · U2 · TB6612FNG

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Motor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [example_0013](../functional_block_drive_motor_tb6612/example/example_0013/README.md)<br>↳ Local bypass · C4 0.1uF · 5V to GND | [U2 TB6612FNG](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Linear regulator · U4 · MIC5219 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_mic5219/example/example_0006/README.md)<br>↳ Output bypass · C6 0.1uF · 3.3V to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | U4 MIC5219 3.3V (unmatched) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-6"></a>
### Linear regulator · U3 · MIC5219 5V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [example_0007](../functional_block_power_supply_linear_regulator_mic5219/example/example_0007/README.md)<br>↳ Output bypass · C9 10uF · 5V to GND | U3 MIC5219 5V (unmatched) · [C9 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-7"></a>
### Capacitor · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1212](../functional_block_analog_capacitor/example/example_1212/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1184](../functional_block_analog_capacitor/example/example_1184/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Diode · 2 × B340A

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0431](../functional_block_analog_diode/example/example_0431/README.md) | [D1 B340A](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) |
| [B12 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0432](../functional_block_analog_diode/example/example_0432/README.md) | [D2 B340A](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) |

<a name="circuit-9"></a>
### Rail bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1392](../functional_block_analog_rail_bias/example/example_1392/README.md) | [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B14 · Rail bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1393](../functional_block_analog_rail_bias/example/example_1393/README.md) | [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Resistor · 3 × 10k · 3 × 1k

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0827](../functional_block_analog_resistor/example/example_0827/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0828](../functional_block_analog_resistor/example/example_0828/README.md) | [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B17 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0829](../functional_block_analog_resistor/example/example_0829/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0830](../functional_block_analog_resistor/example/example_0830/README.md) | [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B19 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0831](../functional_block_analog_resistor/example/example_0831/README.md) | [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B20 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0832](../functional_block_analog_resistor/example/example_0832/README.md) | [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-11"></a>
### Transistor · Q1 · IRF7509

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0299](../functional_block_analog_transistor/example/example_0299/README.md) | Q1 IRF7509 (unmatched) |

<a name="circuit-12"></a>
### Crystal · Y1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0123](../functional_block_clock_crystal/example/example_0123/README.md) | Y1 16MHz (unmatched) |

<a name="circuit-13"></a>
### Usb uart · U5 · FT232RLSSOP

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Usb uart · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0012](../functional_block_communication_usb_uart_ft232/example/example_0012/README.md) | [U5 FT232RLSSOP](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) |

<a name="circuit-14"></a>
### Contact · JP3 · 5.5x2.1mm Barrel

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Contact · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0253](../functional_block_connector_contact/example/example_0253/README.md) | JP3 5.5x2.1mm Barrel (unmatched) |

<a name="circuit-15"></a>
### Power header · JP16 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Power header · JP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2032](../functional_block_connector_header/example/example_2032/README.md)<br>JP16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP16 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-16"></a>
### Io header · 2 × 3 pads · 2.54 mm · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Io header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0012](../functional_block_connector_header_io/example/example_0012/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP1 1x3 RA Female .1" (unmatched) |
| [B27 · Io header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0013](../functional_block_connector_header_io/example/example_0013/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP2 1x3 RA Female .1" (unmatched) |
| [B28 · Io header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0014](../functional_block_connector_header_io/example/example_0014/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP14 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B29 · Io header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0015](../functional_block_connector_header_io/example/example_0015/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP15 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-17"></a>
### GPIO header · 4 × 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B30 · GPIO header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0016](../functional_block_connector_header_io/example/example_0016/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP10 M03X2SMT (unmatched) |
| [B31 · GPIO header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0017](../functional_block_connector_header_io/example/example_0017/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP11 M03X2SMT (unmatched) |
| [B32 · GPIO header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0018](../functional_block_connector_header_io/example/example_0018/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP12 M03X2SMT (unmatched) |
| [B33 · GPIO header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0019](../functional_block_connector_header_io/example/example_0019/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP13 M03X2SMT (unmatched) |

<a name="circuit-18"></a>
### Power and data header · 2 × 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Power and data header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0020](../functional_block_connector_header_io/example/example_0020/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | JP8 M03X2SMT (unmatched) |
| [B35 · Power and data header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0021](../functional_block_connector_header_io/example/example_0021/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | JP9 M03X2SMT (unmatched) |

<a name="circuit-19"></a>
### Power header · 2 × 2 × 5 · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0022](../functional_block_connector_header_io/example/example_0022/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power/header/2_54_mm/dual_row/README.md) | JP6 M05X2NO_SILK (unmatched) |
| [B37 · Power header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0022](../functional_block_connector_header_io/example/example_0022/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power/header/2_54_mm/dual_row/README.md) | JP7 M05X2NO_SILK (unmatched) |

<a name="circuit-20"></a>
### ISP header · JP5 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B38 · ISP header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [example_0009](../functional_block_connector_header_isp/example/example_0009/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | JP5 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-21"></a>
### UART header · MOD1 · 20 pads

| Circuit and taxonomy | Components |
|---|---|
| [B39 · UART header · MOD1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [xbee](../../navigation/functional_block/connector/header/xbee/README.md) / [example_0004](../functional_block_connector_header_xbee/example/example_0004/README.md)<br>MOD1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) | MOD1 XBEE-1B3 (unmatched) |

<a name="circuit-22"></a>
### USB · JP4 · USB-B

| Circuit and taxonomy | Components |
|---|---|
| [B40 · USB · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0270](../functional_block_connector_usb/example/example_0270/README.md) | JP4 USB-B (unmatched) |

<a name="circuit-23"></a>
### Switch · 3 × DPDT · 2 × TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0547](../functional_block_input_switch/example/example_0547/README.md) | [S1 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |
| [B42 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0548](../functional_block_input_switch/example/example_0548/README.md) | [S2 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |
| [B43 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0549](../functional_block_input_switch/example/example_0549/README.md) | [S3 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |
| [B44 · Switch · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0550](../functional_block_input_switch/example/example_0550/README.md) | S4 TAC_SWITCHSMD (unmatched) |
| [B45 · Switch · S5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0669](../functional_block_input_switch/example/example_0669/README.md) | S5 TAC_SWITCHSMD (unmatched) |

<a name="circuit-24"></a>
### And · U6 · 7408SE

| Circuit and taxonomy | Components |
|---|---|
| [B46 · And · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [and](../../navigation/functional_block/logic/and/README.md) / [example_0001](../functional_block_logic_and/example/example_0001/README.md) | U6 7408SE (unmatched) |

<a name="circuit-25"></a>
### Reset bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B47 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0120](../functional_block_programming_reset_bias/example/example_0120/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-26"></a>
### Overcurrent · F1 · PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B48 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0069](../functional_block_protection_overcurrent/example/example_0069/README.md) | F1 PTCSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 drives left and right motors. U6 combines FTDI_DTR and XBEE_DIO3. Check V_GATED and the SERVO_4/MOSI shared pin.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

48 blocks · 296 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP16](oomp_normalized/presentation/functional_blocks.html#B25) | Battery supply | GND to MOD1. V_BATT to U2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Motor output | L01 to U2. L02 to U2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B27) | Motor output | R01 to U2. R02 to U2. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Motor output | R01 to U2. R02 to U2. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | Motor output | L01 to U2. L02 to U2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B30) | Serial sensors | SENSOR_0/SW_TXO and SENSOR_1/SW_RXI reach U1. Check software serial selection. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B31) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_2 to U1. SENSOR_3 to U1. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B32) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_4 to U1. SENSOR_5 to U1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B33) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_6 to U1. SENSOR_7 to U1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B34) | Servo pairs | GND to MOD1. SERVO_1 to U1. SERVO_2 to U1. V_GATED to F1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B35) | Servo pairs | GND to MOD1. SERVO_3 to U1. SERVO_4/MOSI to U1. V_GATED to F1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B36) | 5V rails | Only 5V and GND are assigned. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B37) | 5V rails | Only 5V and GND are assigned. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B38) | AVR programming | MISO, SCK and SERVO_4/MOSI reach U1. Check loading on JP9 before programming. |
| [MOD1](oomp_normalized/presentation/functional_blocks.html#B39) | XBee socket | XBEE_TXO and XBEE_RXI are radio serial. DIO3 reaches U6. Check the fitted radio and routing. |
<!-- catalogue-blocks:end -->

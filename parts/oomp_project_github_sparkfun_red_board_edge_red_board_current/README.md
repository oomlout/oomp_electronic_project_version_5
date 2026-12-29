# Hardware/modified_eagle_files/RedBoard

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

OOMP matched **38 of 76 eligible references (50.0%)**. Those matches cover 18 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 88 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C8, C10, C12, C14 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C6, C15 | 3 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C13 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP3, JP4, JP5, JP6 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_323_mosfet_n_channel_enhancement_mode_60_volt_310_milliamp_nexperia_2n7002pw_115`](https://oom.lt/electronic_transistor_sot_323_mosfet_n_channel_enhancement_mode_60_volt_310_milliamp_nexperia_2n7002pw_115) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R6, R7, R8, R9 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R11, R13 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R10 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_715_ohm`](https://oom.lt/electronic_resistor_0603_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r`](https://oom.lt/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| F1 | 6V/0.5A | 1206 | No supported OOMP component family could be inferred. |
| IC3 | LM1117 | SOT223-ALT1 | LM1117 needs evidence for adjustable output and feedback |
| J2 | ICSP | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| J3 | POWER_JACKSUPER_BOMB_DIGITY | POWER_JACK_SMD_OVERPASTE_SUPER_BOMB_DIGITY | No supported OOMP component family could be inferred. |
| JP2 | M10SMD_COMBO | 1X10_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP10 | JP10 | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP11 | IOL | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP12 | USB-MINIB-5PIN | USB-MINIB | No supported OOMP component family could be inferred. |
| JP13 | AD | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | 1A/60V/500mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| VP_0 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_1 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_2 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_3 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_4 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_5 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_6 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_7 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_8 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_9 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_10 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_11 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_12 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_13 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_14 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_15 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_16 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_17 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_18 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_19 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_20 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_21 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_22 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD-3.2X1.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBoard_Edge)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_edge_red_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0057](../board_pattern_mcu_avr/example/example_0057/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Red Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0954/README.md) · [SPI](../interface_digital_spi/example/example_0411/README.md) · [UART](../interface_digital_uart/example/example_0488/README.md) · [USB data](../interface_digital_usb/example/example_0336/README.md) · [In-system programming](../interface_programming_isp/example/example_0039/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0039/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0776/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0861/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0538/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0850/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0582/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0759/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0335/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0301/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Linear regulator](#circuit-1) | [MOSFET](#circuit-2) | [Usb filter](#circuit-3) | [Reset](#circuit-4) | [Activity](#circuit-5) | [Indicator](#circuit-6) | [Microcontroller](#circuit-7) | [Linear regulator](#circuit-8) | [Diode](#circuit-9) | [Rail bias](#circuit-10) | [Reference filter](#circuit-11) | [Resistor](#circuit-12) | [Transistor](#circuit-13) | [Resonator](#circuit-14) | [Usb uart](#circuit-15) | [I²C header](#circuit-16) | [UART header](#circuit-17) | [Power and data header](#circuit-18) | [Data only header](#circuit-19) | [Power](#circuit-20) | [VUSB rail bypass](#circuit-21) | [3.3V_F rail bypass](#circuit-22) | [5V rail bypass](#circuit-23) | [USBVCC rail bypass](#circuit-24) | [VIN rail bypass](#circuit-25) | [Isp](#circuit-26) | [Overcurrent](#circuit-27) | [Test contacts](#circuit-28)

<a name="circuit-1"></a>
### Linear regulator · IC3 · LM1117

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm1117](../../navigation/functional_block/power_supply/linear_regulator/lm1117/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_lm1117/example/example_0001/README.md) | [IC3 LM1117](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_adjustable_sot_223_3_texas_instruments_lm1117impx_adj_nopb) (candidate) · [R14 715](https://oom.lt/electronic_resistor_0603_715_ohm) · [R15 240](https://oom.lt/electronic_resistor_0603_240_ohm) |

<a name="circuit-2"></a>
### MOSFET · Q2 · 2N7002PW

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MOSFET · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [example_0006](../functional_block_level_translation_mosfet/example/example_0006/README.md) | [Q2 2N7002PW](https://oom.lt/electronic_transistor_sot_323_mosfet_n_channel_enhancement_mode_60_volt_310_milliamp_nexperia_2n7002pw_115) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Usb filter · JP12 · USB-MINIB-5PIN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Usb filter · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [example_0017](../functional_block_communication_usb_filter/example/example_0017/README.md) | JP12 USB-MINIB-5PIN (unmatched) · [R10 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [R5 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C9 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [C13 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |

<a name="circuit-4"></a>
### Reset · S1 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0214](../functional_block_programming_reset/example/example_0214/README.md) | S1 RESET (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Activity · Blue · Red + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0931](../functional_block_indicator_activity/example/example_0931/README.md) | [LED1 Blue](https://oom.lt/electronic_led_1206_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0932](../functional_block_indicator_activity/example/example_0932/README.md) | [LED3 Red](https://oom.lt/electronic_led_1206_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0933](../functional_block_indicator_activity/example/example_0933/README.md) | [LED4 Yellow](https://oom.lt/electronic_led_1206_yellow) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Indicator · LED2 · Green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0348](../functional_block_indicator_status_power/example/example_0348/README.md) | [LED2 Green](https://oom.lt/electronic_led_1206_green) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-7"></a>
### Microcontroller · U4 · ATMEGA328P_TQFP

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Microcontroller · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0044](../functional_block_controller_microcontroller_atmega328/example/example_0044/README.md)<br>↳ Local bypass · C2 0.1uF · 5V to GND | U4 ATMEGA328P_TQFP (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Linear regulator · U2 · MIC5205

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0018](../functional_block_power_supply_linear_regulator_mic5205/example/example_0018/README.md)<br>↳ Input bypass · C3 10uF · 5V to GND<br>↳ Output bypass · C6 10uF · 3.3V to GND<br>↳ Output bypass · C7 1.0uF · 3.3V to GND | U2 MIC5205 (unmatched) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) · [C6 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-9"></a>
### Diode · D1 · MBRA140

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0590](../functional_block_analog_diode/example/example_0590/README.md) | [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |

<a name="circuit-10"></a>
### Rail bias · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2030](../functional_block_analog_rail_bias/example/example_2030/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-11"></a>
### Reference filter · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Reference filter · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0025](../functional_block_analog_reference_filter/example/example_0025/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-12"></a>
### Resistor · 2 × 1k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1302](../functional_block_analog_resistor/example/example_1302/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B15 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1303](../functional_block_analog_resistor/example/example_1303/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-13"></a>
### Transistor · Q1 · 1A/60V/500mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0343](../functional_block_analog_transistor/example/example_0343/README.md) | Q1 1A/60V/500mΩ (unmatched) |

<a name="circuit-14"></a>
### Resonator · Y1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0040](../functional_block_clock_resonator/example/example_0040/README.md) | Y1 16MHz (unmatched) |

<a name="circuit-15"></a>
### Usb uart · U1 · FT231XS

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231](../../navigation/functional_block/communication/usb_uart/ft231/README.md) / [example_0013](../functional_block_communication_usb_uart_ft231/example/example_0013/README.md)<br>↳ Local bypass · C12 0.1uF · USBVCC to GND (inferred, 2.46 mm) | [U1 FT231XS](https://oom.lt/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r) |
| [B25 · Local bypass for U1 (inferred) · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1403](../functional_block_power_supply_bypass/example/example_1403/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-16"></a>
### I²C header · JP13 · 6 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · I²C header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2894](../functional_block_connector_header/example/example_2894/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP13 AD (unmatched) |

<a name="circuit-17"></a>
### UART header · JP11 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · UART header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2895](../functional_block_connector_header/example/example_2895/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP11 IOL (unmatched) |

<a name="circuit-18"></a>
### Power and data header · JP10 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Power and data header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2896](../functional_block_connector_header/example/example_2896/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP10 JP10 (unmatched) |

<a name="circuit-19"></a>
### Data only header · JP2 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2897](../functional_block_connector_header/example/example_2897/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 M10SMD_COMBO (unmatched) |

<a name="circuit-20"></a>
### Power · J3 · POWER_JACKSUPER_BOMB_DIGITY

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0036](../functional_block_connector_power/example/example_0036/README.md) | J3 POWER_JACKSUPER_BOMB_DIGITY (unmatched) |

<a name="circuit-21"></a>
### VUSB rail bypass · C10 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · VUSB rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1402](../functional_block_power_supply_bypass/example/example_1402/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-22"></a>
### 3.3V_F rail bypass · C14 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · 3.3V_F rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1404](../functional_block_power_supply_bypass/example/example_1404/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-23"></a>
### 5V rail bypass · C4 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · 5V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1421](../functional_block_power_supply_bypass/example/example_1421/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-24"></a>
### USBVCC rail bypass · C15 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B28 · USBVCC rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1405](../functional_block_power_supply_bypass/example/example_1405/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-25"></a>
### VIN rail bypass · C5 · 47uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B29 · VIN rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1406](../functional_block_power_supply_bypass/example/example_1406/README.md) | C5 47uF (unmatched) |

<a name="circuit-26"></a>
### Isp · J2 · ICSP

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Isp · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0029](../functional_block_programming_isp/example/example_0029/README.md) | J2 ICSP (unmatched) |

<a name="circuit-27"></a>
### Overcurrent · F1 · 6V/0.5A

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0082](../functional_block_protection_overcurrent/example/example_0082/README.md) | F1 6V/0.5A (unmatched) |

<a name="circuit-28"></a>
### Test contacts · 23 × VPDEV0 · 6 × TP-3x5

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1133](../functional_block_test_contact/example/example_1133/README.md) | TP1 TP-3x5 (unmatched) |
| [B33 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1134](../functional_block_test_contact/example/example_1134/README.md) | TP2 TP-3x5 (unmatched) |
| [B34 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1135](../functional_block_test_contact/example/example_1135/README.md) | TP3 TP-3x5 (unmatched) |
| [B35 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1136](../functional_block_test_contact/example/example_1136/README.md) | TP4 TP-3x5 (unmatched) |
| [B36 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1137](../functional_block_test_contact/example/example_1137/README.md) | TP5 TP-3x5 (unmatched) |
| [B37 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1138](../functional_block_test_contact/example/example_1138/README.md) | TP6 TP-3x5 (unmatched) |
| [B38 · Test contacts · VP_0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1139](../functional_block_test_contact/example/example_1139/README.md) | VP_0 VPDEV0 (unmatched) |
| [B39 · Test contacts · VP_1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1139](../functional_block_test_contact/example/example_1139/README.md) | VP_1 VPDEV0 (unmatched) |
| [B40 · Test contacts · VP_10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_10 VPDEV0 (unmatched) |
| [B41 · Test contacts · VP_11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_11 VPDEV0 (unmatched) |
| [B42 · Test contacts · VP_12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_12 VPDEV0 (unmatched) |
| [B43 · Test contacts · VP_13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_13 VPDEV0 (unmatched) |
| [B44 · Test contacts · VP_14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_14 VPDEV0 (unmatched) |
| [B45 · Test contacts · VP_15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_15 VPDEV0 (unmatched) |
| [B46 · Test contacts · VP_16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_16 VPDEV0 (unmatched) |
| [B47 · Test contacts · VP_17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_17 VPDEV0 (unmatched) |
| [B48 · Test contacts · VP_18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_18 VPDEV0 (unmatched) |
| [B49 · Test contacts · VP_19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_19 VPDEV0 (unmatched) |
| [B50 · Test contacts · VP_2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1139](../functional_block_test_contact/example/example_1139/README.md) | VP_2 VPDEV0 (unmatched) |
| [B51 · Test contacts · VP_20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_20 VPDEV0 (unmatched) |
| [B52 · Test contacts · VP_21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_21 VPDEV0 (unmatched) |
| [B53 · Test contacts · VP_22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_22 VPDEV0 (unmatched) |
| [B54 · Test contacts · VP_3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1139](../functional_block_test_contact/example/example_1139/README.md) | VP_3 VPDEV0 (unmatched) |
| [B55 · Test contacts · VP_4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_4 VPDEV0 (unmatched) |
| [B56 · Test contacts · VP_5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_5 VPDEV0 (unmatched) |
| [B57 · Test contacts · VP_6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_6 VPDEV0 (unmatched) |
| [B58 · Test contacts · VP_7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_7 VPDEV0 (unmatched) |
| [B59 · Test contacts · VP_8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_8 VPDEV0 (unmatched) |
| [B60 · Test contacts · VP_9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1140](../functional_block_test_contact/example/example_1140/README.md) | VP_9 VPDEV0 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP13 and JP2 share I2C. JP2 includes SPI, JP11 has UART and J2 exposes ISP. J3 INSERT controls Q1 USB supply selection. The VP lands are tied to power or ground. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

60 blocks · 253 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B19) | I²C access | Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U4 ATMEGA328P_TQFP |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B20) | UART serial | Connect serial transmit and receive lines · Exposes IO2, IO3, IO4, IO5, IO6, IO7, RX-I and more · connects to U4 ATMEGA328P_TQFP |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Control and status | Use the control or status pins · Exposes 3.3V, 5V, GND, RESET, VIN · connects to S1 RESET / C8 0.1uF |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | I²C access + SPI access | Exposes AD4/SDA, AD5/SCL, AREF, GND, IO8, IO9, MISO and more · connects to U4 ATMEGA328P_TQFP / J2 ICSP |
<!-- catalogue-blocks:end -->

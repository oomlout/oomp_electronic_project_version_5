# Hardware/SparkFun_RedStick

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

OOMP matched **23 of 32 eligible references (71.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C7, C8, C11 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D1, D4 | 2 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_6800_ohm`](https://oom.lt/electronic_resistor_0603_6800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R8 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C10 | 68uF | EIA3528 | Component family was inferred, but package size was not. |
| JP1 | USBPCB_NOPASTE | USB-A-PCB-NOPASTE | No supported OOMP component family could be inferred. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNEL2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD-REDUNDANT | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | FTS31XS-U | SSOP20_L | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | 5.0v | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 16MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedStick)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0051](../board_pattern_mcu_avr/example/example_0051/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Red Stick modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0367/README.md) · [UART](../interface_digital_uart/example/example_0429/README.md) · [USB data](../interface_digital_usb/example/example_0298/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0227/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0673/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0751/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0749/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0500/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0655/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0296/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0265/README.md) |

**Still to verify** · Check FTS31XS-U value against FT231XS library device.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [Source selection](#circuit-2) | [MOSFET](#circuit-3) | [Reset](#circuit-4) | [Activity](#circuit-5) | [Indicator](#circuit-6) | [Microcontroller](#circuit-7) | [Capacitor](#circuit-8) | [Rail bias](#circuit-9) | [Reference filter](#circuit-10) | [Resistor](#circuit-11) | [Resonator](#circuit-12) | [Usb uart](#circuit-13) | [Power · JST](#circuit-14) | [Contact](#circuit-15) | [UART header](#circuit-16) | [Data only header](#circuit-17) | [Power header](#circuit-18) | [USB](#circuit-19) | [3.3V rail bypass](#circuit-20) | [VCC rail bypass](#circuit-21) | [VCC_1 rail bypass](#circuit-22)

<a name="circuit-1"></a>
### Switching converter · U3 · 5.0v

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [ncp1400](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1400/README.md) / [example_0001](../functional_block_power_supply_switching_converter_boost_ncp1400/example/example_0001/README.md)<br>↳ Output bypass · C10 68uF · VCC to GND (inferred, 2.90 mm) | U3 5.0v (unmatched) · L1 47uH (unmatched) · [D4 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |
| [B26 · Local bypass for U3 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1343](../functional_block_power_supply_bypass/example/example_1343/README.md) | C10 68uF (unmatched) |

<a name="circuit-2"></a>
### Source selection · Q1 · DMG2307L

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Source selection · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [example_0011](../functional_block_power_supply_source_selection/example/example_0011/README.md) | [Q1 DMG2307L](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) · [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |

<a name="circuit-3"></a>
### MOSFET · Q2 · MOSFET-NCHANNEL2N7002PW

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · MOSFET · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [example_0005](../functional_block_level_translation_mosfet/example/example_0005/README.md) | Q2 MOSFET-NCHANNEL2N7002PW (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Reset · S1 · SWITCH-MOMENTARY-2SMD-REDUNDANT

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0201](../functional_block_programming_reset/example/example_0201/README.md) | S1 SWITCH-MOMENTARY-2SMD-REDUNDANT (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Activity · D3 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0860](../functional_block_indicator_activity/example/example_0860/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-6"></a>
### Indicator · D2 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0329](../functional_block_indicator_status_power/example/example_0329/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R2 6.8K](https://oom.lt/electronic_resistor_0603_6800_ohm) |

<a name="circuit-7"></a>
### Microcontroller · U2 · ATMEGA328P_TQFP

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0037](../functional_block_controller_microcontroller_atmega328/example/example_0037/README.md)<br>↳ Local bypass · C6 0.1uF · VCC to GND | U2 ATMEGA328P_TQFP (unmatched) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Capacitor · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1591](../functional_block_analog_capacitor/example/example_1591/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1592](../functional_block_analog_capacitor/example/example_1592/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Rail bias · R1 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1879](../functional_block_analog_rail_bias/example/example_1879/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-10"></a>
### Reference filter · C5 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reference filter · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0023](../functional_block_analog_reference_filter/example/example_0023/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-11"></a>
### Resistor · 2 × 1K

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1178](../functional_block_analog_resistor/example/example_1178/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1179](../functional_block_analog_resistor/example/example_1179/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-12"></a>
### Resonator · Y1 · 16MHZ

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0037](../functional_block_clock_resonator/example/example_0037/README.md) | Y1 16MHZ (unmatched) |

<a name="circuit-13"></a>
### Usb uart · U1 · FTS31XS-U

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231](../../navigation/functional_block/communication/usb_uart/ft231/README.md) / [example_0012](../functional_block_communication_usb_uart_ft231/example/example_0012/README.md) | U1 FTS31XS-U (unmatched) |

<a name="circuit-14"></a>
### Power · JST · JP7 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Power · JST · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0074](../functional_block_connector_battery/example/example_0074/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP7 DNP (unmatched) |

<a name="circuit-15"></a>
### Contact · 2 × DNP

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Contact · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0399](../functional_block_connector_contact/example/example_0399/README.md) | JP2 DNP (unmatched) |
| [B18 · Contact · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0400](../functional_block_connector_contact/example/example_0400/README.md) | JP3 DNP (unmatched) |

<a name="circuit-16"></a>
### UART header · JP8 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · UART header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2686](../functional_block_connector_header/example/example_2686/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP8 DNP (unmatched) |

<a name="circuit-17"></a>
### Data only header · JP5 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2687](../functional_block_connector_header/example/example_2687/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP5 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-18"></a>
### Power header · JP6 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2688](../functional_block_connector_header/example/example_2688/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP6 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-19"></a>
### USB · JP1 · USBPCB_NOPASTE

| Circuit and taxonomy | Components |
|---|---|
| [B22 · USB · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0353](../functional_block_connector_usb/example/example_0353/README.md) | JP1 USBPCB_NOPASTE (unmatched) |

<a name="circuit-20"></a>
### 3.3V rail bypass · C11 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · 3.3V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1340](../functional_block_power_supply_bypass/example/example_1340/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-21"></a>
### VCC rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1341](../functional_block_power_supply_bypass/example/example_1341/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-22"></a>
### VCC_1 rail bypass · C9 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · VCC_1 rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdf6ac&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1342](../functional_block_power_supply_bypass/example/example_1342/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 carries UART and reset, JP3 takes SPI and analog, JP5 adds A6 and A7. JP8 repeats UART. Q2 translates DTR before C4. Q1 and D1 select the boost input.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 152 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check FTS31XS-U value against FT231XS library device.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXI, TXO, VCC · connects to U2 ATMEGA328P_TQFP |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B20) | Additional analog inputs | A6 and A7 extend the A0 to A5 row on JP3. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B21) | Battery access | Access the battery connections · Exposes GND, VBAT |
<!-- catalogue-blocks:end -->

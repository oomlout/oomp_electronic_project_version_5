# Hardware/Qduino_Mini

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

OOMP matched **20 of 32 eligible references (62.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat20j`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10`](https://oom.lt/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 0.13_RGB_LEDPLCC | P-LCC-4-3 | Component family was inferred, but package size was not. |
| D3 | 0.13_RGB_LEDPLCC | P-LCC-4-3 | Component family was inferred, but package size was not. |
| J1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| Q1 | ZXMP6A13FTA | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | 1KΩ | 0603-ARV | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R2 | 1KΩ | 0603-ARV | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| S1 | POWER | SWITCH-SPST-SMD-A | No supported OOMP component family could be inferred. |
| U1 | ATMEGA32U41:1-LESS_PASTE | QFN-44-NOPAD_1_1-LESS_PASTE | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | AP2112K-3.3TRG-1 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 8MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qduino_Mini_SFE)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0060](../board_pattern_mcu_avr/example/example_0060/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qduino Mini modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1006/README.md) · [SPI](../interface_digital_spi/example/example_0442/README.md) · [UART](../interface_digital_uart/example/example_0519/README.md) · [USB data](../interface_digital_usb/example/example_0354/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0469/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0907/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0901/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0808/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0363/README.md) |

[Charger](#circuit-1) | [Source selection](#circuit-2) | [Resistor network](#circuit-3) | [Pullups · I²C](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Capacitor](#circuit-7) | [Rail bias](#circuit-8) | [Reference filter](#circuit-9) | [Fuel gauge](#circuit-10) | [Resonator](#circuit-11) | [USB](#circuit-12) | [Power · JST](#circuit-13) | [GPIO header](#circuit-14) | [USB](#circuit-15) | [Rgb led](#circuit-16) | [Status](#circuit-17) | [UCAP rail bypass](#circuit-18) | [LIPO rail bypass](#circuit-19) | [Input switch](#circuit-20) | [Reset bias](#circuit-21)

<a name="circuit-1"></a>
### Charger · U2 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0067](../functional_block_battery_charger_mcp73831/example/example_0067/README.md) | U2 MCP73831 (unmatched) · SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) · [R5 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Source selection · Q1 · ZXMP6A13FTA

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Source selection · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [example_0008](../functional_block_power_supply_source_selection/example/example_0008/README.md) | Q1 ZXMP6A13FTA (unmatched) · [D1 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) |

<a name="circuit-3"></a>
### Resistor network · 2 × 1KΩ

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0380](../functional_block_configuration_resistor_network/example/example_0380/README.md) | R2 1KΩ (unmatched) |
| [B4 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0381](../functional_block_configuration_resistor_network/example/example_0381/README.md) | R1 1KΩ (unmatched) |

<a name="circuit-4"></a>
### Pullups · I²C · R11 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullups · I²C · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0239](../functional_block_communication_i2c_pullups/example/example_0239/README.md) | [R11 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R12 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ATMEGA32U41:1-LESS_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32](../../navigation/functional_block/controller/microcontroller/atmega32/README.md) / [example_0010](../functional_block_controller_microcontroller_atmega32/example/example_0010/README.md) | U1 ATMEGA32U41:1-LESS_PASTE (unmatched) |

<a name="circuit-6"></a>
### Linear regulator · U4 · AP2112K-3.3TRG-1

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0113](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0113/README.md)<br>↳ Local bypass · C7 2.2uF · VCC to GND | U4 AP2112K-3.3TRG-1 (unmatched) · [C7 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

<a name="circuit-7"></a>
### Capacitor · 2 × 1uF · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1366](../functional_block_analog_capacitor/example/example_1366/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1368](../functional_block_analog_capacitor/example/example_1368/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1367](../functional_block_analog_capacitor/example/example_1367/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-8"></a>
### Rail bias · R6 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1555](../functional_block_analog_rail_bias/example/example_1555/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-9"></a>
### Reference filter · C6 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Reference filter · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0017](../functional_block_analog_reference_filter/example/example_0017/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Fuel gauge · U3 · MAX17048

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Fuel gauge · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [fuel_gauge](../../navigation/functional_block/battery/fuel_gauge/README.md) / [example_0031](../functional_block_battery_fuel_gauge/example/example_0031/README.md) | [U3 MAX17048](https://oom.lt/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10) |

<a name="circuit-11"></a>
### Resonator · Y1 · 8MHZ

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0032](../functional_block_clock_resonator/example/example_0032/README.md) | Y1 8MHZ (unmatched) |

<a name="circuit-12"></a>
### USB · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0025](../functional_block_communication_usb_series_resistor/example/example_0025/README.md) | [R3 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B16 · USB · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0026](../functional_block_communication_usb_series_resistor/example/example_0026/README.md) | [R4 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-13"></a>
### Power · JST · J1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0065](../functional_block_connector_battery/example/example_0065/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 LiPo (unmatched) |

<a name="circuit-14"></a>
### GPIO header · 2 × 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2310](../functional_block_connector_header/example/example_2310/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B19 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3019](../functional_block_connector_header/example/example_3019/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-15"></a>
### USB · JP2 · USB_MICROB_PLUGCONN-11752

| Circuit and taxonomy | Components |
|---|---|
| [B20 · USB · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0386](../functional_block_connector_usb/example/example_0386/README.md) | JP2 USB_MICROB_PLUGCONN-11752 (unmatched) |

<a name="circuit-16"></a>
### Rgb led · 2 × 0.13_RGB_LEDPLCC

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Rgb led · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0011](../functional_block_indicator_rgb_led/example/example_0011/README.md) | D2 0.13_RGB_LEDPLCC (unmatched) |
| [B22 · Rgb led · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0012](../functional_block_indicator_rgb_led/example/example_0012/README.md) | D3 0.13_RGB_LEDPLCC (unmatched) |

<a name="circuit-17"></a>
### Status · D4 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Status · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0424](../functional_block_indicator_status/example/example_0424/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) |

<a name="circuit-18"></a>
### UCAP rail bypass · C4 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · UCAP rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1222](../functional_block_power_supply_bypass/example/example_1222/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-19"></a>
### LIPO rail bypass · C2 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · LIPO rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1216](../functional_block_power_supply_bypass/example/example_1216/README.md) | [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-20"></a>
### Input switch · S1 · POWER

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0032](../functional_block_power_supply_input_switch/example/example_0032/README.md) | S1 POWER (unmatched) |

<a name="circuit-21"></a>
### Reset bias · R8 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Reset bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0177](../functional_block_programming_reset_bias/example/example_0177/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP4 takes serial, SPI, I2C and reset. JP3 brings out analog inputs. The gauge shares I2C. S1 switches INMOSFET to VINPUT. R1 serves the UART and charge LED, R2 serves GPIO and power indication. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 169 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Analog and digital I/O | A0 through A5 and D6, D8, D9 and D12 accompany VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | I2C, SPI, UART and GPIO | Access SDA/SCL, MOSI/MISO/SCK, RX/TX and D4/D5 beside reset, battery and USB supplies. |
<!-- catalogue-blocks:end -->

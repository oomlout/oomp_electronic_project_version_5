# Hardware/GPS_Shield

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

OOMP matched **29 of 36 eligible references (80.6%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP4, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP14 | 11 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP13, JP21 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP15 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP16, JP17 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S2 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 12mm | BATTCON_12MM | No supported OOMP component family could be inferred. |
| J1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD_ICSP_NOLABELS | No supported OOMP component family could be inferred. |
| J2 | USD_CONNECTOR | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| S1 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | APK2112-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | GP3906-TLP | GP3906-TLP | No supported OOMP component family could be inferred. |
| U3 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/GPS_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gps_shield_gps_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [example_0027](../board_pattern_gnss/example/example_0027/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="GPS Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0327/README.md) · [UART](../interface_digital_uart/example/example_0388/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0019/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0019/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0605/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0674/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0419/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0676/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0449/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0588/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0238/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Indicator](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Address bias](#circuit-5) | [Coin cell](#circuit-6) | [Gps](#circuit-7) | [Strap](#circuit-8) | [Arduino shield](#circuit-9) | [Data only header](#circuit-10) | [UART header](#circuit-11) | [Host breakout header](#circuit-12) | [Power and data header](#circuit-13) | [Power header](#circuit-14) | [Return only header](#circuit-15) | [GPIO header](#circuit-16) | [Switch](#circuit-17) | [Txb0108](#circuit-18) | [Removable](#circuit-19) | [Reset](#circuit-20)

<a name="circuit-1"></a>
### Activity · D2 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0813](../functional_block_indicator_activity/example/example_0813/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 330](https://oom.lt/electronic_resistor_0603_330_ohm) · SJ9 GPS-LED (unmatched) |

<a name="circuit-2"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0312](../functional_block_indicator_status_power/example/example_0312/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ2 PWR-LED (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U1 · APK2112-3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0131](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0131/README.md)<br>↳ Input bypass · C1 1.0uF · 5V to GND<br>↳ Output bypass · C2 1.0uF · 3.3V to GND | U1 APK2112-3.3V (unmatched) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C3 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1492](../functional_block_analog_capacitor/example/example_1492/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Address bias · 2 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0085](../functional_block_configuration_address_bias/example/example_0085/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0086](../functional_block_configuration_address_bias/example/example_0086/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-6"></a>
### Coin cell · BAT1 · 12mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0034](../functional_block_battery_coin_cell/example/example_0034/README.md) | BAT1 12mm (unmatched) |

<a name="circuit-7"></a>
### Gps · U2 · GP3906-TLP

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Gps · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gps](../../navigation/functional_block/communication/gps/README.md) / [example_0006](../functional_block_communication_gps/example/example_0006/README.md) | U2 GP3906-TLP (unmatched) |

<a name="circuit-8"></a>
### Strap · CS · D_RX + 7 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0904](../functional_block_configuration_strap/example/example_0904/README.md) | SJ6 CS (unmatched) |
| [B10 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0905](../functional_block_configuration_strap/example/example_0905/README.md) | SJ4 D_RX (unmatched) |
| [B11 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0906](../functional_block_configuration_strap/example/example_0906/README.md) | SJ5 D_TX (unmatched) |
| [B12 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0907](../functional_block_configuration_strap/example/example_0907/README.md) | SJ3 IOREF (unmatched) |
| [B13 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0908](../functional_block_configuration_strap/example/example_0908/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B14 · Strap · SJ11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0909](../functional_block_configuration_strap/example/example_0909/README.md) | SJ11 VBAT-3.3V (unmatched) |
| [B15 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0910](../functional_block_configuration_strap/example/example_0910/README.md) | SJ8 uSD-MISO (unmatched) |
| [B16 · Strap · SJ10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0911](../functional_block_configuration_strap/example/example_0911/README.md) | SJ10 uSD-MOSI (unmatched) |
| [B17 · Strap · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0912](../functional_block_configuration_strap/example/example_0912/README.md) | SJ7 uSD-SCK (unmatched) |

<a name="circuit-9"></a>
### Arduino shield · J1 · 38 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Arduino shield · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0053](../functional_block_connector_arduino/example/example_0053/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | J1 ARDUINO_R3_SHIELD (unmatched) |

<a name="circuit-10"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Data only header · JP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2572](../functional_block_connector_header/example/example_2572/README.md)<br>JP16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP16 M01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B20 · Data only header · JP17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2573](../functional_block_connector_header/example/example_2573/README.md)<br>JP17 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP17 M01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-11"></a>
### UART header · 2 × 8 pads · 2.54 mm · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · UART header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2574](../functional_block_connector_header/example/example_2574/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP15 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B24 · UART header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2577](../functional_block_connector_header/example/example_2577/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP13 M08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B25 · UART header · JP21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2578](../functional_block_connector_header/example/example_2578/README.md)<br>JP21 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP21 M08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-12"></a>
### Host breakout header · 8 × 10 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Host breakout header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2575](../functional_block_connector_header/example/example_2575/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B28 · Unassigned lands header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP11 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B29 · Unassigned lands header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP12 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B31 · Unassigned lands header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B32 · Unassigned lands header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B33 · Unassigned lands header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP6 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B34 · Unassigned lands header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP7 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B35 · Unassigned lands header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP8 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B36 · Unassigned lands header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1811](../functional_block_connector_header/example/example_1811/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP9 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-13"></a>
### Power and data header · JP3 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2576](../functional_block_connector_header/example/example_2576/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-14"></a>
### Power header · JP1 · 10 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2579](../functional_block_connector_header/example/example_2579/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-15"></a>
### Return only header · JP10 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Return only header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2580](../functional_block_connector_header/example/example_2580/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP10 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-16"></a>
### GPIO header · JP14 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B30 · GPIO header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2581](../functional_block_connector_header/example/example_2581/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP14 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-17"></a>
### Switch · S2 · DPDT

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0664](../functional_block_input_switch/example/example_0664/README.md) | [S2 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-18"></a>
### Txb0108 · U3 · TXB0108

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Txb0108 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [example_0010](../functional_block_level_translation_integrated_txb0108/example/example_0010/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND (inferred, 2.36 mm) | U3 TXB0108 (unmatched) |
| [B40 · Local bypass for U3 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-19"></a>
### Removable · J2 · USD_CONNECTOR

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Removable · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0091](../functional_block_memory_removable/example/example_0091/README.md) | J2 USD_CONNECTOR (unmatched) |

<a name="circuit-20"></a>
### Reset · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0192](../functional_block_programming_reset/example/example_0192/README.md) | S1 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S2 selects serial paths. SJ7/8/10 select SPI sources. Check SJ3 for IOREF and SJ11 for battery coupling.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

41 blocks · 285 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B18) | Arduino GPS serial | HW_RX and HW_TX share the rows with D8_SW_RX and D9_SW_TX for serial routing. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B19) | Control contacts | CD reaches the card detect contact. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B20) | Control contacts | HV_CS reaches SJ6 and U3. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B21) | Switched serial | The two S2 contacts run through SJ4/5 to D8_SW_RX and D9_SW_TX. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B22) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | IOREF, RESET, 5V and 3.3VIN reach J1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B24) | Serial access | HW_RX and HW_TX share host digital lines and reach S2. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B25) | GPS interface | GPS_RX/TX, FIX, reset and PPS reach U2. V_BATT reaches the backup branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Selectable rail | All ten contacts share the SJ1 selected rail. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B27) | Ground access | Shared contacts on GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B28) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B29) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B30) | Host digital row | D8/D9 are switched serial. D10–13 can feed SPI through the card links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B32) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B33) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B34) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B35) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B36) | Unassigned lands | No signal assigned to these contacts in the source. |
<!-- catalogue-blocks:end -->

# Hardware/MG2639 Cellular Shield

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

OOMP matched **34 of 44 eligible references (77.3%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 66 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C9 | 2 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C7 | 3 | [`electronic_capacitor_0603_33_pico_farad`](https://oom.lt/electronic_capacitor_0603_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C8, C10, C11 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP9 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R7, R8, R9 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d`](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 12mm coincell | BATTCON_12MM | No supported OOMP component family could be inferred. |
| C6 | 100uF | EIA7343 | Component family was inferred, but package size was not. |
| JP3 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD_NOLABELS | No supported OOMP component family could be inferred. |
| JP4 | SIMHOLDER | SIMHOLDER | No supported OOMP component family could be inferred. |
| JP8 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | BOOT | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S2 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | SPX29302 | Q5-DD_SPX29300 | No supported OOMP component family could be inferred. |
| U3 | MG2639V3 | MG2639 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MG2639_Cellular_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mg2639_cellular_shield_mg2639_cellular_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [cellular](../../navigation/board_pattern/radio/cellular/README.md) / [example_0011](../board_pattern_radio_cellular/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="MG2639 Cellular Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0972/README.md) · [UART](../interface_digital_uart/example/example_0501/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0033/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0033/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0788/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0878/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0777/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0308/README.md) |

[Activity](#circuit-1) | [Indicator](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Transistor](#circuit-7) | [Coin cell](#circuit-8) | [Cellular](#circuit-9) | [Strap](#circuit-10) | [Contact](#circuit-11) | [Modem audio header](#circuit-12) | [Power header](#circuit-13) | [GPIO header](#circuit-14) | [UART header](#circuit-15) | [USB header](#circuit-16) | [Arduino shield](#circuit-17) | [Sim](#circuit-18) | [Switch](#circuit-19) | [Txb0104](#circuit-20) | [3.8V rail bypass](#circuit-21) | [Reset](#circuit-22) | [Test contacts](#circuit-23)

<a name="circuit-1"></a>
### Activity · GREEN · YELLOW

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0939](../functional_block_indicator_activity/example/example_0939/README.md) | [D3 GREEN](https://oom.lt/electronic_led_1206_green) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0940](../functional_block_indicator_activity/example/example_0940/README.md) | [D2 YELLOW](https://oom.lt/electronic_led_1206_yellow) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0353](../functional_block_indicator_status_power/example/example_0353/README.md) | [D1 RED](https://oom.lt/electronic_led_1206_red) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U1 · SPX29302

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0121](../functional_block_power_supply_linear_regulator/example/example_0121/README.md) | U1 SPX29302 (unmatched) |

<a name="circuit-4"></a>
### Capacitor · 3 × 0.1uF · 3 × 33pF + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1739](../functional_block_analog_capacitor/example/example_1739/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1743](../functional_block_analog_capacitor/example/example_1743/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1744](../functional_block_analog_capacitor/example/example_1744/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1745](../functional_block_analog_capacitor/example/example_1745/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1746](../functional_block_analog_capacitor/example/example_1746/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) |
| [B10 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1740](../functional_block_analog_capacitor/example/example_1740/README.md) | [C2 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) |
| [B11 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1741](../functional_block_analog_capacitor/example/example_1741/README.md) | [C3 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) |
| [B12 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1742](../functional_block_analog_capacitor/example/example_1742/README.md) | [C7 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) |

<a name="circuit-5"></a>
### Rail bias · 2 × 1K

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2064](../functional_block_analog_rail_bias/example/example_2064/README.md) | [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2065](../functional_block_analog_rail_bias/example/example_2065/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Resistor · 2 × 10K · 2 × 22 + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1318](../functional_block_analog_resistor/example/example_1318/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1319](../functional_block_analog_resistor/example/example_1319/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B17 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1320](../functional_block_analog_resistor/example/example_1320/README.md) | [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B18 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1321](../functional_block_analog_resistor/example/example_1321/README.md) | [R10 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B19 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1322](../functional_block_analog_resistor/example/example_1322/README.md) | [R11 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B20 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1323](../functional_block_analog_resistor/example/example_1323/README.md) | [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-7"></a>
### Transistor · Q1 · MMBT2222A

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0345](../functional_block_analog_transistor/example/example_0345/README.md) | Q1 MMBT2222A (unmatched) |

<a name="circuit-8"></a>
### Coin cell · BAT1 · 12mm coincell

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0040](../functional_block_battery_coin_cell/example/example_0040/README.md) | BAT1 12mm coincell (unmatched) |

<a name="circuit-9"></a>
### Cellular · U3 · MG2639V3

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Cellular · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [cellular](../../navigation/functional_block/communication/cellular/README.md) / [example_0008](../functional_block_communication_cellular/example/example_0008/README.md) | U3 MG2639V3 (unmatched) |

<a name="circuit-10"></a>
### Strap · 5 × JUMPER-PAD-3-2OF3_NC_BY_TRACE · BOOT + 4 more

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1103](../functional_block_configuration_strap/example/example_1103/README.md) | SJ1 BOOT (unmatched) |
| [B25 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1104](../functional_block_configuration_strap/example/example_1104/README.md) | SJ8 FTDI_VCCIO (unmatched) |
| [B26 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1105](../functional_block_configuration_strap/example/example_1105/README.md) | SJ4 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |
| [B27 · Strap · SJ10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1106](../functional_block_configuration_strap/example/example_1106/README.md) | SJ10 JUMPER-PAD-3-2OF3_NC_BY_TRACE (unmatched) |
| [B28 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1107](../functional_block_configuration_strap/example/example_1107/README.md) | SJ5 JUMPER-PAD-3-2OF3_NC_BY_TRACE (unmatched) |
| [B29 · Strap · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1108](../functional_block_configuration_strap/example/example_1108/README.md) | SJ6 JUMPER-PAD-3-2OF3_NC_BY_TRACE (unmatched) |
| [B30 · Strap · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1109](../functional_block_configuration_strap/example/example_1109/README.md) | SJ7 JUMPER-PAD-3-2OF3_NC_BY_TRACE (unmatched) |
| [B31 · Strap · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1110](../functional_block_configuration_strap/example/example_1110/README.md) | SJ9 JUMPER-PAD-3-2OF3_NC_BY_TRACE (unmatched) |
| [B32 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1111](../functional_block_configuration_strap/example/example_1111/README.md) | SJ2 VBAT1 (unmatched) |
| [B33 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1112](../functional_block_configuration_strap/example/example_1112/README.md) | SJ3 VBAT_EN (unmatched) |

<a name="circuit-11"></a>
### Contact · JP1 · 2 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Contact · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0444](../functional_block_connector_contact/example/example_0444/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [2_mm](../../navigation/functional_block/connector/unclassified/jst/2_mm/README.md) | JP1 DNP (unmatched) |

<a name="circuit-12"></a>
### Modem audio header · JP5 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Modem audio header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2917](../functional_block_connector_header/example/example_2917/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 AUDIO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-13"></a>
### Power header · JP2 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2918](../functional_block_connector_header/example/example_2918/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-14"></a>
### GPIO header · JP6 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B37 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2919](../functional_block_connector_header/example/example_2919/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP6 MISC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-15"></a>
### UART header · 2 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B38 · UART header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2920](../functional_block_connector_header/example/example_2920/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP7 UART2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B41 · UART header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0033](../functional_block_connector_header_io/example/example_0033/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP8 FTDI_BASICPTH (unmatched) |

<a name="circuit-16"></a>
### USB header · JP9 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B39 · USB header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2921](../functional_block_connector_header/example/example_2921/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [header](../../navigation/functional_block/connector/usb/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | [JP9 USB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-17"></a>
### Arduino shield · JP3 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Arduino shield · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0035](../functional_block_connector_header_arduino/example/example_0035/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | JP3 ARDUINO_R3_SHIELD (unmatched) |

<a name="circuit-18"></a>
### Sim · JP4 · SIMHOLDER

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Sim · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sim](../../navigation/functional_block/connector/sim/README.md) / [example_0012](../functional_block_connector_sim/example/example_0012/README.md) | JP4 SIMHOLDER (unmatched) |

<a name="circuit-19"></a>
### Switch · S1 · BOOT

| Circuit and taxonomy | Components |
|---|---|
| [B43 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0717](../functional_block_input_switch/example/example_0717/README.md) | S1 BOOT (unmatched) |

<a name="circuit-20"></a>
### Txb0104 · U2 · TXB0104

| Circuit and taxonomy | Components |
|---|---|
| [B44 · Txb0104 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [example_0012](../functional_block_level_translation_integrated_txb0104/example/example_0012/README.md) | [U2 TXB0104](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) |

<a name="circuit-21"></a>
### 3.8V rail bypass · 0.1uF · 100uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B45 · 3.8V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1425](../functional_block_power_supply_bypass/example/example_1425/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B46 · 3.8V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1426](../functional_block_power_supply_bypass/example/example_1426/README.md) | C6 100uF (unmatched) |
| [B47 · 3.8V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1427](../functional_block_power_supply_bypass/example/example_1427/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) |

<a name="circuit-22"></a>
### Reset · S2 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B48 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0219](../functional_block_programming_reset/example/example_0219/README.md) | S2 RESET (unmatched) |

<a name="circuit-23"></a>
### Test contacts · 3 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B49 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1156](../functional_block_test_contact/example/example_1156/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B50 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1157](../functional_block_test_contact/example/example_1157/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B51 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f40de6&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1158](../functional_block_test_contact/example/example_1158/README.md) | TP3 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 translates serial and control. Check serial routing before driving JP8. The MG2639 charge pin is a separate singleton.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

51 blocks · 232 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B35) | Modem audio | EAR_L to U3. GND to U1. MIC_N0 to U3. MIC_P0 to U3. MIC_P1 to U3. RECN to U3. RECP to U3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B36) | Supply contact | GND to U1. Net-(JP1-Pad2) to JP1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B37) | Modem GPIO | GPIO1/SCL and GPIO2/SDA reach U3 as alternate labels. Confirm mode, SYSRST and VDDIO. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B38) | Serial access | RX2-2.8V to U3. TX2-2.8V to U3. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B39) | USB data | R10 and R11 couple pins 4 and 3 to USB- and USB+. Verify ground and supply separately. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B40) | Arduino host | RXI and TXO plus RX-SOFT, TX-SOFT, GRX-SOFT and GTX-SOFT require routing checks. RING and ON/OFF are separate. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B41) | High side serial | GND to U1. Net-(JP8-4) to SJ8. RX-HV to U2. TX-HV to U2. |
<!-- catalogue-blocks:end -->

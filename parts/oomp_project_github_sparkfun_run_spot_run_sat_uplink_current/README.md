# Hardware/SatUplink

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

OOMP matched **26 of 32 eligible references (81.2%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C6, C12, C14 | 5 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C8, C13 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C7, C10, C15 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C11, C16 | 3 | [`electronic_capacitor_0402_470_nano_farad`](https://oom.lt/electronic_capacitor_0402_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653`](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | MIC5219-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | AP7311-1.8 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | SPOT-CONNECT | SPOT-CONNECT | No supported OOMP component family could be inferred. |
| U5 | ARDUINO_SHIELD | DUEMILANOVE_VIAS | No supported OOMP component family could be inferred. |
| U6 | MIC5219-3.0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U7 | MIC5219-3.0 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Run-SPOT-Run)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [satellite](../../navigation/board_pattern/radio/satellite/README.md) / [example_0001](../board_pattern_radio_satellite/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Sat Uplink modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0251/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0286/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0196/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0206/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0260/README.md) |

[Linear regulator](#circuit-1) | [Linear regulator](#circuit-2) | [Linear regulator](#circuit-3) | [Activity](#circuit-4) | [Indicator](#circuit-5) | [Linear regulator](#circuit-6) | [Capacitor](#circuit-7) | [Radio](#circuit-8) | [Enable pulldown](#circuit-9) | [Arduino shield](#circuit-10) | [Power header](#circuit-11) | [UART header](#circuit-12) | [74hc4050](#circuit-13)

<a name="circuit-1"></a>
### Linear regulator · U6 · MIC5219-3.0

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521930](../../navigation/functional_block/power_supply/linear_regulator/mic521930/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_mic521930/example/example_0001/README.md)<br>↳ Output bypass · C5 1uF · 3V-GPS to GND<br>↳ Output bypass · C6 10uF · 3V-GPS to GND<br>↳ Output bypass · C7 0.1uF · 3V-GPS to GND | U6 MIC5219-3.0 (unmatched) · [C9 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-2"></a>
### Linear regulator · U7 · MIC5219-3.0

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521930](../../navigation/functional_block/power_supply/linear_regulator/mic521930/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_mic521930/example/example_0002/README.md)<br>↳ Output bypass · C13 1uF · 3V-PIC to GND<br>↳ Output bypass · C14 10uF · 3V-PIC to GND<br>↳ Output bypass · C15 0.1uF · 3V-PIC to GND | U7 MIC5219-3.0 (unmatched) · [C16 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) · [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C13 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-3"></a>
### Linear regulator · U2 · AP7311-1.8

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap7311](../../navigation/functional_block/power_supply/linear_regulator/ap7311/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_ap7311/example/example_0001/README.md)<br>↳ Output bypass · C10 0.1uF · 1.8V-GPS to GND<br>↳ Output bypass · C12 10uF · 1.8V-GPS to GND<br>↳ Output bypass · C8 1uF · 1.8V-GPS to GND | U2 AP7311-1.8 (unmatched) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C12 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C8 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-4"></a>
### Activity · Blue · Green

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0533](../functional_block_indicator_activity/example/example_0533/README.md) | [LED2 Blue](https://oom.lt/electronic_led_0603_blue) · [R3 330](https://oom.lt/electronic_resistor_0402_330_ohm) · SJ2 SOLDERJUMPERTRACE (unmatched) |
| [B5 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0534](../functional_block_indicator_activity/example/example_0534/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R4 330](https://oom.lt/electronic_resistor_0402_330_ohm) · SJ1 SOLDERJUMPERTRACE (unmatched) |

<a name="circuit-5"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0218](../functional_block_indicator_status_power/example/example_0218/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-6"></a>
### Linear regulator · U1 · MIC5219-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521933](../../navigation/functional_block/power_supply/linear_regulator/mic521933/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_mic521933/example/example_0001/README.md)<br>↳ Input bypass · C1 10uF · 5V to GND<br>↳ Output bypass · C2 10uF · 3.3V to GND<br>↳ Output bypass · C3 1uF · 3.3V to GND<br>↳ Output bypass · C4 0.1uF · 3.3V to GND | U1 MIC5219-3.3 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-7"></a>
### Capacitor · C11 · 470nF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1042](../functional_block_analog_capacitor/example/example_1042/README.md) | [C11 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) |

<a name="circuit-8"></a>
### Radio · U4 · SPOT-CONNECT

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Radio · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [example_0013](../functional_block_communication_radio/example/example_0013/README.md) | U4 SPOT-CONNECT (unmatched) |

<a name="circuit-9"></a>
### Enable pulldown · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Enable pulldown · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_pulldown](../../navigation/functional_block/configuration/enable_pulldown/README.md) / [example_0002](../functional_block_configuration_enable_pulldown/example/example_0002/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-10"></a>
### Arduino shield · U5 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Arduino shield · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0039](../functional_block_connector_arduino/example/example_0039/README.md)<br>U5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U5 ARDUINO_SHIELD (unmatched) |

<a name="circuit-11"></a>
### Power header · JP2 · 5 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1829](../functional_block_connector_header/example/example_1829/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-12"></a>
### UART header · JP8 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1830](../functional_block_connector_header/example/example_1830/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP8 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-13"></a>
### 74hc4050 · U3 · 74HC4050

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 74hc4050 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0037](../functional_block_level_translation_integrated_74hc4050/example/example_0037/README.md) | [U3 74HC4050](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 exposes four distinct rails. JP8 carries PWRCTL, serial and ON. U3 translates ON and RX toward U4 while SPOT-TX-3V goes directly to the shield. PWRCTL is shared by three regulators.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 159 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | GPS and PIC rails | The 1.8V-GPS, 3.3V, 3V-GPS and 3V-PIC outputs share a ground contact. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B13) | Satellite UART and control | SPOT-RX-5V and SPOT-TX-3V accompany ON-5V, PWRCTL, 5V and ground. |
<!-- catalogue-blocks:end -->

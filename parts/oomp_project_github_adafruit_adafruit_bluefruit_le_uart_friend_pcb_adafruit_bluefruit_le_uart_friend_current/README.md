# Adafruit Bluefruit LE UART Friend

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

OOMP matched **19 of 25 eligible references (76.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4, D5, D6, D7 | 4 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$28, U$29 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D8 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| SW1 | EG1319 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | NRF51822_MODULE_MDBT40 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| X1 | JST 2PH | JSTPH2 | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz (535-9166-2-ND) | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-UART-Friend-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [example_0006](../board_pattern_radio_bluetooth/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Bluefruit LE UART Friend modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0081/README.md) · [SWD](../interface_programming_swd/example/example_0024/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0126/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0148/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0145/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0098/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0126/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Diode or](#circuit-1) | [Diode](#circuit-2) | [Activity](#circuit-3) | [Linear regulator](#circuit-4) | [Diode](#circuit-5) | [Resistor](#circuit-6) | [Crystal](#circuit-7) | [Radio](#circuit-8) | [Power · JST PH](#circuit-9) | [UART header](#circuit-10) | [Switch](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### Diode or · D3 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0003](../functional_block_power_supply_diode_or/example/example_0003/README.md) | D3 MBR120 (unmatched) · D8 MBR120 (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Diode · 2 × 1n4148

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [example_0002](../functional_block_level_translation_diode/example/example_0002/README.md) | [D4 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B3 · Diode · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [example_0003](../functional_block_level_translation_diode/example/example_0003/README.md) | [D5 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R4 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

<a name="circuit-3"></a>
### Activity · GREEN · RED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0059](../functional_block_indicator_activity/example/example_0059/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0805_green) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0060](../functional_block_indicator_activity/example/example_0060/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U2 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0004](../functional_block_power_supply_linear_regulator_mic522533/example/example_0004/README.md)<br>↳ Output bypass · C2 1uF · 3.3V to GND<br>↳ Output bypass · C4 10uF · 3.3V to GND | [U2 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-5"></a>
### Diode · 2 × 1n4148

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0067](../functional_block_analog_diode/example/example_0067/README.md) | [D6 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B8 · Diode · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0068](../functional_block_analog_diode/example/example_0068/README.md) | [D7 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-6"></a>
### Resistor · R7 · 2K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0102](../functional_block_analog_resistor/example/example_0102/README.md) | [R7 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

<a name="circuit-7"></a>
### Crystal · Y1 · 32.768kHz (535-9166-2-ND)

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0017](../functional_block_clock_crystal/example/example_0017/README.md) | Y1 32.768kHz (535-9166-2-ND) (unmatched) |

<a name="circuit-8"></a>
### Radio · U1 · NRF51822_MODULE_MDBT40

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [mdbt40](../../navigation/functional_block/communication/radio/mdbt40/README.md) / [example_0001](../functional_block_communication_radio_mdbt40/example/example_0001/README.md)<br>↳ Local bypass · C1 1uF · 3.3V to GND (inferred, 2.43 mm) | U1 NRF51822_MODULE_MDBT40 (unmatched) |
| [B15 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0229](../functional_block_power_supply_bypass/example/example_0229/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-9"></a>
### Power · JST PH · X1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0012](../functional_block_connector_contact/example/example_0012/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 JST 2PH (unmatched) |

<a name="circuit-10"></a>
### UART header · JP1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0208](../functional_block_connector_header/example/example_0208/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 HEADER-1X876MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-11"></a>
### Switch · SW1 · EG1319

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0087](../functional_block_input_switch/example/example_0087/README.md) | SW1 EG1319 (unmatched) |

<a name="circuit-12"></a>
### Test contacts · 2 × FCTRST · SWCLK + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0067](../functional_block_test_contact/example/example_0067/README.md) | TP3 FCTRST (unmatched) |
| [B17 · Test contacts · VTREF0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0068](../functional_block_test_contact/example/example_0068/README.md) | VTREF0 FCTRST (unmatched) |
| [B18 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0069](../functional_block_test_contact/example/example_0069/README.md) | TP1 SWCLK (unmatched) |
| [B19 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0070](../functional_block_test_contact/example/example_0070/README.md) | TP2 SWDIO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D4 and D5 couple CTS and RXD domains. RTS_O and TX_O return directly. Y1 spans XL1 and XL2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 103 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

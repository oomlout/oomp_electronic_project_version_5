# Adafruit Bluefruit LE SPI Friend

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

OOMP matched **17 of 19 eligible references (89.5%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_logic_dual_buffer_sot_23_6_texas_instruments_sn74lvc2g34dbvr`](https://oom.lt/electronic_ic_logic_dual_buffer_sot_23_6_texas_instruments_sn74lvc2g34dbvr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$28, U$29 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | 32KB NRF51822 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz (535-9166-2-ND) | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-SPI-Friend-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_spi_friend_pcb_adafruit_bluefruit_le_spi_friend_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [example_0011](../board_pattern_radio_bluetooth/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Bluefruit LE SPI Friend modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0340/README.md) · [SWD](../interface_programming_swd/example/example_0111/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0629/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0705/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0438/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0701/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0611/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0281/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Bus channel](#circuit-1) | [Activity](#circuit-2) | [Linear regulator](#circuit-3) | [Diode](#circuit-4) | [Rail bias](#circuit-5) | [Crystal](#circuit-6) | [Radio](#circuit-7) | [SPI header](#circuit-8) | [74lvc2g34](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Bus channel · Q1 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0002](../functional_block_level_translation_bus_channel/example/example_0002/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [R4 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

<a name="circuit-2"></a>
### Activity · BLUE · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0275](../functional_block_indicator_activity/example/example_0275/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0805_blue) · [R2 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0276](../functional_block_indicator_activity/example/example_0276/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R1 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U2 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0023](../functional_block_power_supply_linear_regulator_mic5225/example/example_0023/README.md)<br>↳ Input bypass · C3 10uF · VIN to GND | [U2 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Diode · D3 · 1N4148

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0279](../functional_block_analog_diode/example/example_0279/README.md) | [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-5"></a>
### Rail bias · R5 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0559](../functional_block_analog_rail_bias/example/example_0559/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

<a name="circuit-6"></a>
### Crystal · Y1 · 32.768kHz (535-9166-2-ND)

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0050](../functional_block_clock_crystal/example/example_0050/README.md) | Y1 32.768kHz (535-9166-2-ND) (unmatched) |

<a name="circuit-7"></a>
### Radio · U1 · 32KB NRF51822

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [nrf51822](../../navigation/functional_block/communication/radio/nrf51822/README.md) / [example_0002](../functional_block_communication_radio_nrf51822/example/example_0002/README.md)<br>↳ Local bypass · C1 1uF · 3.3V to GND (inferred, 2.59 mm) | U1 32KB NRF51822 (unmatched) |
| [B12 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0032](../functional_block_power_supply_bypass/example/example_0032/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-8"></a>
### SPI header · JP2 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · SPI header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0991](../functional_block_connector_header/example/example_0991/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP2 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-9"></a>
### 74lvc2g34 · IC1 · 74LVC2G34DBVR

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 74lvc2g34 · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc2g34](../../navigation/functional_block/level_translation/integrated/74lvc2g34/README.md) / [example_0002](../functional_block_level_translation_integrated_74lvc2g34/example/example_0002/README.md) | [IC1 74LVC2G34DBVR](https://oom.lt/electronic_ic_logic_dual_buffer_sot_23_6_texas_instruments_sn74lvc2g34dbvr) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0684](../functional_block_power_supply_bypass/example/example_0684/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Test contacts · FCTRST · SWCLK + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0313](../functional_block_test_contact/example/example_0313/README.md) | TP3 FCTRST (unmatched) |
| [B14 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0069](../functional_block_test_contact/example/example_0069/README.md) | TP1 SWCLK (unmatched) |
| [B15 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0070](../functional_block_test_contact/example/example_0070/README.md) | TP2 SWDIO (unmatched) |
| [B16 · Test contacts · VTREF0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0379f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0314](../functional_block_test_contact/example/example_0314/README.md) | VTREF0 THREEV (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 buffers MOSI and SCK. D3 couples select while Q1 translates SWDIO/RST. Check DFU and IRQ separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 93 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | SPI and control | SCK and MOSI reach IC1. MISO and IRQ return directly. SWDIO/RST crosses Q1. |
<!-- catalogue-blocks:end -->

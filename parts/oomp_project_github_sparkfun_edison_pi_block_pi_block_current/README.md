# Hardware/Pi_Block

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

OOMP matched **26 of 37 eligible references (70.3%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C6, C7, C11 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12, C13 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat20j`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R9 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R11 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_680000_ohm`](https://oom.lt/electronic_resistor_0603_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_120000_ohm`](https://oom.lt/electronic_resistor_0603_120000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur`](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U3 | 1 | [`electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51`](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U4 | 1 | [`electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt`](https://oom.lt/electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 9.0pF | 0603-CAP | The exact normalized component is not present in the OOMP parts directory. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | RASPBERRYPI-GPIOPTH | 2X13-SHROUDED | No supported OOMP component family could be inferred. |
| JP3 | USB_MICROB | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| L1 | 1.0uH | INDUCTOR-SRP4020 | Component family was inferred, but package size was not. |
| Q1 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | POWER | TACTILE_SWITCH-SMD-RIGHT-ANGLE | No supported OOMP component family could be inferred. |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U5 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U6 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |
| U7 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_Pi_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_pi_block_pi_block_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [example_0003](../board_pattern_adapter/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Pi Block modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0403/README.md) · [SPI](../interface_digital_spi/example/example_0179/README.md) · [UART](../interface_digital_uart/example/example_0210/README.md) · [USB data](../interface_digital_usb/example/example_0142/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0185/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0316/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0353/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0359/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0241/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0310/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [Switch](#circuit-2) | [Pullups · I²C](#circuit-3) | [Activity](#circuit-4) | [Linear regulator](#circuit-5) | [Diode](#circuit-6) | [Rail bias](#circuit-7) | [Transistor](#circuit-8) | [Strap](#circuit-9) | [GPIO header](#circuit-10) | [Edison](#circuit-11) | [GPIO header](#circuit-12) | [USB](#circuit-13) | [Pca9306](#circuit-14) | [Txb0108](#circuit-15) | [1.8V rail bypass](#circuit-16) | [3.3V_LOCAL rail bypass](#circuit-17) | [5V rail bypass](#circuit-18) | [Overcurrent](#circuit-19) | [Test contacts](#circuit-20)

<a name="circuit-1"></a>
### Switching converter · U4 · TPS62065

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62065](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/README.md) / [example_0002](../functional_block_power_supply_switching_converter_buck_tps62065/example/example_0002/README.md) | [U4 TPS62065](https://oom.lt/electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt) · L1 1.0uH (unmatched) · [R7 680k](https://oom.lt/electronic_resistor_0603_680000_ohm) · [R8 120k](https://oom.lt/electronic_resistor_0603_120000_ohm) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · C9 9.0pF (unmatched) · [C10 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Switch · S1 · POWER

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0534](../functional_block_input_switch/example/example_0534/README.md) | S1 POWER (unmatched) · [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R10 220](https://oom.lt/electronic_resistor_0603_220_ohm) |

<a name="circuit-3"></a>
### Pullups · I²C · 10K · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0196](../functional_block_communication_i2c_pullups/example/example_0196/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ2 JUMPER-PAD-3-NC_BY_PASTE (unmatched) |
| [B5 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0197](../functional_block_communication_i2c_pullups/example/example_0197/README.md) | R4 DNP (unmatched) · R5 DNP (unmatched) |

<a name="circuit-4"></a>
### Activity · D3 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0579](../functional_block_indicator_activity/example/example_0579/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · U5 · MIC5219 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [example_0005](../functional_block_power_supply_linear_regulator_mic5219/example/example_0005/README.md)<br>↳ Output bypass · C3 10uF · 3.3V_LOCAL to GND<br>↳ Output bypass · C4 0.1uF · 3.3V_LOCAL to GND | U5 MIC5219 3.3V (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Diode · D1 · BAT20J

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0423](../functional_block_analog_diode/example/example_0423/README.md) | [D1 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) |

<a name="circuit-7"></a>
### Rail bias · 1K · 200k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1317](../functional_block_analog_rail_bias/example/example_1317/README.md) | [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B9 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1318](../functional_block_analog_rail_bias/example/example_1318/README.md) | [R3 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) |

<a name="circuit-8"></a>
### Transistor · Q1 · 200mA/50V

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0227](../functional_block_analog_transistor/example/example_0227/README.md) | Q1 200mA/50V (unmatched) |

<a name="circuit-9"></a>
### Strap · SJ1 · JUMPER-PAD-2-NOYES_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0695](../functional_block_configuration_strap/example/example_0695/README.md) | SJ1 JUMPER-PAD-2-NOYES_SILK (unmatched) |

<a name="circuit-10"></a>
### GPIO header · U3 · 2 × 37 · 0.4 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [example_0001](../functional_block_connector_header_edison/example/example_0001/README.md)<br>U3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [0_4_mm](../../navigation/functional_block/connector/gpio/header/0_4_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/0_4_mm/dual_row/README.md) | [U3 EDISON_CONNECTOR_FULLHEADER](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) |

<a name="circuit-11"></a>
### Edison · U2 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Edison · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0002](../functional_block_connector_host_edison/example/example_0002/README.md) | U2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |

<a name="circuit-12"></a>
### GPIO header · JP1 · 2 × 13 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0025](../functional_block_connector_host_raspberry_pi/example/example_0025/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP1 RASPBERRYPI-GPIOPTH (unmatched) |

<a name="circuit-13"></a>
### USB · JP3 · USB_MICROB

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0262](../functional_block_connector_usb/example/example_0262/README.md) | JP3 USB_MICROB (unmatched) |

<a name="circuit-14"></a>
### Pca9306 · U1 · PCA9306

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Pca9306 · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [example_0005](../functional_block_level_translation_integrated_pca9306/example/example_0005/README.md) | [U1 PCA9306](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) |

<a name="circuit-15"></a>
### Txb0108 · 2 × TXB0108

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Txb0108 · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [example_0006](../functional_block_level_translation_integrated_txb0108/example/example_0006/README.md) | U6 TXB0108 (unmatched) |
| [B18 · Txb0108 · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [example_0007](../functional_block_level_translation_integrated_txb0108/example/example_0007/README.md)<br>↳ Local bypass · C7 0.1uF · 1.8V to GND (inferred, 3.34 mm) | U7 TXB0108 (unmatched) |
| [B24 · Local bypass for U7 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1076](../functional_block_power_supply_bypass/example/example_1076/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-16"></a>
### 1.8V rail bypass · 2 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · 1.8V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1076](../functional_block_power_supply_bypass/example/example_1076/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B22 · 1.8V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1076](../functional_block_power_supply_bypass/example/example_1076/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-17"></a>
### 3.3V_LOCAL rail bypass · 3 × 0.1uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 3.3V_LOCAL rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1112](../functional_block_power_supply_bypass/example/example_1112/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · 3.3V_LOCAL rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1112](../functional_block_power_supply_bypass/example/example_1112/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B23 · 3.3V_LOCAL rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1112](../functional_block_power_supply_bypass/example/example_1112/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · 3.3V_LOCAL rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1113](../functional_block_power_supply_bypass/example/example_1113/README.md) | [C13 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-18"></a>
### 5V rail bypass · C12 · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · 5V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1044](../functional_block_power_supply_bypass/example/example_1044/README.md) | [C12 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-19"></a>
### Overcurrent · F1 · PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0042](../functional_block_protection_overcurrent/example/example_0042/README.md) | F1 PTCSMD (unmatched) |

<a name="circuit-20"></a>
### Test contacts · TP1 · TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0739](../functional_block_test_contact/example/example_0739/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 is a 26-contact Pi-style port. U1 passes I2C with optional high-side pulls. R4/R5 marked DNP. U6 and U7 translate the other GPIO, SPI and UART signals. JP3 supplies power only.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 297 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B12) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. SPI2, UART1, GPIO and I2C1 translate to JP1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | Pi expansion | U1 carries HV_SCL/SDA. U7 carries SPI with CE0/1 and RXI/TXO. U6 drives GPIO. 3.3V_LOCAL, 5V and ground reach the row. |
<!-- catalogue-blocks:end -->

# Hardware/Qwiic Flex Glove Controller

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

OOMP matched **13 of 15 eligible references (86.7%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr`](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U4 | 1 | [`electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt`](https://oom.lt/electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R6 | FLEX_SENSOR-4.5{dblquote} | FLEX_SENSOR | Component family was inferred, but package size was not. |
| R7 | FLEX_SENSOR-4.5{dblquote} | FLEX_SENSOR | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Flex_Glove_Controller)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_flex_glove_controller_qwiic_flex_glove_controller_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [example_0007](../board_pattern_sensor/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Flex Glove Controller modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0516/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0121/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0239/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0408/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0454/README.md) |

[Amplifier](#circuit-1) | [Qwiic · I²C](#circuit-2) | [Pullups · I²C](#circuit-3) | [Indicator](#circuit-4) | [Converter](#circuit-5) | [Address](#circuit-6) | [Power header](#circuit-7) | [VCC rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Amplifier · U4 · LMV358

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [lmv358](../../navigation/functional_block/analog/amplifier/lmv358/README.md) / [example_0001](../functional_block_analog_amplifier_lmv358/example/example_0001/README.md) | [U4 LMV358](https://oom.lt/electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt) · R6 FLEX_SENSOR-4.5" (unmatched) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R7 FLEX_SENSOR-4.5" (unmatched) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · TP1 TEST-POINT3 (unmatched) · TP2 TEST-POINT3 (unmatched) |

<a name="circuit-2"></a>
### Qwiic · I²C · J1 · QWIIC_CONNECTORJS-1MM

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Qwiic · I²C · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0111](../functional_block_connector_i2c_qwiic/example/example_0111/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 CONN_02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-3"></a>
### Pullups · I²C · R1 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0327](../functional_block_communication_i2c_pullups/example/example_0327/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-4"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0346](../functional_block_indicator_status_power/example/example_0346/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Converter · U1 · ADS1015

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1015](../../navigation/functional_block/analog/converter/ads1015/README.md) / [example_0005](../functional_block_analog_converter_ads1015/example/example_0005/README.md) | [U1 ADS1015](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) |

<a name="circuit-6"></a>
### Address · JUMPER-SMT_3_1-NC_TRACE_NO-SILK · JUMPER-SMT_3_NO_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0202](../functional_block_configuration_address/example/example_0202/README.md) | JP2 JUMPER-SMT_3_1-NC_TRACE_NO-SILK (unmatched) |
| [B7 · Address · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0203](../functional_block_configuration_address/example/example_0203/README.md) | JP3 JUMPER-SMT_3_NO_NO_SILK (unmatched) |

<a name="circuit-7"></a>
### Power header · J4 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2178](../functional_block_connector_header/example/example_2178/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J4 CONN_02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### VCC rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f454c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1213](../functional_block_power_supply_bypass/example/example_1213/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R6 and R7 are flex elements. LMV358 sections feed A0 and A1 as followers. JP2 and JP3 share the ADC ADDR pin. Check both before use.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 59 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B2) | Flex ADC bus | SCL and SDA reach ADS1015 and Qwiic. Power is on J4. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B8) | Glove power | VCC and GND supply both the analog and ADC circuits. |
<!-- catalogue-blocks:end -->

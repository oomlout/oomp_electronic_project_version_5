# Hardware/SparkFun_Qwiic_12_Bit_ADC_-_4_Channel_ADS1015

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 79 other references. The PCB contains 73 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr`](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J3 | CONN_05X2NO_SILK | 2X5_NOSILK | Component family was inferred, but package size was not. |
| J4 | Screw Pin | SCREWTERMINAL-3.5MM-6 | Component family was inferred, but package size was not. |
| VR1 | 10k | TRIMPOT-SMD-3MM-CLOSED | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_12_Bit_ADC_-_4_Channel_ADS1015)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_12_bit_adc_4_channel_ads1015_spark_fun_qwiic_12_bit_adc_4_channel_ads1015_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [adc](../../navigation/board_pattern/analog/adc/README.md) / [example_0015](../board_pattern_analog_adc/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Qwiic 12 Bit ADC 4 Channel ADS1015 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0945/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0227/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0146/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0444/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0768/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0851/README.md) |

[I²C · JST](#circuit-1) | [Pullups · I²C](#circuit-2) | [Indicator](#circuit-3) | [Converter](#circuit-4) | [Address bias](#circuit-5) | [Strap](#circuit-6) | [Address](#circuit-7) | [Header](#circuit-8) | [Trimmer](#circuit-9) | [VCC rail bypass](#circuit-10)

<a name="circuit-1"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0184](../functional_block_connector_i2c_qwiic/example/example_0184/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/i2c/header/2_54_mm/dual_row/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · J3 CONN_05X2NO_SILK (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R1 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0327](../functional_block_communication_i2c_pullups/example/example_0327/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-3"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0346](../functional_block_indicator_status_power/example/example_0346/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Converter · U1 · ADS1015

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1015](../../navigation/functional_block/analog/converter/ads1015/README.md) / [example_0007](../functional_block_analog_converter_ads1015/example/example_0007/README.md) | [U1 ADS1015](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) |

<a name="circuit-5"></a>
### Address bias · R3 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0101](../functional_block_configuration_address_bias/example/example_0101/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-6"></a>
### Strap · JP4 · JUMPER-SMT_2_NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1058](../functional_block_configuration_strap/example/example_1058/README.md) | JP4 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-7"></a>
### Address · JUMPER-SMT_3_1-NC_TRACE_NO-SILK · JUMPER-SMT_3_NO_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Address · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0260](../functional_block_configuration_address/example/example_0260/README.md) | JP2 JUMPER-SMT_3_1-NC_TRACE_NO-SILK (unmatched) |
| [B8 · Address · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0261](../functional_block_configuration_address/example/example_0261/README.md) | JP3 JUMPER-SMT_3_NO_NO_SILK (unmatched) |

<a name="circuit-8"></a>
### Header · J4 · Screw Pin

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2866](../functional_block_connector_header/example/example_2866/README.md) | J4 Screw Pin (unmatched) |

<a name="circuit-9"></a>
### Trimmer · VR1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Trimmer · VR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [trimmer](../../navigation/functional_block/input/trimmer/README.md) / [example_0001](../functional_block_input_trimmer/example/example_0001/README.md) | VR1 10k (unmatched) |

<a name="circuit-10"></a>
### VCC rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1213](../functional_block_power_supply_bypass/example/example_1213/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

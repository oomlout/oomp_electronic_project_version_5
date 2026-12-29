<!-- pattern-examples:start -->
# Spark Fun open Scale · example_0003

[board_pattern_sensor_load_cell](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bf145)

[<img src="../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3bf145 modules">](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md#inside-the-board)

Source · sparkfun · 3bf145 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [ADC](../../../../navigation/functional_block/analog/adc/hx711/README.md) | U1 · HX711 | [B1](../../../functional_block_analog_adc_hx711/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0484/README.md), [B3](../../../functional_block_indicator_activity/example/example_0485/README.md), [B4](../../../functional_block_indicator_activity/example/example_0486/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 200mA/50V | [B5](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0081/README.md), [B6](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0082/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U4 · ATMEGA328P_TQFP<br>Local bypass C4 (inferred) · Local bypass C6 | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0014/README.md), [B50](../../../functional_block_power_supply_bypass/example/example_1044/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/tmp102/README.md) | U3 · TMP102<br>Local bypass C3 | [B8](../../../functional_block_sensor_environmental_tmp102/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 0.1uF · 2 × 47pF | [B9](../../../functional_block_analog_capacitor/example/example_1374/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0961/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0962/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0963/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0964/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0965/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K · 4.7K + 1 more | [B15](../../../functional_block_analog_rail_bias/example/example_1134/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1135/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1136/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1137/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1138/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1139/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 2 × 27 + 1 more | [B21](../../../functional_block_analog_resistor/example/example_0677/README.md), [B22](../../../functional_block_analog_resistor/example/example_0678/README.md), [B23](../../../functional_block_analog_resistor/example/example_0679/README.md), [B24](../../../functional_block_analog_resistor/example/example_0680/README.md), [B25](../../../functional_block_analog_resistor/example/example_0681/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | MMBT4403 · MOSFET-NCHANNEL2N7002PW | [B26](../../../functional_block_analog_transistor/example/example_0202/README.md), [B27](../../../functional_block_analog_transistor/example/example_0203/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y2 · 16MHZ | [B28](../../../functional_block_clock_crystal/example/example_0099/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U6 · FT231XS<br>Local bypass C7 (inferred) | [B29](../../../functional_block_communication_usb_uart_ft231/example/example_0004/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_1170/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-PAD-2-NC_BY_PASTE · JUMPER-PAD-3-2OF3_NC_BY_PASTE | [B30](../../../functional_block_configuration_strap/example/example_0593/README.md), [B31](../../../functional_block_configuration_strap/example/example_0594/README.md) |
| [DVDD option header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | J1 · 1 pads | [B32](../../../functional_block_connector_header/example/example_1665/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 4 × 3 pads · 2.54 mm · 2 pads · 2.54 mm | [B33](../../../functional_block_connector_header/example/example_1666/README.md), [B34](../../../functional_block_connector_header/example/example_1667/README.md), [B35](../../../functional_block_connector_header/example/example_1668/README.md), [B38](../../../functional_block_connector_header/example/example_1671/README.md), [B39](../../../functional_block_connector_header/example/example_1672/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 5 pads · 2.54 mm · 3 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_1669/README.md), [B37](../../../functional_block_connector_header/example/example_1670/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP9 · 6 pads · 2.54 mm | [B40](../../../functional_block_connector_header_io/example/example_0005/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | JP5 · 2 × 3 · 2.54 mm | [B41](../../../functional_block_connector_header_isp/example/example_0004/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | Screw · Screw Terminals | [B42](../../../functional_block_connector_terminal/example/example_0174/README.md), [B43](../../../functional_block_connector_terminal/example/example_0175/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP7 · USBSMD | [B44](../../../functional_block_connector_usb/example/example_0230/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B45](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 1.0uF | [B46](../../../functional_block_power_supply_bypass/example/example_1042/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_1043/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 1.0uF · 10uF | [B49](../../../functional_block_power_supply_bypass/example/example_1044/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_1182/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 3.3uH | [B52](../../../functional_block_power_supply_inductor/example/example_0049/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S2 · Reset | [B53](../../../functional_block_programming_reset/example/example_0130/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · PTCSMD | [B54](../../../functional_block_protection_overcurrent/example/example_0026/README.md) |
<!-- pattern-examples:end -->

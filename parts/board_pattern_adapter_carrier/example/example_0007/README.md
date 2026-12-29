<!-- pattern-examples:start -->
# Spark Fun Digi XBee Explorer USB C · example_0007

[board_pattern_adapter_carrier](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565d7b)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="565d7b modules">](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/README.md#inside-the-board)

Source · sparkfun · 565d7b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J3 · USB Female Type C Connector | [B1](../../../functional_block_connector_usb/example/example_0255/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0113/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R14 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0230/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B4](../../../functional_block_indicator_activity/example/example_0662/README.md), [B6](../../../functional_block_indicator_activity/example/example_0663/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · Red | [B5](../../../functional_block_indicator_status_power/example/example_0222/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10nF | [B7](../../../functional_block_analog_capacitor/example/example_1392/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1268/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R3 · 10k | [B9](../../../functional_block_analog_rail_bias/example/example_1667/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U7 · FT231XS<br>Local bypass C11 (inferred) · Local bypass C12 (inferred) · Local bypass C14 (inferred) | [B10](../../../functional_block_communication_usb_uart_ft231/example/example_0005/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1173/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SHLD0 · JUMPER-SMT_2_NC_TRACE_SILK | [B11](../../../functional_block_configuration_strap/example/example_1046/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | J1 · 1 pads | [B12](../../../functional_block_connector_header/example/example_2198/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J8 · 1 pads | [B13](../../../functional_block_connector_header/example/example_2195/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 10 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_2196/README.md), [B15](../../../functional_block_connector_header/example/example_2197/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J2 · 20 pads | [B16](../../../functional_block_connector_header_xbee/example/example_0003/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL | [B17](../../../functional_block_input_switch/example/example_0583/README.md), [B18](../../../functional_block_input_switch/example/example_0584/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 22uF · 0.1uF + 4 more | [B21](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_1191/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_1192/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1020/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1194/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1194/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1195/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 3.9UH | [B30](../../../functional_block_power_supply_inductor/example/example_0068/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/ap63203/README.md) | U2 · AP63203<br>Input bypass C1 (inferred) | [B31](../../../functional_block_power_supply_switching_converter_ap63203/example/example_0002/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_1193/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | U5 · ESD Diode | [B32](../../../functional_block_protection_transient_suppression/example/example_0049/README.md) |
<!-- pattern-examples:end -->

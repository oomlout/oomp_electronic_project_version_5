<!-- pattern-examples:start -->
# Spark Fun STUSB4500 USB PD · example_0002

[board_pattern_power_converter_usb_pd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2418a)

[<img src="../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b2418a modules">](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md#inside-the-board)

Source · sparkfun · b2418a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Usb pd](../../../../navigation/functional_block/communication/usb_pd/stusb4500/README.md) | U1 · STUSB4500<br>Local bypass C6 | [B1](../../../functional_block_communication_usb_pd_stusb4500/example/example_0001/README.md) |
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | Q1 · 9A/30V/15mΩ | [B2](../../../functional_block_power_supply_load_switch/example/example_0023/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 100k | [B3](../../../functional_block_configuration_address_bias/example/example_0080/README.md), [B4](../../../functional_block_configuration_address_bias/example/example_0081/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B5](../../../functional_block_programming_reset/example/example_0187/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0146/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 2.2k | [B7](../../../functional_block_communication_i2c_pullups/example/example_0272/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B8](../../../functional_block_indicator_activity/example/example_0799/README.md), [B9](../../../functional_block_indicator_activity/example/example_0801/README.md), [B10](../../../functional_block_indicator_activity/example/example_0800/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J6 · 2 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_2507/README.md) |
| [USB header](../../../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | J7 · 7 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_2508/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | J5 · CONN_023.5MM | [B13](../../../functional_block_connector_terminal/example/example_0219/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C2-LAYER | [B14](../../../functional_block_connector_usb/example/example_0322/README.md) |
| [Discharge](../../../../navigation/functional_block/power_supply/discharge/README.md) | 2 × 1k | [B15](../../../functional_block_power_supply_discharge/example/example_0002/README.md), [B16](../../../functional_block_power_supply_discharge/example/example_0003/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 4 × 24V | [B17](../../../functional_block_protection_transient_suppression/example/example_0081/README.md), [B18](../../../functional_block_protection_transient_suppression/example/example_0082/README.md), [B19](../../../functional_block_protection_transient_suppression/example/example_0083/README.md), [B20](../../../functional_block_protection_transient_suppression/example/example_0084/README.md) |
<!-- pattern-examples:end -->

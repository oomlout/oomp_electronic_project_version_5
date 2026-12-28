<!-- pattern-examples:start -->
# ESP32 Lo Ra 1 Channel Gateway · example_0001

[board_pattern_radio_gateway_lora](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9)

[<img src="../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7c83a9 modules">](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/README.md#inside-the-board)

Source · sparkfun · 7c83a9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Boot](../../../../navigation/functional_block/programming/boot/README.md) | Q1 · MBT3904DW1T1 | [B1](../../../functional_block_programming_boot/example/example_0026/README.md) |
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J6 · QWIIC | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0110/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · BLUE | [B3](../../../functional_block_indicator_activity/example/example_0652/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0311/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R6 · 2.2k | [B5](../../../functional_block_communication_i2c_pullups/example/example_0225/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/esp32/README.md) | U2 · ESP-WROOM-32NARROW | [B6](../../../functional_block_controller_module_esp32/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · 3.3V<br>Output bypass C4 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0107/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C1 · 1.0uF | [B8](../../../functional_block_analog_capacitor/example/example_1248/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/rfm95w/README.md) | U4 · RFM95W | [B9](../../../functional_block_communication_radio_rfm95w/example/example_0001/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U3 · CH340C | [B10](../../../functional_block_communication_usb_uart_ch340/example/example_0023/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP1 · Ant Sel | [B11](../../../functional_block_configuration_strap/example/example_0773/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | J2 · U.FL | [B12](../../../functional_block_connector_antenna/example/example_0016/README.md) |
| [Radio antenna feed header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | J3 · 1 pads | [B13](../../../functional_block_connector_header/example/example_2171/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J4 · 8 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_2172/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB | [B15](../../../functional_block_connector_usb/example/example_0283/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF + 1 more | [B16](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_1321/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_1020/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_1173/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R4 · 10k | [B20](../../../functional_block_programming_reset_bias/example/example_0124/README.md) |
<!-- pattern-examples:end -->

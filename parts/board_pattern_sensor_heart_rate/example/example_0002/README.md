<!-- pattern-examples:start -->
# Spark Fun Polar Heart Rate · example_0002

[board_pattern_sensor_heart_rate](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183)

[<img src="../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4ed183 modules">](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/README.md#inside-the-board)

Source · sparkfun · 4ed183 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Heart rate sensor](../../../../navigation/functional_block/sensor/heart_rate/rmcm01/README.md) | U1 · RMCM01 | [B1](../../../functional_block_sensor_heart_rate_rmcm01/example/example_0001/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Q1 · 32kHz | [B2](../../../functional_block_clock_crystal/example/example_0105/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/pic16f913/README.md) | U2 · PIC16F913<br>Local bypass C8 | [B3](../../../functional_block_controller_microcontroller_pic16f913/example/example_0001/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft232/README.md) | U3 · FT232RL-BASICSSOP<br>Local bypass C11 · Local bypass C14 | [B4](../../../functional_block_communication_usb_uart_ft232/example/example_0008/README.md) |
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | SJ2 · SOLDERJUMPERNO | [B5](../../../functional_block_configuration_mode/example/example_0050/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ8 · SOLDERJUMPERNO | [B6](../../../functional_block_configuration_strap/example/example_0655/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × Green · Red | [B7](../../../functional_block_indicator_activity/example/example_0529/README.md), [B8](../../../functional_block_indicator_activity/example/example_0530/README.md), [B9](../../../functional_block_indicator_activity/example/example_0531/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 · 4 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_1820/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP3 · 9 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_1821/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) | U10 · 6 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_1822/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · USBSMD | [B13](../../../functional_block_connector_usb/example/example_0250/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B14](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0957/README.md) |
| [Discharge](../../../../navigation/functional_block/power_supply/discharge/README.md) | R9 · 330 | [B16](../../../functional_block_power_supply_discharge/example/example_0001/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA-PTC | [B17](../../../functional_block_protection_overcurrent/example/example_0036/README.md) |
<!-- pattern-examples:end -->

<!-- pattern-examples:start -->
# Adafruit Metro ESP32 S3 · example_0034

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd4e92)

[<img src="../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/oomp_normalized/presentation/module_square.svg" width="540" alt="cd4e92 modules">](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/README.md#inside-the-board)

Source · adafruit · cd4e92 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C8 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0030/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_0240/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0172/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | ON0 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0117/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0287/README.md), [B5](../../../functional_block_indicator_activity/example/example_0288/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 10K | [B6](../../../functional_block_communication_i2c_pullups/example/example_0072/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U5 · ESP32-S3-WROOM | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0028/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · NCP1117ST50T3G<br>Input bypass C12 · Output bypass C3 | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0019/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U4 · AP2112(3.3V)<br>Output bypass C13 · Output bypass C4 · Output bypass C5 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0041/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1uF · 10uF | [B10](../../../functional_block_analog_capacitor/example/example_0473/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0390/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0391/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × MBR540 | [B13](../../../functional_block_analog_diode/example/example_0224/README.md), [B14](../../../functional_block_analog_diode/example/example_0225/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 100K · 2 × 5.1K + 1 more | [B15](../../../functional_block_analog_rail_bias/example/example_0581/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0582/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0583/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0486/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0584/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0585/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R12 · 100K | [B21](../../../functional_block_analog_resistor/example/example_0251/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2 × DMG3415U-7 | [B22](../../../functional_block_analog_transistor/example/example_0060/README.md), [B23](../../../functional_block_analog_transistor/example/example_0075/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | X3 · MAX17048/T | [B24](../../../functional_block_battery_fuel_gauge/example/example_0008/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B25](../../../functional_block_configuration_strap/example/example_0334/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 8 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1040/README.md), [B27](../../../functional_block_connector_header/example/example_1041/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | POWER0 · 8 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_1042/README.md) |
| [JTAG header](../../../../navigation/functional_block/connector/jtag/header/1_27_mm/dual_row/README.md) | X2 · 2 × 5 · 1.27 mm | [B29](../../../functional_block_connector_header/example/example_1043/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | ICSP0 · 2 × 3 · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_0853/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_0855/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B32](../../../functional_block_connector_jst/example/example_0068/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | X5 · 2.1mm | [B33](../../../functional_block_connector_power_barrel/example/example_0005/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X4 · USB C | [B34](../../../functional_block_connector_usb/example/example_0149/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_3535FULL | [B35](../../../functional_block_indicator_status/example/example_0330/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | RA_TACT · RKB2 + 1 more | [B36](../../../functional_block_input_switch/example/example_0343/README.md), [B37](../../../functional_block_input_switch/example/example_0344/README.md), [B38](../../../functional_block_input_switch/example/example_0285/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X6 · MicroSD | [B39](../../../functional_block_memory_removable/example/example_0045/README.md) |
| [Bulk](../../../../navigation/functional_block/power_supply/bulk/README.md) | 2 × 47uF/25V | [B40](../../../functional_block_power_supply_bulk/example/example_0006/README.md), [B41](../../../functional_block_power_supply_bulk/example/example_0007/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B42](../../../functional_block_power_supply_bypass/example/example_0049/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0239/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 10uF · 0.1uF | [B43](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B50](../../../functional_block_programming_reset_bias/example/example_0048/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | F2 · 500mA | [B51](../../../functional_block_protection_fuse/example/example_0015/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MMNO | [B52](../../../functional_block_test_contact/example/example_0292/README.md) |
<!-- pattern-examples:end -->

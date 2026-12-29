<!-- pattern-examples:start -->
# Adafruit Metro ESP32 S2 · example_0027

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa550e)

[<img src="../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/oomp_normalized/presentation/module_square.svg" width="540" alt="aa550e modules">](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/README.md#inside-the-board)

Source · adafruit · aa550e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s2_pcb_adafruit_metro_esp32_s2_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C8 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0023/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_0578/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0135/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0210/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | ON0 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0089/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B5](../../../functional_block_indicator_activity/example/example_0242/README.md), [B6](../../../functional_block_indicator_activity/example/example_0243/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U3 · ESP32-S2-WROVER | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0022/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · NCP1117ST50T3G<br>Input bypass C12 · Output bypass C3 | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0019/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U4 · AP2112(3.3V)<br>Output bypass C13 · Output bypass C4 · Output bypass C5 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0032/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1uF · 10µF | [B10](../../../functional_block_analog_capacitor/example/example_0389/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0390/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0391/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × MBR540 | [B13](../../../functional_block_analog_diode/example/example_0224/README.md), [B14](../../../functional_block_analog_diode/example/example_0225/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100K · 2 × 5.1K + 2 more | [B15](../../../functional_block_analog_rail_bias/example/example_0483/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0484/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0485/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0486/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0487/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0488/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R12 · 100K | [B21](../../../functional_block_analog_resistor/example/example_0251/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2 × DMG3415U-7 | [B22](../../../functional_block_analog_transistor/example/example_0060/README.md), [B23](../../../functional_block_analog_transistor/example/example_0061/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | IC2 · LC709203F | [B24](../../../functional_block_battery_fuel_gauge/example/example_0006/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B25](../../../functional_block_configuration_strap/example/example_0275/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 8 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_0850/README.md), [B27](../../../functional_block_connector_header/example/example_0851/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | POWER0 · 8 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_0852/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | ICSP0 · 2 × 3 · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_0853/README.md) |
| [JTAG header](../../../../navigation/functional_block/connector/jtag/header/1_27_mm/dual_row/README.md) | X2 · 2 × 5 · 1.27 mm | [B30](../../../functional_block_connector_header/example/example_0854/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_0855/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B32](../../../functional_block_connector_jst/example/example_0053/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | X5 · 2.1mm | [B33](../../../functional_block_connector_power_barrel/example/example_0005/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X4 · USB C | [B34](../../../functional_block_connector_usb/example/example_0121/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B3535 | [B35](../../../functional_block_indicator_status/example/example_0175/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × RA_TACT · SPDT R/A | [B36](../../../functional_block_input_switch/example/example_0283/README.md), [B37](../../../functional_block_input_switch/example/example_0284/README.md), [B38](../../../functional_block_input_switch/example/example_0285/README.md) |
| [Bulk](../../../../navigation/functional_block/power_supply/bulk/README.md) | 47uF+/6.3V+ · 47uF/25V | [B39](../../../functional_block_power_supply_bulk/example/example_0005/README.md), [B40](../../../functional_block_power_supply_bulk/example/example_0006/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B41](../../../functional_block_power_supply_bypass/example/example_0049/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0239/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 10µF · 0.1uF | [B42](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0265/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0265/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0265/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_0265/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | F2 · 500mA | [B49](../../../functional_block_protection_fuse/example/example_0009/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MMNO | [B50](../../../functional_block_test_contact/example/example_0292/README.md) |
<!-- pattern-examples:end -->

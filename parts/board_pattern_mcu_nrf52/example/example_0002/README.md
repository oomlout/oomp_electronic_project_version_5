<!-- pattern-examples:start -->
# nrf52840 breakout mdbt50q · example_0002

[board_pattern_mcu_nrf52](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=788d4a)

[<img src="../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/oomp_normalized/presentation/module_square.svg" width="540" alt="788d4a modules">](../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/README.md#inside-the-board)

Source · sparkfun · 788d4a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B1](../../../functional_block_clock_crystal/example/example_0128/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U2 · MCP73831<br>Local bypass C6 (inferred) | [B2](../../../functional_block_battery_charger_mcp73831/example/example_0053/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_0972/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B3](../../../functional_block_programming_reset/example/example_0160/README.md) |
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | D3 · 1A/23V/620mV | [B4](../../../functional_block_power_supply_diode_or/example/example_0031/README.md) |
| [Boot](../../../../navigation/functional_block/programming/boot/README.md) | S3 · BOOTLOAD | [B5](../../../functional_block_programming_boot/example/example_0024/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R8 · 2.2k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0218/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B7](../../../functional_block_indicator_activity/example/example_0637/README.md), [B9](../../../functional_block_indicator_activity/example/example_0638/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D6 · RED | [B8](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/mdbt50q/README.md) | U1 · MDBT50Q<br>Local bypass C1 (inferred) · Local bypass C2 (inferred) · Local bypass C4 (inferred) | [B10](../../../functional_block_controller_module_mdbt50q/example/example_0001/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1020/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1020/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C8 · Output bypass C9 | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0104/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × DNP | [B12](../../../functional_block_analog_capacitor/example/example_1225/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1226/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/series_resistor/README.md) | 2 × 27 | [B14](../../../functional_block_communication_usb_series_resistor/example/example_0023/README.md), [B15](../../../functional_block_communication_usb_series_resistor/example/example_0024/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 · 2 pads · 2 mm | [B16](../../../functional_block_connector_battery/example/example_0063/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J12 · 2 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_2144/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 7 pads · 2.54 mm + 1 more | [B18](../../../functional_block_connector_header/example/example_2145/README.md), [B21](../../../functional_block_connector_header/example/example_2148/README.md), [B22](../../../functional_block_connector_header/example/example_2149/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 7 pads · 2.54 mm + 1 more | [B19](../../../functional_block_connector_header/example/example_2146/README.md), [B20](../../../functional_block_connector_header/example/example_2147/README.md), [B23](../../../functional_block_connector_header/example/example_2150/README.md) |
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J3 · QWIIC_CONNECTORJS-1MM | [B24](../../../functional_block_connector_i2c_qwiic/example/example_0106/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J6 · USB_MICRO-B_HALF_PTH_MILL | [B25](../../../functional_block_connector_usb/example/example_0279/README.md) |
| [V_USB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 4.7uF | [B29](../../../functional_block_power_supply_bypass/example/example_0973/README.md) |
| [Input switch](../../../../navigation/functional_block/power_supply/input_switch/README.md) | S2 · SWITCH-SPDT-SMD-RIGHT-ANGLE | [B31](../../../functional_block_power_supply_input_switch/example/example_0031/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | CONN_021X02_NO_SILK · CORTEX_DEBUG_PTH | [B32](../../../functional_block_programming_debug_port/example/example_0032/README.md), [B33](../../../functional_block_programming_debug_port/example/example_0033/README.md) |
<!-- pattern-examples:end -->

<!-- pattern-examples:start -->
# L86-M33 GNSS · example_0041

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f7d9d3)

[<img src="../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f7d9d3 modules">](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/README.md#inside-the-board)

Source · soldered_electronics · f7d9d3 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Uart](../../../../navigation/functional_block/level_translation/mosfet/uart/README.md) | U1 · NMOS-DUAL | [B1](../../../functional_block_level_translation_mosfet_uart/example/example_0001/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | Q1 · NPN-SOT-23-3 | [B2](../../../functional_block_programming_reset/example/example_0104/README.md) |
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | K2 · CR1220_HOLDER | [B3](../../../functional_block_power_supply_diode_or/example/example_0026/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D4 · blue | [B4](../../../functional_block_indicator_activity/example/example_0355/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · purple | [B5](../../../functional_block_indicator_status_power/example/example_0149/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · SE5218<br>Output bypass C4 | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0037/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C3 · 2u2 | [B7](../../../functional_block_analog_capacitor/example/example_0713/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10k | [B8](../../../functional_block_analog_rail_bias/example/example_0772/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R1 · 5k1 | [B9](../../../functional_block_analog_resistor/example/example_0422/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/l86/README.md) | U2 · L86-M33<br>Local bypass C1 (inferred) | [B10](../../../functional_block_communication_gnss_l86/example/example_0002/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0887/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SMD-JUMPER-CONNECTED_TRACE_SLODERMASK · SMD_JUMPER | [B11](../../../functional_block_configuration_strap/example/example_0417/README.md), [B12](../../../functional_block_configuration_strap/example/example_0414/README.md) |
| [Coaxial](../../../../navigation/functional_block/connector/coaxial/README.md) | K1 · IPX connector with SMA | [B13](../../../functional_block_connector_coaxial/example/example_0008/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | K3 · 8 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_1318/README.md) |
| [3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 10u | [B16](../../../functional_block_power_supply_bypass/example/example_0888/README.md) |
<!-- pattern-examples:end -->

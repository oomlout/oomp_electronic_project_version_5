<!-- pattern-examples:start -->
# Variable Load · example_0001

[board_pattern_power_electronic_load](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_variable_load_variable_load_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c92542)

[<img src="../../../oomp_project_github_sparkfun_variable_load_variable_load_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c92542 modules">](../../../oomp_project_github_sparkfun_variable_load_variable_load_current/README.md#inside-the-board)

Source · sparkfun · c92542 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_variable_load_variable_load_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Current sink](../../../../navigation/functional_block/drive/current_sink/README.md) | Q1 · 60V/32A/35mΩ | [B1](../../../functional_block_drive_current_sink/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · GREEN | [B2](../../../functional_block_indicator_activity/example/example_0854/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/psoc/README.md) | U1 · CY8C5868LTI-LP039<br>Local bypass C10 (inferred) · Local bypass C2 · Local bypass C3 · Local bypass C4 · Local bypass C6 · Local bypass C8 · Local bypass C9 (inferred) | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_1337/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1336/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C14 · Output bypass C13 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0138/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1.0uF · 2.2nF | [B5](../../../functional_block_analog_capacitor/example/example_1577/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1578/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1579/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 1k · 4.7k | [B8](../../../functional_block_analog_rail_bias/example/example_1871/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1873/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1872/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 560 · 2 × 22 + 3 more | [B11](../../../functional_block_analog_resistor/example/example_1167/README.md), [B12](../../../functional_block_analog_resistor/example/example_1168/README.md), [B13](../../../functional_block_analog_resistor/example/example_1169/README.md), [B14](../../../functional_block_analog_resistor/example/example_1170/README.md), [B15](../../../functional_block_analog_resistor/example/example_1171/README.md), [B16](../../../functional_block_analog_resistor/example/example_1172/README.md), [B17](../../../functional_block_analog_resistor/example/example_1173/README.md), [B18](../../../functional_block_analog_resistor/example/example_1174/README.md), [B19](../../../functional_block_analog_resistor/example/example_1175/README.md), [B20](../../../functional_block_analog_resistor/example/example_1176/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP1 · JUMPER-SMT_2_NC_TRACE_NO-SILK | [B21](../../../functional_block_configuration_strap/example/example_0972/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J6 · 2 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_2675/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J7 · 4 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_2676/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J2 · 16 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_2677/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | J5 · 5 pads · 2.54 mm | [B25](../../../functional_block_connector_header_swd/example/example_0041/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | J4 · CONN_023.5MM_LOCK | [B26](../../../functional_block_connector_terminal/example/example_0233/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J3 · AMP FCI 10103594-0001LF | [B27](../../../functional_block_connector_usb/example/example_0350/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 0.1uF | [B28](../../../functional_block_power_supply_bypass/example/example_1336/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V/0.5A | [B31](../../../functional_block_protection_overcurrent/example/example_0072/README.md) |
<!-- pattern-examples:end -->

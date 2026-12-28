<!-- pattern-examples:start -->
# Big Easy Driver · example_0005

[board_pattern_driver_stepper](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5)

[<img src="../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6aaae5 modules">](../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/README.md#inside-the-board)

Source · sparkfun · 6aaae5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | IC2 · LM317L | [B1](../../../functional_block_power_supply_linear_regulator/example/example_0079/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | PWR_LED0 · YELLOW | [B2](../../../functional_block_indicator_status_power/example/example_0245/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/a4988/README.md) | IC1 · A4988ALT1 | [B3](../../../functional_block_drive_motor_a4988/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × .1uf · .1uF + 1 more | [B4](../../../functional_block_analog_capacitor/example/example_1181/README.md), [B5](../../../functional_block_analog_capacitor/example/example_1182/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1182/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1183/README.md) |
| [Current sense](../../../../navigation/functional_block/analog/current_sense/README.md) | 2 × .11 | [B8](../../../functional_block_analog_current_sense/example/example_0013/README.md), [B9](../../../functional_block_analog_current_sense/example/example_0014/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 8 × 20K · 8.2K | [B10](../../../functional_block_analog_rail_bias/example/example_1383/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1384/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1385/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1386/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1387/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1388/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1389/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1390/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1391/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K | [B19](../../../functional_block_analog_resistor/example/example_0825/README.md), [B20](../../../functional_block_analog_resistor/example/example_0826/README.md) |
| [Trimmer](../../../../navigation/functional_block/analog/trimmer/README.md) | R16 · 10K | [B21](../../../functional_block_analog_trimmer/example/example_0007/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | 3 × PAD | [B22](../../../functional_block_connector_contact/example/example_0250/README.md), [B23](../../../functional_block_connector_contact/example/example_0251/README.md), [B24](../../../functional_block_connector_contact/example/example_0252/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP1 · 2 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_2025/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 4 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_2026/README.md), [B27](../../../functional_block_connector_header/example/example_2027/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP14 · 4 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_2028/README.md) |
| [Winding outputs header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP3 · 4 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_2029/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 3 × M04SCREW_LOCK · 2 × M023.5MM_LOCK | [B30](../../../functional_block_connector_terminal/example/example_0202/README.md), [B31](../../../functional_block_connector_terminal/example/example_0203/README.md), [B32](../../../functional_block_connector_terminal/example/example_0204/README.md), [B33](../../../functional_block_connector_terminal/example/example_0205/README.md), [B34](../../../functional_block_connector_terminal/example/example_0206/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | .1uf · 1uF | [B35](../../../functional_block_power_supply_bypass/example/example_1130/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0958/README.md) |
| [Charge pump](../../../../navigation/functional_block/power_supply/charge_pump/README.md) | C11 · .1uf | [B37](../../../functional_block_power_supply_charge_pump/example/example_0020/README.md) |
| [Flying capacitor](../../../../navigation/functional_block/power_supply/flying_capacitor/README.md) | C6 · .1uf | [B38](../../../functional_block_power_supply_flying_capacitor/example/example_0006/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R5 · 20K | [B39](../../../functional_block_programming_reset_bias/example/example_0118/README.md) |
| [Series diode](../../../../navigation/functional_block/protection/series_diode/README.md) | D1 · B340A-13-F | [B40](../../../functional_block_protection_series_diode/example/example_0007/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TPPAD1-13 | [B41](../../../functional_block_test_contact/example/example_0754/README.md) |
<!-- pattern-examples:end -->

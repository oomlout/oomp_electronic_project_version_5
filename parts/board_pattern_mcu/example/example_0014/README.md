<!-- pattern-examples:start -->
# Adafruit WICED Wi Fi Feather · example_0014

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761f00)

[<img src="../../../oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/oomp_normalized/presentation/module_square.svg" width="540" alt="761f00 modules">](../../../oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/README.md#inside-the-board)

Source · adafruit · 761f00 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Voltage sense](../../../../navigation/functional_block/battery/voltage_sense/README.md) | R3 · 100k | [B1](../../../functional_block_battery_voltage_sense/example/example_0004/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U4 · S25FL216K | [B2](../../../functional_block_memory_flash/example/example_0021/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C3 (inferred) | [B3](../../../functional_block_battery_charger_mcp73831/example/example_0013/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0578/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0160/README.md), [B5](../../../functional_block_indicator_activity/example/example_0161/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/wiced/README.md) | U1 · USI_WM-N-BM-09 | [B6](../../../functional_block_controller_module_wiced/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112(3.3V)<br>Output bypass C5 · Output bypass C7 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0022/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBR120 | [B8](../../../functional_block_analog_diode/example/example_0206/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R4 · 100K | [B9](../../../functional_block_analog_rail_bias/example/example_0327/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | X2 · 2500AT44M0400 | [B10](../../../functional_block_connector_antenna/example/example_0006/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B11](../../../functional_block_connector_battery/example/example_0013/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | JP3 · 12 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0578/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0579/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/README.md) | JP2 · 1 pads | [B14](../../../functional_block_connector_header/example/example_0580/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · 20329 | [B15](../../../functional_block_connector_usb/example/example_0028/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10µF · 0.1uF | [B16](../../../functional_block_power_supply_bypass/example/example_0471/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0352/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0352/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10µF | [B20](../../../functional_block_power_supply_bypass/example/example_0579/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · SWITCH_TACT_SMT4.6X2.8 | [B21](../../../functional_block_programming_reset/example/example_0047/README.md) |
<!-- pattern-examples:end -->

<!-- pattern-examples:start -->
# Adafruit CAN Bus BFF · example_0003

[board_pattern_interface_can](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458)

[<img src="../../../oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d66458 modules">](../../../oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/README.md#inside-the-board)

Source · adafruit · d66458 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y2 · 16MHz 12pF | [B1](../../../functional_block_clock_crystal_network/example/example_0009/README.md) |
| [Can](../../../../navigation/functional_block/communication/can/termination/README.md) | R14 · 120 | [B2](../../../functional_block_communication_can_termination/example/example_0003/README.md) |
| [Can](../../../../navigation/functional_block/protection/can/README.md) | D1 · PESD1CAN_SOT23R | [B3](../../../functional_block_protection_can/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B4](../../../functional_block_analog_rail_bias/example/example_0594/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_0595/README.md) |
| [Can](../../../../navigation/functional_block/communication/can/mcp25625/README.md) | IC4 · MCP25625 | [B6](../../../functional_block_communication_can_mcp25625/example/example_0001/README.md) |
| [Signal link](../../../../navigation/functional_block/configuration/signal_link/README.md) | 2 × SOLDERJUMPER | [B7](../../../functional_block_configuration_signal_link/example/example_0019/README.md), [B8](../../../functional_block_configuration_signal_link/example/example_0020/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SOLDERJUMPER · SOLDERJUMPER_CLOSED | [B9](../../../functional_block_configuration_strap/example/example_0343/README.md), [B10](../../../functional_block_configuration_strap/example/example_0344/README.md) |
| [Data only · JST PH](../../../../navigation/functional_block/connector/data/jst/ph/2_mm/README.md) | NEO0 · 3 pads · 2 mm | [B11](../../../functional_block_connector_can/example/example_0003/README.md) |
| [Header](../../../../navigation/functional_block/connector/header/README.md) | 2 × HEADER-1X7_CASTEL | [B12](../../../functional_block_connector_header/example/example_1083/README.md), [B13](../../../functional_block_connector_header/example/example_1084/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10uF · 1uF | [B14](../../../functional_block_power_supply_bypass/example/example_0769/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0003/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R17 · 10K | [B16](../../../functional_block_programming_reset_bias/example/example_0068/README.md) |
<!-- pattern-examples:end -->

<!-- pattern-examples:start -->
# Adafruit MCP23017 GPIO Expander · example_0006

[board_pattern_interface_io_expander](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mcp23017_pcb_adafruit_mcp23017_gpio_expander_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aef311)

[<img src="../../../oomp_project_github_adafruit_adafruit_mcp23017_pcb_adafruit_mcp23017_gpio_expander_current/oomp_normalized/presentation/module_square.svg" width="540" alt="aef311 modules">](../../../oomp_project_github_adafruit_adafruit_mcp23017_pcb_adafruit_mcp23017_gpio_expander_current/README.md#inside-the-board)

Source · adafruit · aef311 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mcp23017_pcb_adafruit_mcp23017_gpio_expander_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0140/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0219/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0220/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0097/README.md) |
| [Io expander](../../../../navigation/functional_block/communication/io_expander/mcp23017/README.md) | IC1 · MCP23017ML<br>Local bypass C1 (inferred) | [B5](../../../functional_block_communication_io_expander_mcp23017/example/example_0004/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0679/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B6](../../../functional_block_configuration_address/example/example_0115/README.md), [B7](../../../functional_block_configuration_address/example/example_0116/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | ADDR2 · SOLDERJUMPER | [B8](../../../functional_block_configuration_strap/example/example_0299/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 5 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0894/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0151/README.md), [B11](../../../functional_block_connector_header/example/example_0152/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0154/README.md), [B13](../../../functional_block_connector_header/example/example_0154/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF | [B15](../../../functional_block_power_supply_bypass/example/example_0680/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
<!-- pattern-examples:end -->

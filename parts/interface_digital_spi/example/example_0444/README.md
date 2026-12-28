<!-- atlas-category:start -->
# SPI · Spark Fun CAN Bus Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0444 · fbb75d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_can_bus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | ARDUINO_R3_SHIELD | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B15](../../../functional_block_connector_arduino/example/example_0061/README.md) |
| U4 | MCP2515 | 13 → SCK, 14 → MOSI, 15 → MISO | Signal names on the same device | [B8](../../../functional_block_communication_can_bus_mcp2515/example/example_0002/README.md) |
| U6 | HEX_CONVERTER | 5 → MOSI, 7 → SCK | Signal names on the same device | [B3](../../../functional_block_memory_removable/example/example_0111/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun CAN Bus Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->

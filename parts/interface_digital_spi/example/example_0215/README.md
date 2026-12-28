<!-- atlas-category:start -->
# SPI · Adafruit CAN Bus Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0215 · 772258

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_shield_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8008 × 22.8608 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | MCP2515/SO | 13 → SCK, 14 → MOSI, 15 → MISO | Signal names on the same device | [B8](../../../functional_block_communication_can_bus_mcp2515/example/example_0001/README.md) |
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0595/README.md) |
| MS1 | FEATHERWING_NODIM | 11 → SCK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B14](../../../functional_block_connector_feather/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit CAN Bus Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->

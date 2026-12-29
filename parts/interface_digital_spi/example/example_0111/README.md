<!-- atlas-category:start -->
# SPI · Adafruit Pi Cowbell CAN Bus

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0111 · 411239

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.07 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CB1 | PICOWBELL_THM | 21 → MISO, 24 → SCK, 25 → MOSI | Signal names on the same connector | [B17](../../../functional_block_connector_pico/example/example_0002/README.md) |
| IC2 | MCP2515/ST | 14 → SCK, 16 → MOSI, 17 → MISO | Signal names on the same device | [B7](../../../functional_block_communication_can_mcp2515/example/example_0001/README.md) |
| JP2 | HEADER-1X20_70MIL | 16 → MOSI, 17 → SCK, 20 → MISO | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_0370/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Pi Cowbell CAN Bus](summary.svg)](summary.svg)
<!-- atlas-category:end -->

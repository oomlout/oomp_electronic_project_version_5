<!-- atlas-category:start -->
# SPI · Adafruit RP2040 CAN Bus Feather

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0005 · 02a790

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | RP2040_QFN56 | 11 → MISO, 17 → SCK, 18 → MOSI, 52 → QSPI_SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0001/README.md) |
| IC4 | MCP25625 | 26 → SCK, 27 → MOSI, 28 → MISO | Signal names on the same device | [B33](../../../functional_block_communication_can_controller/example/example_0001/README.md) |
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B36](../../../functional_block_connector_header/example/example_1257/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit RP2040 CAN Bus Feather](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# SPI · WiFly Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0268 · 9b7230

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ARDUINO_SHIELD | D11 → MOSI, D12 → MISO, D13 → SCLK | Signal names on the same connector | [B17](../../../functional_block_connector_arduino/example/example_0051/README.md) |
| U3 | SC16IS750 | 7 → MOSI, 8 → MISO, 9 → SCLK | Signal names on the same device | [B12](../../../functional_block_communication_uart_sc16is750/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on WiFly Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->

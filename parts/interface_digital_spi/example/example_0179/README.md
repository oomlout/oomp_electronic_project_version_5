<!-- atlas-category:start -->
# SPI · Pi Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0179 · 63581b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/README.md) · [Board pattern](../../../board_pattern_adapter/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 93.98 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | RASPBERRYPI-GPIOPTH | 19 → PI_MOSI, 21 → PI_MISO, 23 → PI_SCLK | Signal names on the same connector | [B14](../../../functional_block_connector_host_raspberry_pi/example/example_0025/README.md) |
| U7 | TXB0108 | 14 → PI_MOSI, 17 → PI_MISO, 18 → PI_SCLK | Signal names on the same device | [B18](../../../functional_block_level_translation_integrated_txb0108/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Pi Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->

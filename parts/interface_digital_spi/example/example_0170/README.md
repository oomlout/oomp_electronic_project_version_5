<!-- atlas-category:start -->
# SPI · cryptocape

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0170 · 5ced6c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/README.md) · [Board pattern](../../../board_pattern_shield_security/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 86.36 × 54.61 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B25](../../../functional_block_connector_header_isp/example/example_0008/README.md) |
| U2 | ATMEGA328P | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on cryptocape](summary.svg)](summary.svg)
<!-- atlas-category:end -->

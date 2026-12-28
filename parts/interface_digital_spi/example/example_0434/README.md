<!-- atlas-category:start -->
# SPI · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0434 · f86e88

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | CONN_10SMD_COMBO-FEMALE | 5A → SPI_SCK, 5B → SPI_SCK, 6A → SPI_MISO, 6B → SPI_MISO, 7A → SPI_MOSI, 7B → SPI_MOSI | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0194/README.md) |
| U4 | FE310 | 28 → SPI_MOSI, 29 → SPI_MISO, 31 → SPI_SCK, 48 → QSPI_SCK | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_fe310/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Red Five](summary.svg)](summary.svg)
<!-- atlas-category:end -->

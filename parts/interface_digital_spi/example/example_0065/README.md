<!-- atlas-category:start -->
# SPI · RP2040 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0065 · 27c9b5

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J6 | microSD | SCLK → SPI_SCK1/SDIO_CLK, DI/CMD → SPI_COPI1/SDIO_CMD, DO/DAT0 → SPI_CIPO1/SDIO_DAT0 | Signal names on the same connector | [B38](../../../functional_block_memory_removable/example/example_0064/README.md) |
| J7 | CONN_161X16_NO_SILK | 11 → SPI0_SCK, 12 → SPI0_COPI, 13 → SPI0_CIPO | Signal names on the same connector | [B29](../../../functional_block_connector_header/example/example_2461/README.md) |
| U5 | RP2040 | 4 → SPI0_SCK, 5 → SPI0_COPI, 6 → SPI0_CIPO, 15 → SPI_CIPO1/SDIO_DAT0, 17 → SPI_SCK1/SDIO_CLK, 18 → SPI_COPI1/SDIO_CMD | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on RP2040 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->

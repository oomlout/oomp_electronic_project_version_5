<!-- atlas-category:start -->
# SPI · Spark Fun Pro Micro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0424 · f3ec36

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_12CASTLE | 9 → 22/SPI_SCK, 10 → 20/SPI_CIPO, 11 → 23/SPI_COPI, 9B → 22/SPI_SCK, 10B → 20/SPI_CIPO, 11B → 23/SPI_COPI | Signal names on the same connector | [B19](../../../functional_block_connector_castellated/example/example_0036/README.md) |
| U2 | RP2040 | 31 → 20/SPI_CIPO, 34 → 22/SPI_SCK, 35 → 23/SPI_COPI | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Pro Micro RP2040](summary.svg)](summary.svg)
<!-- atlas-category:end -->

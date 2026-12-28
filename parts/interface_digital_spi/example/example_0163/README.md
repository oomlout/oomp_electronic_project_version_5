<!-- atlas-category:start -->
# SPI · Micro Mod Weather Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0163 · 58bfda

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 67.31 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | microSD | SCLK → SPI_SCK, DI/CMD → SPI_COPI, DO/DAT0 → SPI_CIPO | Signal names on the same connector | [B55](../../../functional_block_memory_removable/example/example_0075/README.md) |
| J15 | MICROMOD-2222-C | 57 → SPI_SCK, 59 → SPI_COPI, 61 → SPI_CIPO | Signal names on the same connector | [B52](../../../functional_block_connector_socket_micromod/example/example_0005/README.md) |
| J5 | CONN_05NO_SILK | 1 → SPI_SCK, 2 → SPI_COPI, 3 → SPI_CIPO | Signal names on the same connector | [B48](../../../functional_block_connector_header/example/example_1899/README.md) |
| U3 | AS3935 | 11 → SPI_SCK, 12 → SPI_CIPO, 13 → SPI_COPI | Signal names on the same device | [B7](../../../functional_block_sensor_environmental_as3935/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Micro Mod Weather Carrier](summary.svg)](summary.svg)
<!-- atlas-category:end -->

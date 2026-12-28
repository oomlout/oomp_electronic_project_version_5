<!-- atlas-category:start -->
# SPI · Red VThing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0291 · a80b4f

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | CONN_161X16_SM_SQ_NOSILK | 4 → SPI_MISO, 5 → SPI_MOSI, 6 → SPI_SCK | Signal names on the same connector | [B30](../../../functional_block_connector_header/example/example_2478/README.md) |
| U6 | FE310 | 28 → SPI_MOSI, 29 → SPI_MISO, 31 → SPI_SCK, 48 → QSPI_SCK | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_fe310/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Red VThing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->

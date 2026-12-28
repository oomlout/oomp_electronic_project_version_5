<!-- atlas-category:start -->
# SPI · Spark Fun GPS RTK Surveyor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0253 · 8f7450

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.199 × 110.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J16 | microSD | SCLK → ESP_18/SD_SCK, DI/CMD → ESP_23/SD_COPI, DO/DAT0 → ESP_19/SD_CIPO | Signal names on the same connector | [B65](../../../functional_block_memory_removable/example/example_0086/README.md) |
| U1 | ESP-WROOM-3232D-NARROW | 30 → ESP_18/SD_SCK, 31 → ESP_19/SD_CIPO, 37 → ESP_23/SD_COPI | Signal names on the same device | [B15](../../../functional_block_controller_microcontroller_esp32/example/example_0048/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun GPS RTK Surveyor](summary.svg)](summary.svg)
<!-- atlas-category:end -->

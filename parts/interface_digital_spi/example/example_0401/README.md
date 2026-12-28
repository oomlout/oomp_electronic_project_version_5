<!-- atlas-category:start -->
# SPI · Spark Fun RTK Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0401 · e8310f

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.199 × 110.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J19 | MICROSD | 3 → ESP_23/COPI, 5 → ESP_18/SCK, 7 → ESP_19/CIPO | Signal names on the same connector | [B71](../../../functional_block_memory_removable/example/example_0102/README.md) |
| U5 | ESP-WROOM-3232D | 30 → ESP_18/SCK, 31 → ESP_19/CIPO, 37 → ESP_23/COPI | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_esp32/example/example_0055/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun RTK Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->

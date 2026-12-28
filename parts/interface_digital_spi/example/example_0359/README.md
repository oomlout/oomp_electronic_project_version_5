<!-- atlas-category:start -->
# SPI · Spark Fun Qwiic Micro SAMD21 E

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0359 · c822b8

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CONN_07NO_SILK | 4 → SCK, 5 → MISO, 6 → MOSI | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_2667/README.md) |
| U2 | W25Q32FV | 2 → FLASH_MISO, 5 → FLASH_MOSI, 6 → FLASH_SCK | Signal names on the same device | [B14](../../../functional_block_memory_flash/example/example_0060/README.md) |
| U3 | ATSAMD21E18A-U | PA05 → MISO, PA06 → MOSI, PA07 → SCK, PA16 → FLASH_MOSI, PA17 → FLASH_SCK, PA18 → FLASH_MISO | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atsamd21e18au/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Qwiic Micro SAMD21 E](summary.svg)](summary.svg)
<!-- atlas-category:end -->

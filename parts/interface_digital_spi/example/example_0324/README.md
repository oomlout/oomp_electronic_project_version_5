<!-- atlas-category:start -->
# SPI · Spark Fun AVR Programming Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0324 · b73066

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_avr_programming_adapter_spark_fun_avr_programming_adapter_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter/example/example_0041/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_avr_programming_adapter_spark_fun_avr_programming_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 16.51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SL1 | M06SIP | 1 → MOSI, 3 → SCK, 4 → MISO | Signal names on the same connector | [B1](../../../functional_block_connector_header/example/example_2558/README.md) |
| U$1 | AVR_SPI_PROG | 1 → MOSI, 7 → SCK, 9 → MISO | Signal names on the same device | [B3](../../../functional_block_programming_debug_port/example/example_0046/README.md) |
| U$2 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same device | [B2](../../../functional_block_programming_debug_port/example/example_0045/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun AVR Programming Adapter](summary.svg)](summary.svg)
<!-- atlas-category:end -->

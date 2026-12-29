<!-- atlas-category:start -->
# SPI · Spark Fun Pi AVR Programmer HAT

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0266 · 9abf7d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/README.md) · [Board pattern](../../../board_pattern_programming_isp/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 73.66 × 78.74 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | RASPBERRYPI-B+-GPIO | 19 → MOSI, 21 → MISO, 23 → SCK | Signal names on the same connector | [B23](../../../functional_block_connector_host_raspberry_pi/example/example_0026/README.md) |
| J2 | SPI | 1 → BRD_MOSI, 2 → BRD_MISO, 3 → BRD_SCK | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_2425/README.md) |
| U2 | 74LVC4066 | 1 → SCK_T, 2 → BRD_SCK, 8 → MISO_T, 9 → BRD_MISO, 10 → BRD_MOSI, 11 → MOSI_T | Signal names on the same device | [B26](../../../functional_block_level_translation_integrated_74lvc4066/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Pi AVR Programmer HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->

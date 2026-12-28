<!-- atlas-category:start -->
# SPI · Qwiic LED Stick

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0144 · 4eefaa

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 91.44 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_RA | 3 → SDA/COPI, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0082/README.md) |
| J4 | QWIIC_RA | 3 → SDA/COPI, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0082/README.md) |
| J6 | AVR_SPI_PROG_3X2TESTPOINTS | 1 → ADDR/CIPO, 3 → SCL/SCK, 4 → SDA/COPI | Signal names on the same connector | [B12](../../../functional_block_programming_isp/example/example_0012/README.md) |
| J7 | CONN_041X04_NO_SILK_NO_POP | 1 → SCL/SCK, 2 → SDA/COPI | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0082/README.md) |
| U2 | ATTINY85 | 5 → SDA/COPI, 6 → ADDR/CIPO, 7 → SCL/SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_attiny85/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Qwiic LED Stick](summary.svg)](summary.svg)
<!-- atlas-category:end -->

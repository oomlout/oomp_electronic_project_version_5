<!-- atlas-category:start -->
# I²C · Spark Fun Micro Mod Input and Display Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0936 · eaa3a9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 82.55 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222-C | 12 → SDA, 14 → SCL | Signal names on the same connector | [B19](../../../functional_block_connector_micromod/example/example_0007/README.md) |
| J4 | AVR_SPI_PROG_3X2TESTPOINTS | 3 → SCL, 4 → SDA | Signal names on the same connector | [B32](../../../functional_block_programming_test_points/example/example_0004/README.md) |
| J6 | QWIIC_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0020/README.md) |
| U2 | ATTINY84 | 7 → SDA, 9 → SCL | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_attiny84/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Micro Mod Input and Display Carrier](summary.svg)](summary.svg)
<!-- atlas-category:end -->

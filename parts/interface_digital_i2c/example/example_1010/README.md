<!-- atlas-category:start -->
# I²C · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1010 · fb2b56

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | AVR_SPI_PROG_3X2TESTPOINTS | 3 → SCL, 4 → SDA | Signal names on the same connector | [B69](../../../functional_block_programming_debug_port/example/example_0061/README.md) |
| J4 | THING_PLUS | 1 → SDA, 2 → SCL | Signal names on the same connector | [B52](../../../functional_block_connector_header_thing_plus/example/example_0013/README.md) |
| U3 | ATTINY841-ARDUINO_QFN20M1 | 1 → SCL, 16 → SDA | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_attiny841/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Dual Port Logging Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->

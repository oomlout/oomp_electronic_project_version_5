<!-- atlas-category:start -->
# I²C · Qwiic GPIO

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0762 · bb13ba

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_gpio_qwiic_gpio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 60.96 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JUMPER-SMT_3_2-NC_TRACE_SILK | 1 → SCL_PU1, 3 → SDA_PU1 | Signal names on the same device | [B4](../../../functional_block_communication_i2c_pullups/example/example_0288/README.md) |
| J2 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0153/README.md) |
| J4 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0153/README.md) |
| J9 | CONN_041X04_NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0153/README.md) |
| U3 | TCA9534 | 14 → SCL, 15 → SDA | Signal names on the same device | [B1](../../../functional_block_communication_io_expander_tca9534/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic GPIO](summary.svg)](summary.svg)
<!-- atlas-category:end -->

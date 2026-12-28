<!-- atlas-category:start -->
# I²C · GPIO Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0309 · 4b4b51

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_edison_gpio_block_gpio_block_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_gpio_block_gpio_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 71.12 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 41 → GP19_I2C_1_SCL, 43 → GP20_I2C_1_SDA, 45 → GP27_I2C_6_SCL, 47 → GP28_I2C_6_SDA | Signal names on the same connector | [B7](../../../functional_block_connector_host_edison/example/example_0002/README.md) |
| U3 | EDISON_CONNECTOR_FULLHEADER | 41 → GP19_I2C_1_SCL, 43 → GP20_I2C_1_SDA, 45 → GP27_I2C_6_SCL, 47 → GP28_I2C_6_SDA | Signal names on the same connector | [B6](../../../functional_block_connector_header_edison/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on GPIO Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · ludus Proto Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0372 · 59dd1b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/README.md) · [Board pattern](../../../board_pattern_motor_shield_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP20 | M04PTH | 3 → SDA_I2C_PORT, 4 → SCL_I2C_PORT | Signal names on the same connector | [B35](../../../functional_block_connector_header/example/example_1929/README.md) |
| JP22 | M04LOCK | 3 → SDA_I2C_PORT, 4 → SCL_I2C_PORT | Signal names on the same connector | [B33](../../../functional_block_connector_header/example/example_1927/README.md) |
| U1 | ARDUINO | SCL → SCL, SDA → SDA | Signal names on the same connector | [B12](../../../functional_block_connector_arduino/example/example_0041/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ludus Proto Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->

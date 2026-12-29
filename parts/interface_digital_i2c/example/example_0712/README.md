<!-- atlas-category:start -->
# I²C · Gator Environment

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0712 · b0e3c4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_gator_environment_gator_environment_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gator_environment_gator_environment_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | CCS811 | 9 → SDA, 10 → SCL | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_ccs811/example/example_0007/README.md) |
| U3 | BME280 | 3 → SDA, 4 → SCL | Signal names on the same device | [B3](../../../functional_block_sensor_environmental_bme280/example/example_0016/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Gator Environment](summary.svg)](summary.svg)
<!-- atlas-category:end -->

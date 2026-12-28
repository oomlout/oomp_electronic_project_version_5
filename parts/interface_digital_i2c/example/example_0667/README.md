<!-- atlas-category:start -->
# I²C · SparkFun Power Meter - ACS37800 (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0667 · a706c6

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/README.md) · [Board pattern](../../../board_pattern_power_meter_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_041X04_NO_SILK | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| J4 | QWIIC_RIGHT_ANGLE | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| U1 | ACS37800 | 11 → SCL, 12 → SDA | Signal names on the same device | [B5](../../../functional_block_sensor_current_acs37800/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Power Meter - ACS37800 (Qwiic)](summary.svg)](summary.svg)
<!-- atlas-category:end -->

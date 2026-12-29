<!-- atlas-category:start -->
# I²C · Spark Fun TMP102 Qwiic

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0697 · ae3aed

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_temperature_sensor_tmp102_qwiic_spark_fun_tmp102_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_contact/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_temperature_sensor_tmp102_qwiic_spark_fun_tmp102_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0142/README.md) |
| J2 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0142/README.md) |
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0142/README.md) |
| JP2 | JUMPER-SMT_3_NO_NO-SILK | 1 → SCL, 3 → SDA | Signal names on the same device | [B7](../../../functional_block_configuration_address/example/example_0228/README.md) |
| U1 | TMP102 | 1 → SCL, 6 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_tmp102/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun TMP102 Qwiic](summary.svg)](summary.svg)
<!-- atlas-category:end -->

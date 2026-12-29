<!-- atlas-category:start -->
# I²C · Spark Fun Pulse Oximeter Heart Rate Sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0236 · 381743

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_heart_rate_optical/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 12.7 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → HOST_SDA, 4 → HOST_SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0055/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → HOST_SDA, 4 → HOST_SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0055/README.md) |
| J3 | CONN_05NO_SILK | 3 → HOST_SDA, 4 → HOST_SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0055/README.md) |
| U1 | MAX30101EFD | P2 → SNSR_SCL, P3 → SNSR_SDA | Signal names on the same device | [B5](../../../functional_block_sensor_optical_max30101/example/example_0001/README.md) |
| U2 | MAX32664GWEA | 5 → SNSR_SCL, 9 → HOST_SDA, 10 → HOST_SCL, 14 → SNSR_SDA | Signal names on the same device | [B16](../../../functional_block_unresolved_device/example/example_0124/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Pulse Oximeter Heart Rate Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->

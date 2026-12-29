<!-- atlas-category:start -->
# I²C · Spark Fun Air Quality ENS160

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0858 · d8e676

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → PICO/SDA, 4 → SCLK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0171/README.md) |
| J2 | QWIIC_RIGHT_ANGLE | 3 → PICO/SDA, 4 → SCLK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0171/README.md) |
| J3 | CONN_07NO_SILK | 3 → PICO/SDA, 4 → SCLK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0171/README.md) |
| U2 | ENS-160 | P1 → PICO/SDA, P2 → SCLK/SCL | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_ens160/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Air Quality ENS160](summary.svg)](summary.svg)
<!-- atlas-category:end -->

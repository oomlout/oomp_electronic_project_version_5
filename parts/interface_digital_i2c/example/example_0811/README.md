<!-- atlas-category:start -->
# I²C · Spark Fun ZED F9 R Phat

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0811 · c6fe3e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65.0442 × 57.262 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | QWIIC_RIGHT_ANGLE | 3 → QWIIC_SDA, 4 → QWIIC_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0162/README.md) |
| J6 | RASPBERRYPI-40-PIN-GPIO_SMD_STACK_NOHOLES_NOREF | 3 → QWIIC_SDA, 5 → QWIIC_SCL, 23 → SCL/CLK, 24 → SDA/~{CS}, 3B → QWIIC_SDA, 5B → QWIIC_SCL, 23B → SCL/CLK, 24B → SDA/~{CS} | Signal names on the same connector | [B38](../../../functional_block_connector_header_raspberry_pi/example/example_0018/README.md) |
| R5 | 33 | P3 → SDA/~{CS}, P4 → SCL/CLK | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0369/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun ZED F9 R Phat](summary.svg)](summary.svg)
<!-- atlas-category:end -->

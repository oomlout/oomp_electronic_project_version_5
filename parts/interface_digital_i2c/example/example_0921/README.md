<!-- atlas-category:start -->
# I²C · Spark Fun ZOE M8 Q GPS

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0921 · e57a8d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_zoe_m8_q_spark_fun_zoe_m8_q_gps_current/README.md) · [Board pattern](../../../board_pattern_gnss_i2c_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_zoe_m8_q_spark_fun_zoe_m8_q_gps_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_CONNECTORJS-1MM | 3 → SDA/CS, 4 → SCL/CLK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0180/README.md) |
| J3 | CONN_08NO_SILK_FEMALE_PTH | 7 → SCL/CLK, 8 → SDA/CS | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0180/README.md) |
| U1 | U-BLOX_ZOE_M8Q-0-10 | 2 → SDA/CS, 32 → SCL/CLK | Signal names on the same device | [B8](../../../functional_block_communication_gnss_zoe_m8q/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun ZOE M8 Q GPS](summary.svg)](summary.svg)
<!-- atlas-category:end -->

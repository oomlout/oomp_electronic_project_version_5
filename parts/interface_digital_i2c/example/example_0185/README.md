<!-- atlas-category:start -->
# I²C · Spark Fun ZED F9 R u FL

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0185 · 2b6580

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | QWIIC_RIGHT_ANGLE | 3 → SDA/~{CS}, 4 → SCL/CLK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0044/README.md) |
| J4 | QWIIC_RIGHT_ANGLE | 3 → SDA/~{CS}, 4 → SCL/CLK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0044/README.md) |
| J5 | CONN_111X11_NO_SILK | 4 → SDA/~{CS}, 7 → SCL/CLK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0044/README.md) |
| J6 | CONN_09NO_SILK | 6 → SCL/CLK, 7 → SDA/~{CS} | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0044/README.md) |
| R9 | 33 | P3 → SDA/~{CS}, P4 → SCL/CLK | Signal names on the same device | [B6](../../../functional_block_configuration_resistor_network/example/example_0340/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun ZED F9 R u FL](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Spark Fun GPS NEO M9 N SMA

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0151 · 217bd6

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_m9_n_spark_fun_gps_neo_m9_n_sma_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_m9_n_spark_fun_gps_neo_m9_n_sma_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40.64 × 36.8046 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_07NO_SILK | 4 → SDA/~{CS}, 7 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0035/README.md) |
| J2 | Qwiic Right Angle | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0035/README.md) |
| J4 | Qwiic Right Angle | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0035/README.md) |
| J5 | CONN_041X04_NO_SILK_NO_POP | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0035/README.md) |
| U1 | U-BLOX_NEO-M9N | 18 → SDA_LV, 19 → SCL_LV | Signal names on the same device | [B21](../../../functional_block_communication_gnss/example/example_0026/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun GPS NEO M9 N SMA](summary.svg)](summary.svg)
<!-- atlas-category:end -->

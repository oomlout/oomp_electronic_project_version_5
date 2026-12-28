<!-- atlas-category:start -->
# I²C · Spark Fun GNSS Timing ZED F9 T

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0305 · 4afdf5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Qwiic Right Angle | 3 → SDA/!CS, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0078/README.md) |
| J3 | PTH | 3 → SDA/!CS, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0078/README.md) |
| J4 | Qwiic Right Angle | 3 → SDA/!CS, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0078/README.md) |
| J7 | CONN_09NO_SILK | 1 → SCL/SCK, 4 → SDA/!CS | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0078/README.md) |
| R2 | 33 | P1 → SCL_LV, P2 → SDA_LV, P7 → SDA/!CS, P8 → SCL/SCK | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0348/README.md) |
| U3 | U-BLOX_ZED_F9T | 44 → SDA_LV, 45 → SCL_LV | Signal names on the same device | [B22](../../../functional_block_communication_gnss/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun GNSS Timing ZED F9 T](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0502 · 7b8ce7

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | DF5A5.6LFU | 4 → SDA/~{CS}, 5 → SCL/SCK | Signal names on the same device | [B14](../../../functional_block_analog_diode/example/example_0473/README.md) |
| J3 | Conn_01x09 | 1 → SCL/SCK, 4 → SDA/~{CS} | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0108/README.md) |
| J4 | Qwiic_RA | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0108/README.md) |
| J7 | Qwiic_RA | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0108/README.md) |
| J9 | I2C | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0108/README.md) |
| U5 | ZED-X20P | 44 → SDA/~{CS}, 45 → SCL/SCK | Signal names on the same device | [B23](../../../functional_block_communication_gnss/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)](summary.svg)](summary.svg)
<!-- atlas-category:end -->

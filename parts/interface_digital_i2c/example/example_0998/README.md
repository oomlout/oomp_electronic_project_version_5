<!-- atlas-category:start -->
# I²C · Spark Fun XRP Controller

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0998 · f97338

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 53.975 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | Qwiic_Vertical | 3 → GPIO38/SDA1, 4 → GPIO39/SCL1 | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0197/README.md) |
| J14 | Qwiic_Vertical | 3 → GPIO4/SDA0, 4 → GPIO5/SCL0 | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0198/README.md) |
| J4 | Conn_01x20 | 6 → GPIO38/SDA1, 7 → GPIO39/SCL1 | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0197/README.md) |
| J5 | Conn_01x20 | 6 → GPIO4/SDA0, 7 → GPIO5/SCL0 | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0198/README.md) |
| U1 | RP2350B | 1 → GPIO4/SDA0, 2 → GPIO5/SCL0, 47 → GPIO38/SDA1, 48 → GPIO39/SCL1 | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0006/README.md) |
| U6 | LSM6DSOX | 13 → GPIO39/SCL1, 14 → GPIO38/SDA1 | Signal names on the same device | [B15](../../../functional_block_sensor_motion_lsm6dsox/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun XRP Controller](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · XRP Controller Beta

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0734 · b51eec

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 53.975 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J9 | Vertical Qwiic Connector | 3 → RP_IO18/SDA, 4 → RP_IO19/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0149/README.md) |
| U1 | RPI_PICO_W_XRP | 24 → RP_IO18/SDA, 25 → RP_IO19/SCL | Signal names on the same connector | [B48](../../../functional_block_connector_header_pico/example/example_0001/README.md) |
| U4 | LSM6DSOX | 13 → RP_IO19/SCL, 14 → RP_IO18/SDA | Signal names on the same device | [B7](../../../functional_block_sensor_motion_lsm6dsox/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on XRP Controller Beta](summary.svg)](summary.svg)
<!-- atlas-category:end -->

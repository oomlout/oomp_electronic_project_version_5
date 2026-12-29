<!-- atlas-category:start -->
# UART · SparkFun 9DoF IMU Breakout - IM19

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0437 · d213b9

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | DF5A5.6LFU | 1 → RXD2, 3 → TXD1, 4 → RXD1, 5 → TXD2 | Signal names on the same device | [B10](../../../functional_block_analog_diode/example/example_0572/README.md) |
| D5 | DF5A5.6LFU | 3 → TXD3, 4 → RXD3 | Signal names on the same device | [B11](../../../functional_block_analog_diode/example/example_0573/README.md) |
| J2 | Conn_01x09 | 1 → TXD1, 2 → RXD1, 3 → TXD2, 4 → RXD2, 5 → TXD3, 6 → RXD3 | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_2707/README.md) |
| U2 | IM19 | 7 → TXD2, 8 → RXD2, 13 → RXD3, 14 → TXD3, 16 → TXD1, 17 → RXD1 | Signal names on the same device | [B5](../../../functional_block_sensor_motion_im19/example/example_0001/README.md) |
| U4 | 74HC4066BQ | 2 → RXD1, 3 → TXD1, 9 → RXD2, 10 → TXD2 | Signal names on the same device | [B16](../../../functional_block_analog_switch/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun 9DoF IMU Breakout - IM19](summary.svg)](summary.svg)
<!-- atlas-category:end -->

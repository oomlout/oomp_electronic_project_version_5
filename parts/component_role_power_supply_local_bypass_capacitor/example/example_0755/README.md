<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun 9DoF IMU Breakout - IM19

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0755 · d213b9

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B16](../../../functional_block_analog_switch/example/example_0013/README.md) |
| C5 | 1.0uF | 1 → VUSB, 2 → GND | Inferred association with U1 at VDD5 on VUSB | [B17](../../../functional_block_communication_usb_uart_ch342/example/example_0002/README.md) |
| C6 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VIO on 3.3V | [B17](../../../functional_block_communication_usb_uart_ch342/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# USB receptacle · SparkFun 9DoF IMU Breakout - IM19

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0229 · d213b9

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | USB_C_Receptacle | S → Net-(J3-SHIELD), A5 → Net-(J3-CC1), A6 → D+, A7 → D-, B5 → Net-(J3-CC2), B6 → D+, B7 → D-, GND → GND, VBUS → VUSB | USB connector candidate with data pair | [B2](../../../functional_block_connector_usb/example/example_0358/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

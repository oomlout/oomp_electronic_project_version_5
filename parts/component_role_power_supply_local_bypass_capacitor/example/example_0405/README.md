<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun 6 Do F ISM330 DHCX Qwiic Micro

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0405 · 6ffae7

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_ism330_dhcx_spark_fun_6_do_f_ism330_dhcx_qwiic_micro_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_ism330_dhcx_spark_fun_6_do_f_ism330_dhcx_qwiic_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B1](../../../functional_block_sensor_motion_ism330dhcx/example/example_0003/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B1](../../../functional_block_sensor_motion_ism330dhcx/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

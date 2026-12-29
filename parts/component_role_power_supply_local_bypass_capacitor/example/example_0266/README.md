<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun 9 Do F ISM330 DHCX MMC5983 MA

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0266 · 4955df

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B1](../../../functional_block_sensor_motion_ism330dhcx/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B1](../../../functional_block_sensor_motion_ism330dhcx/example/example_0001/README.md) |
| C1 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B2](../../../functional_block_sensor_magnetic_mmc5983/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

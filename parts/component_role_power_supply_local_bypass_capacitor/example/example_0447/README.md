<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun CO2 Sensor - STCC4/SHT40 (Qwiic)

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0447 · 7a27aa

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_co2_sensor_stcc4_sht40_qwiic_spark_fun_qwiic_co2_sensor_stcc4_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_co2_sensor_stcc4_sht40_qwiic_spark_fun_qwiic_co2_sensor_stcc4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B4](../../../functional_block_sensor_environmental_sht40/example/example_0001/README.md) |
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B5](../../../functional_block_sensor_environmental_stcc4/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Pulse Oximeter Heart Rate Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0205 · 381743

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_heart_rate_optical/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at VDD on 1.8V | [B5](../../../functional_block_sensor_optical_max30101/example/example_0001/README.md) |
| C6 | 1.0uF | 1 → 1.8V, 2 → GND | Inferred association with U2 at VDD on 1.8V | [B16](../../../functional_block_unresolved_device/example/example_0124/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

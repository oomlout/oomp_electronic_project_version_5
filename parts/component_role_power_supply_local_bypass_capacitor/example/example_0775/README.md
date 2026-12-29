<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Air Quality ENS160

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0775 · d8e676

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B5](../../../functional_block_sensor_environmental_ens160/example/example_0003/README.md) |
| C4 | 10uF | 1 → 1.8V, 2 → GND | Recorded association with U2 at VDD on 1.8V | [B5](../../../functional_block_sensor_environmental_ens160/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

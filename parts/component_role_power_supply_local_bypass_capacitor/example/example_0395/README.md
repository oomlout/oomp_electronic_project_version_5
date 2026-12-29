<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Photon Weather Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0395 · 6d244f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_weather/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B6](../../../functional_block_sensor_environmental_htu21d/example/example_0001/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B7](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0004/README.md) |
| C8 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDD on 3.3V | [B7](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

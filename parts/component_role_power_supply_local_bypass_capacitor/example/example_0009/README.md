<!-- atlas-category:start -->
# Local bypass capacitor · sparkfun esp32 environment sensor shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0009 · 0322ac

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B2](../../../functional_block_sensor_environmental_bme280/example/example_0010/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B2](../../../functional_block_sensor_environmental_bme280/example/example_0010/README.md) |
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B3](../../../functional_block_sensor_environmental_ccs811/example/example_0004/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B4](../../../functional_block_sensor_optical_apds9301/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

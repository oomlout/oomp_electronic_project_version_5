<!-- atlas-category:start -->
# Local bypass capacitor · ACS723 Low Current Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0836 · e9043f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_current_sensor_breakout_acs723_low_current_acs723_low_current_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout/example/example_0068/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_current_sensor_breakout_acs723_low_current_acs723_low_current_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VCC on VCC | [B1](../../../functional_block_sensor_current_acs723/example/example_0002/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → VCC | Recorded association with U1 at VCC on VCC | [B1](../../../functional_block_sensor_current_acs723/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

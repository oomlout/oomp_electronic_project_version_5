<!-- atlas-category:start -->
# Local bypass capacitor · ADXL362 Wake On Shake

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0913 · fd0a22

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0032/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | .1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDDIO on 3.3V | [B4](../../../functional_block_sensor_motion_adxl362/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

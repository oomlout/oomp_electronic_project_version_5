<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic KX13 X

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0121 · 1f0a63

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_kx13_x_qwiic_kx13_x_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_kx13_x_qwiic_kx13_x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B1](../../../functional_block_sensor_motion_kx134/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDIO on 3.3V | [B1](../../../functional_block_sensor_motion_kx134/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

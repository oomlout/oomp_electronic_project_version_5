<!-- atlas-category:start -->
# Local bypass capacitor · MPL3115 A2 breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0146 · 27abe3

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_mpl3115_a2_breakout_mpl3115_a2_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mpl3115_a2_breakout_mpl3115_a2_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0002/README.md) |
| C2 | 10uF | A → VCC, C → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0002/README.md) |
| C4 | 1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

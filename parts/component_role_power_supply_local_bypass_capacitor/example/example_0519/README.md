<!-- atlas-category:start -->
# Local bypass capacitor · MAG3110 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0519 · 904c9d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_mag3110_breakout_board_mag3110_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_field/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mag3110_breakout_board_mag3110_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDDIO on VCC | [B2](../../../functional_block_sensor_magnetic_mag3110/example/example_0001/README.md) |
| C4 | 1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_magnetic_mag3110/example/example_0001/README.md) |
| C5 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_magnetic_mag3110/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

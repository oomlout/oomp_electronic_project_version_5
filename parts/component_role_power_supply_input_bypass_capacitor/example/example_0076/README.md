<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0076 · 1eab69

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 10uF | 1 → GND, 2 → 5.0V | Recorded association with U2 at IN on 5.0V | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0005/README.md) |
| C44 | 10uF | 1 → 5.0V, 2 → GND | Recorded association with U5 at IN on 5.0V | [B13](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0003/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Mini Sparkle Motion

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0344 · 8f8b04

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0005/README.md) |
| C11 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0005/README.md) |
| C14 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

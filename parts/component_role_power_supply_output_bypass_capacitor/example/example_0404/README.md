<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Sparkle Motion WLED Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0404 · a893dc

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 10uF | 1 → +5V, 2 → GND | Recorded association with U2 at OUT on +5V | [B7](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

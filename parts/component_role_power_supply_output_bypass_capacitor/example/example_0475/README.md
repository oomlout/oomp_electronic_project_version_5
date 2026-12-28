<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit MONSTER M4 SK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0475 · c32ede

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0039/README.md) |
| C17 | 10uF | 1 → +3V3, 2 → GND | Inferred association with U4 at OUT on +3V3 | [B12](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0038/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

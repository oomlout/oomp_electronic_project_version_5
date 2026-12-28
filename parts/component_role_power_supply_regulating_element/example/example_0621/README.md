<!-- atlas-category:start -->
# Regulating element · Adafruit MONSTER M4 SK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0621 · c32ede

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | AP2112-3.3 | 1 → V+, 2 → GND, 3 → V+, 5 → +3V3 | Primary device in power supply/linear regulator/ap2112 | [B12](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0038/README.md) |
| U6 | AP2112-3.3 | 1 → V+, 2 → GND, 3 → V+, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112 | [B13](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0039/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

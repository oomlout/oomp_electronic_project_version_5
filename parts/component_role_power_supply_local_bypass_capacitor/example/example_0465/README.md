<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit e Ink Feather Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0465 · 7ed2bc

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/README.md) · [Board pattern](../../../board_pattern_host_shield_feather_eink/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C21 | 10µF | 1 → 3.3V, 2 → GND | Inferred association with IC5 at VCC on 3.3V | [B1](../../../functional_block_programming_reset/example/example_0049/README.md) |
| C1 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B2](../../../functional_block_memory_sram/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

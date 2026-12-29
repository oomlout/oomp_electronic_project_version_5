<!-- atlas-category:start -->
# Local bypass capacitor · TXB0104 breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0452 · 7b50df

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_txb0104_breakout_txb0104_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_txb0104_breakout_txb0104_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCCA on 3.3V | [B4](../../../functional_block_level_translation_integrated_txb0104/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

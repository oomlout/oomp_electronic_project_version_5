<!-- atlas-category:start -->
# Local bypass capacitor · Purpletooth Jamboree

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0117 · 1ea811

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/README.md) · [Board pattern](../../../board_pattern_audio_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDD on 3.3V | [B57](../../../functional_block_audio_amplifier/example/example_0039/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

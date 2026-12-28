<!-- atlas-category:start -->
# Local bypass capacitor · UDB5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0897 · f9d0af

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_udb5_udb5_current/README.md) · [Board pattern](../../../board_pattern_controller_autopilot/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_udb5_udb5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C27 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at AVDD on 3.3V | [B6](../../../functional_block_controller_microcontroller_dspic33/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

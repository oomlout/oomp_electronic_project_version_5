<!-- atlas-category:start -->
# Input bypass capacitor · teensy pedal example

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0364 · a16cb4

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/README.md) · [Board pattern](../../../board_pattern_audio_pedal/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uf | 1 → VCC, 2 → GND | Recorded association with U1 at IN on VCC | [B2](../../../functional_block_power_supply_linear_regulator_lm7805/example/example_0004/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Output bypass capacitor · teensy pedal example

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0386 · a16cb4

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/README.md) · [Board pattern](../../../board_pattern_audio_pedal/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_proto_pedal_teensy_pedal_example_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uf | 1 → 5V, 2 → GND | Recorded association with U1 at OUT on 5V | [B2](../../../functional_block_power_supply_linear_regulator_lm7805/example/example_0004/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

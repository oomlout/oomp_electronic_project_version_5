<!-- atlas-category:start -->
# Indicator LED · Dual H Bridge Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0085 · 168772

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | GREEN | A → Net-(D2-PadA), C → B2 | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_bidirectional/example/example_0002/README.md) |
| D3 | GREEN | A → Net-(D3-PadA), C → A2 | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_bidirectional/example/example_0001/README.md) |
| D4 | RED | A → B2, C → Net-(D2-PadA) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_bidirectional/example/example_0002/README.md) |
| D5 | RED | A → A2, C → Net-(D3-PadA) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_bidirectional/example/example_0001/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

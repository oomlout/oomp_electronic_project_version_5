<!-- atlas-category:start -->
# Indicator LED · Qwiic Solid State Relay

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0084 · 161b11

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_dual_solid_state_relay_qwiic_solid_state_relay_current/README.md) · [Board pattern](../../../board_pattern_relay_controller_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_dual_solid_state_relay_qwiic_solid_state_relay_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | BLUE | A → Net-(D1-PadA), C → Net-(D3-C) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0393/README.md) |
| D11 | RED | A → 3.3V, C → Net-(D11-PadC) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_status_power/example/example_0173/README.md) |
| D2 | BLUE | A → Net-(D2-PadA), C → Net-(D4-C) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0394/README.md) |
| D3 | LED5MM | A → Net-(D3-PadA), K → Net-(D3-C) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0395/README.md) |
| D4 | LED5MM | A → Net-(D4-PadA), K → Net-(D4-C) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0396/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

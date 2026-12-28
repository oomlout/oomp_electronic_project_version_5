<!-- atlas-category:start -->
# Indicator LED · sparkfun samd21 mini breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0395 · 70557d

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd21/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | GREEN | A → Net-(D1-PadA), C → TX_LED | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0581/README.md) |
| D2 | RED | A → Net-(D2-PadA), C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0238/README.md) |
| D3 | BLUE | A → Net-(D3-PadA), C → Net-(Q1-D) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0610/README.md) |
| D4 | Yellow | A → Net-(D4-PadA), C → RX_LED | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0611/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

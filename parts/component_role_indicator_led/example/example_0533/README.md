<!-- atlas-category:start -->
# Indicator LED · sparkfun samd21 pro breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0533 · 941068

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd21/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_dev_breakout_sparkfun_samd21_pro_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | RED | A → VIN, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0719/README.md) |
| D3 | RED | A → Net-(D3-PadA), C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0238/README.md) |
| D4 | BLUE | A → Net-(D4-PadA), C → Net-(Q2-D) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0580/README.md) |
| D5 | GREEN | A → Net-(D5-PadA), C → TX_LED | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0581/README.md) |
| D6 | Yellow | A → Net-(D6-PadA), C → RX_LED | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0611/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

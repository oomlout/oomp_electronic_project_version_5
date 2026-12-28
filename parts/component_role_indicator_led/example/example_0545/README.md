<!-- atlas-category:start -->
# Indicator LED · esp32 thing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0545 · 968dca

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Yellow | A → Net-(D1-PadA), C → Net-(U1-STAT) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0728/README.md) |
| D3 | RED | A → Net-(D3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0285/README.md) |
| D4 | BLUE | A → 5, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0727/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

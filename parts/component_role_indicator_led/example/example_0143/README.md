<!-- atlas-category:start -->
# Indicator LED · Artemis Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0143 · 267692

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Yellow | A → V_USB, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0434/README.md) |
| D4 | RED | A → Net-(D4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| D5 | GREEN | A → Net-(D5-PadA), C → TXO-0 | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0372/README.md) |
| D6 | Yellow | A → Net-(D6-PadA), C → RXI-0 | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0374/README.md) |
| D7 | BLUE | A → Net-(D7-PadA), C → GND | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0433/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

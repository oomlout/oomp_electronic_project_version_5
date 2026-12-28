<!-- atlas-category:start -->
# Indicator LED · Red Board Artemis Nano

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0195 · 3547f8

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | BLUE | A → Net-(D1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0371/README.md) |
| D2 | Yellow | A → V_USB, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0373/README.md) |
| D5 | Yellow | A → Net-(D5-PadA), C → RXI-0 | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0374/README.md) |
| D6 | RED | A → Net-(D6-PadA), C → GND | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| D7 | GREEN | A → Net-(D7-PadA), C → TXO-0 | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0372/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

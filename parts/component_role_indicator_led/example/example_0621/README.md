<!-- atlas-category:start -->
# Indicator LED · Spectacle Director Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0621 · ac050a

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md) · [Board pattern](../../../board_pattern_controller_audio/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | GREEN | A → Net-(D10-PadA), C → Net-(Q2-D) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0788/README.md) |
| D3 | RED | A → Net-(D3-PadA), C → GND | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_status_power/example/example_0301/README.md) |
| D6 | GREEN | A → Net-(D6-PadA), C → TX_LED | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0789/README.md) |
| D8 | Yellow | A → Net-(D8-PadA), C → RX_LED | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_activity/example/example_0787/README.md) |
| D9 | BLUE | A → Net-(D9-PadA), C → Net-(Q1-D) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0786/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

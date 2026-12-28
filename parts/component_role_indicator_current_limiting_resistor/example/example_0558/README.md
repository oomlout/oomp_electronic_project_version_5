<!-- atlas-category:start -->
# LED current-limiting resistor · Spectacle Director Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0558 · ac050a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md) · [Board pattern](../../../board_pattern_controller_audio/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R15 | 330 | 1 → Net-(D10-PadA), 2 → 3.3V | Only D10 and R15 share Net-(D10-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0788/README.md) |
| R6 | 1k | 1 → 3.3V, 2 → Net-(D3-PadA) | Only D3 and R6 share Net-(D3-PadA) | [B10](../../../functional_block_indicator_status_power/example/example_0301/README.md) |
| R8 | 330 | 1 → Net-(D6-PadA), 2 → 3.3V | Only D6 and R8 share Net-(D6-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0789/README.md) |
| R9 | 330 | 1 → Net-(D8-PadA), 2 → 3.3V | Only D8 and R9 share Net-(D8-PadA) | [B11](../../../functional_block_indicator_activity/example/example_0787/README.md) |
| R12 | 330 | 1 → Net-(D9-PadA), 2 → 3.3V | Only D9 and R12 share Net-(D9-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0786/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

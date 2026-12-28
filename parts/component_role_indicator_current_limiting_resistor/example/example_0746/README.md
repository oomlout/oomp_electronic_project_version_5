<!-- atlas-category:start -->
# LED current-limiting resistor · Spectacle Audio Output Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0746 · e46747

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0044/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1K | 1 → Net-(D2-PadA), 2 → 3.3V | Only D2 and R5 share Net-(D2-PadA) | [B8](../../../functional_block_indicator_status_power/example/example_0277/README.md) |
| R6 | 1K | 1 → Net-(D3-PadA), 2 → LED | Only D3 and R6 share Net-(D3-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0693/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

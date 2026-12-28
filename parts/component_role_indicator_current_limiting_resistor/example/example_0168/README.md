<!-- atlas-category:start -->
# LED current-limiting resistor · Red Board Artemis Nano

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0168 · 3547f8

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1k | 1 → Net-(D1-PadA), 2 → ~{D19/LED} | Only D1 and R3 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0371/README.md) |
| R6 | 1k | 1 → Net-(U2-STAT), 2 → Net-(D2-PadC) | Only D2 and R6 share Net-(D2-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0373/README.md) |
| R12 | 1k | 1 → Net-(D5-PadA), 2 → 3.3V | Only D5 and R12 share Net-(D5-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0374/README.md) |
| R10 | 1k | 1 → Net-(D6-PadA), 2 → 3.3V | Only D6 and R10 share Net-(D6-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| R16 | 1k | 1 → Net-(D7-PadA), 2 → 3.3V | Only D7 and R16 share Net-(D7-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0372/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

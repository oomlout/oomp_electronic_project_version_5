<!-- atlas-category:start -->
# LED current-limiting resistor · Artemis Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0122 · 267692

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → Net-(U1-STAT), 2 → Net-(D1-PadC) | Only D1 and R1 share Net-(D1-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0434/README.md) |
| R4 | 1k | 1 → Net-(D4-PadA), 2 → 3.3V | Only D4 and R4 share Net-(D4-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| R7 | 1k | 1 → Net-(D5-PadA), 2 → 3.3V | Only D5 and R7 share Net-(D5-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0372/README.md) |
| R8 | 1k | 1 → Net-(D6-PadA), 2 → 3.3V | Only D6 and R8 share Net-(D6-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0374/README.md) |
| R12 | 1k | 1 → Net-(D7-PadA), 2 → ~{D18/LED} | Only D7 and R12 share Net-(D7-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0433/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# LED current-limiting resistor · Micro Mod Teensy Lockable

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0257 · 521f34

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/README.md) · [Board pattern](../../../board_pattern_mcu_module_teensy/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → Net-(D1-PadA), 2 → SCK/13 | Only D1 and R1 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0461/README.md) |
| R7 | 1k | 1 → Net-(U3-PTB3), 2 → Net-(D5-PadC) | Only D5 and R7 share Net-(D5-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0462/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

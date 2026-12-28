<!-- atlas-category:start -->
# LED current-limiting resistor · EL Sequencer

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0297 · 5cf2a6

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md) · [Board pattern](../../../board_pattern_lighting/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 1K | 1 → Net-(LED1-PadA), 2 → VCC | Only LED1 and R7 share Net-(LED1-PadA) | [B10](../../../functional_block_indicator_status_power/example/example_0229/README.md) |
| R9 | 1K | 1 → Net-(LED2-PadA), 2 → SCK | Only LED2 and R9 share Net-(LED2-PadA) | [B11](../../../functional_block_indicator_activity/example/example_0571/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

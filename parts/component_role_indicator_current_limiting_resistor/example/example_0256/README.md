<!-- atlas-category:start -->
# LED current-limiting resistor · Lily Pad Dev Simple

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0256 · 5217e7

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_dev_simple_lily_pad_dev_simple_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_dev_simple_lily_pad_dev_simple_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(D1-PadA), 2 → D13 | Only D1 and R1 share Net-(D1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0362/README.md) |
| R12 | 330 | 1 → STAT, 2 → Net-(D4-PadC) | Only D4 and R12 share Net-(D4-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0363/README.md) |
| R7 | 100 | 1 → Net-(LED0-PadC), 2 → GND | Only LED0 and R7 share Net-(LED0-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0542/README.md) |
| R8 | 100 | 1 → Net-(LED1-PadC), 2 → GND | Only LED1 and R8 share Net-(LED1-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0543/README.md) |
| R9 | 100 | 1 → Net-(LED2-PadC), 2 → GND | Only LED2 and R9 share Net-(LED2-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0544/README.md) |
| R10 | 100 | 1 → Net-(LED3-PadC), 2 → GND | Only LED3 and R10 share Net-(LED3-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0545/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

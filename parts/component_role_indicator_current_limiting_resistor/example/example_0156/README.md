<!-- atlas-category:start -->
# LED current-limiting resistor · Arduino Pro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0156 · 32d0db

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 1K | 1 → SCK, 2 → Net-(D3-PadA) | Only D3 and R6 share Net-(D3-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0460/README.md) |
| R11 | 4.7K | 1 → Net-(LED1-PadA), 2 → VCC | Only LED1 and R11 share Net-(LED1-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0194/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

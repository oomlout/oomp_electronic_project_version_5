<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Arduino Pro Mini 328

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0279 · 59779d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 330 | 1 → SCK, 2 → Net-(D3-PadA) | Only D3 and R6 share Net-(D3-PadA) | [B10](../../../functional_block_indicator_activity_sck/example/example_0001/README.md) |
| R11 | 10K | 1 → GND, 2 → Net-(LED1-PadC) | Only LED1 and R11 share Net-(LED1-PadC) | [B9](../../../functional_block_indicator_status_power/example/example_0225/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

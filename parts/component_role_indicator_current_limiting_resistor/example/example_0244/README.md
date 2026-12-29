<!-- atlas-category:start -->
# LED current-limiting resistor · Qwiic LED Stick

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0244 · 4eefaa

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/README.md) · [Board pattern](../../../board_pattern_lighting_addressable_led/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1k | 1 → Net-(D10-PadA), 2 → Net-(LED0-Pad1) | Only D10 and R3 share Net-(D10-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0362/README.md) |
| R3 | 1k | 1 → Net-(D10-PadA), 2 → Net-(LED0-Pad1) | Only LED0 and R3 share Net-(LED0-Pad1) | [B4](../../../functional_block_indicator_status_power/example/example_0362/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

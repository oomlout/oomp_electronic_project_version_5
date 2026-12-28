<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun AVR Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0541 · a7d846

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 470 | 1 → Net-(LED3-PadA), 2 → D1 | Only LED3 and R4 share Net-(LED3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0768/README.md) |
| R5 | 470 | 1 → Net-(LED4-PadA), 2 → D3 | Only LED4 and R5 share Net-(LED4-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0769/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

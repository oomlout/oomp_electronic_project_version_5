<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Wireless Joy Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0401 · 7c9cc0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md) · [Board pattern](../../../board_pattern_input_joystick/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 470 | 1 → N$23, 2 → 3.3V | Only D1 and R4 share N$23 | [B8](../../../functional_block_indicator_status_power/example/example_0264/README.md) |
| R6 | 470 | 1 → N$19, 2 → VIN | Only D2 and R6 share N$19 | [B6](../../../functional_block_indicator_activity/example/example_0653/README.md) |
| R14 | 330 | 1 → TX_LED, 2 → N$10 | Only D3 and R14 share N$10 | [B7](../../../functional_block_indicator_activity/example/example_0655/README.md) |
| R15 | 330 | 1 → RX_LED, 2 → N$1 | Only D4 and R15 share N$1 | [B10](../../../functional_block_indicator_activity/example/example_0654/README.md) |
| R16 | 470 | 1 → N$7, 2 → D13 | Only D5 and R16 share N$7 | [B9](../../../functional_block_indicator_activity/example/example_0656/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

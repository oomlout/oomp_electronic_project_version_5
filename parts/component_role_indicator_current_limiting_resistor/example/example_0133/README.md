<!-- atlas-category:start -->
# LED current-limiting resistor · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0133 · 2ae693

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R22 | 4.7k | 1 → Net-(D1-PadA), 2 → Net-(MPWR0-Pad1) | Only D1 and R22 share Net-(D1-PadA) | [B10](../../../functional_block_indicator_status_power/example/example_0185/README.md) |
| R17 | 4.7k | 1 → Net-(D2-PadA), 2 → Net-(PWR0-Pad1) | Only D2 and R17 share Net-(D2-PadA) | [B11](../../../functional_block_indicator_status_power/example/example_0221/README.md) |
| R13 | 2.2k | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R13 share Net-(D4-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0441/README.md) |
| R15 | 330 | 1 → GND, 2 → Net-(D5-PadC) | Only D5 and R15 share Net-(D5-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0442/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

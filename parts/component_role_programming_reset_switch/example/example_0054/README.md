<!-- atlas-category:start -->
# Reset switch · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0054 · 2ae693

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S2 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL | 1 → ~{RESET}, 2 → ~{RESET}, 3 → GND, 4 → GND | Switch connects reset to GND | [B52](../../../functional_block_input_switch/example/example_0583/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

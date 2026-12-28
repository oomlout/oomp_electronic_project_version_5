<!-- atlas-category:start -->
# Indicator LED · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0155 · 2ae693

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_status_power/example/example_0185/README.md) |
| D2 | RED | A → Net-(D2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_status_power/example/example_0221/README.md) |
| D4 | BLUE | A → S, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0441/README.md) |
| D5 | GREEN | A → D, C → Net-(D5-PadC) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0442/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

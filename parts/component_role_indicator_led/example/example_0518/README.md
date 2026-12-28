<!-- atlas-category:start -->
# Indicator LED · Adafruit TMC2209 Stepper Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0518 · 8fbb61

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tmc2209_breakout_pcb_adafruit_tmc2209_stepper_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_stepper/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tmc2209_breakout_pcb_adafruit_tmc2209_stepper_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → DIR, C → Net-(R5B-1) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0211/README.md) |
| D2 | YELLOW | A → Net-(D2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0211/README.md) |
| D3 | GREEN | A → Net-(R5C-1), C → DIR | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0211/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

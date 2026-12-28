<!-- atlas-category:start -->
# Indicator LED · Adafruit STSPIN220 Stepper Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0378 · 6a1dc0

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_stepper/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → DIR, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0151/README.md) |
| D2 | YELLOW | A → STEP, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0152/README.md) |
| D3 | GREEN | A → Net-(D3-PadA), C → DIR | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0150/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

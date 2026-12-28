<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit STSPIN220 Stepper Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0338 · 6a1dc0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_stepper/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 10K | 1 → GND, 2 → Net-(D1-PadC) | Only D1 and R11 share Net-(D1-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0151/README.md) |
| R12 | 10K | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R12 share Net-(D2-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0152/README.md) |
| R5 | 33K | 1 → Net-(D3-PadA), 2 → VDD | Only D3 and R5 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0150/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

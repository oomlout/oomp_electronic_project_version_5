<!-- atlas-category:start -->
# LED current-limiting resistor · Digital Sandbox

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0472 · 92e5e4

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current/README.md) · [Board pattern](../../../board_pattern_controller_education/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_digital_sandbox_digital_sandbox_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(D1-PadC), 2 → STAT | Only D1 and R1 share Net-(D1-PadC) | [B10](../../../functional_block_indicator_activity/example/example_0703/README.md) |
| R5 | 330 | 1 → Net-(D2-PadA), 2 → D13 | Only D2 and R5 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0704/README.md) |
| R8 | 300 | 1 → Net-(LED1-PadC), 2 → GND | Only LED1 and R8 share Net-(LED1-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0706/README.md) |
| R9 | 300 | 1 → Net-(LED2-PadC), 2 → GND | Only LED2 and R9 share Net-(LED2-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0707/README.md) |
| R10 | 300 | 1 → Net-(LED3-PadC), 2 → GND | Only LED3 and R10 share Net-(LED3-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0708/README.md) |
| R11 | 300 | 1 → Net-(LED4-PadC), 2 → GND | Only LED4 and R11 share Net-(LED4-PadC) | [B8](../../../functional_block_indicator_activity/example/example_0709/README.md) |
| R12 | 300 | 1 → Net-(LED5-PadC), 2 → GND | Only LED5 and R12 share Net-(LED5-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0710/README.md) |
| R13 | 1k | 1 → Net-(LED6-PadA), 2 → 5V | Only LED6 and R13 share Net-(LED6-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0705/README.md) |
| R15 | 1k | 1 → Net-(LED7-PadA), 2 → 5V | Only LED7 and R15 share Net-(LED7-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0702/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

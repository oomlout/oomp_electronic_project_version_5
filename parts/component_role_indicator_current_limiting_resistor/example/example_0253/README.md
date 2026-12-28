<!-- atlas-category:start -->
# LED current-limiting resistor · Logomatic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0253 · 510205

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/README.md) · [Board pattern](../../../board_pattern_data_logger_storage/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 330 | 1 → Net-(LED1-PadA), 2 → USB_VIN | Only LED1 and R3 share Net-(LED1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0537/README.md) |
| R4 | 330 | 1 → VCC, 2 → Net-(LED2-PadA) | Only LED2 and R4 share Net-(LED2-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0539/README.md) |
| R15 | 330 | 1 → GND, 2 → Net-(LED3-PadC) | Only LED3 and R15 share Net-(LED3-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0538/README.md) |
| R5 | 330 | 1 → VCC, 2 → Net-(LED4-PadA) | Only LED4 and R5 share Net-(LED4-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0536/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

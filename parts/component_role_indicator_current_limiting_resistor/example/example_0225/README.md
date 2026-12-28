<!-- atlas-category:start -->
# LED current-limiting resistor · Teensy 3 1 XBee Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0225 · 499383

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/README.md) · [Board pattern](../../../board_pattern_host_shield_teensy_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 1k | 1 → Net-(LED1-PadA), 2 → XBEE_VDD | Only LED1 and R11 share Net-(LED1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0521/README.md) |
| R1 | 1k | 1 → XBEE_VDD, 2 → Net-(LED2-PadA) | Only LED2 and R1 share Net-(LED2-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0522/README.md) |
| R3 | 1k | 1 → XBEE_VDD, 2 → Net-(LED3-PadA) | Only LED3 and R3 share Net-(LED3-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0518/README.md) |
| R4 | 1k | 1 → Net-(LED4-PadA), 2 → RSSI | Only LED4 and R4 share Net-(LED4-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0519/README.md) |
| R2 | 1k | 1 → Net-(LED5-PadA), 2 → DIO5 | Only LED5 and R2 share Net-(LED5-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0520/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

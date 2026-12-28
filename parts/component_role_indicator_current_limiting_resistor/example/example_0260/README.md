<!-- atlas-category:start -->
# LED current-limiting resistor · AVR ISP Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0260 · 52b35e

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_avr_isp_shield_avr_isp_shield_current/README.md) · [Board pattern](../../../board_pattern_programming_isp/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_avr_isp_shield_avr_isp_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → VCC, 2 → Net-(LED1-PadA) | Only LED1 and R1 share Net-(LED1-PadA) | [B2](../../../functional_block_indicator_status_power/example/example_0220/README.md) |
| R2 | 330 | 1 → D7, 2 → Net-(LED2-PadA) | Only LED2 and R2 share Net-(LED2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0547/README.md) |
| R4 | 330 | 1 → D8, 2 → Net-(LED3-PadA) | Only LED3 and R4 share Net-(LED3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0548/README.md) |
| R5 | 330 | 1 → D9, 2 → Net-(LED4-PadA) | Only LED4 and R5 share Net-(LED4-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0546/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# LED current-limiting resistor · Red Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0776 · ef4e7d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → SCK, 2 → N$1 | Only LED1 and R1 share N$1 | [B5](../../../functional_block_indicator_activity/example/example_0931/README.md) |
| R2 | 4.7k | 1 → N$2, 2 → 5V | Only LED2 and R2 share N$2 | [B6](../../../functional_block_indicator_status_power/example/example_0348/README.md) |
| R6 | 1k | 1 → 5V, 2 → N$8 | Only LED3 and R6 share N$8 | [B7](../../../functional_block_indicator_activity/example/example_0932/README.md) |
| R7 | 1k | 1 → 5V, 2 → N$10 | Only LED4 and R7 share N$10 | [B8](../../../functional_block_indicator_activity/example/example_0933/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

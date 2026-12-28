<!-- atlas-category:start -->
# LED current-limiting resistor · OBD II UART

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0790 · f478e0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md) · [Board pattern](../../../board_pattern_interface_obd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R35 | 330 | 1 → RX-STAT, 2 → Net-(LED1-PadC) | Only LED1 and R35 share Net-(LED1-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0943/README.md) |
| R37 | 330 | 1 → Net-(LED2-PadC), 2 → TX-STAT | Only LED2 and R37 share Net-(LED2-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0941/README.md) |
| R4 | 330 | 1 → ~{OBD_RX_STATUS}/PGC, 2 → Net-(LED3-PadC) | Only LED3 and R4 share Net-(LED3-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0944/README.md) |
| R5 | 330 | 1 → Net-(LED4-PadC), 2 → RST_NVM | Only LED4 and R5 share Net-(LED4-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0942/README.md) |
| R2 | 1k | 1 → Net-(LED5-PadA), 2 → VCC | Only LED5 and R2 share Net-(LED5-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0354/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

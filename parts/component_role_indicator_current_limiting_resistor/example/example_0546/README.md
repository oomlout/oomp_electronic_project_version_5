<!-- atlas-category:start -->
# LED current-limiting resistor · Lily Pad USB Plus Standalone

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0546 · a8c1f3

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 2.2k | 1 → N$1, 2 → RX_LED | Only LED2 and R6 share N$1 | [B10](../../../functional_block_indicator_activity/example/example_0775/README.md) |
| R7 | 330 | 1 → N$21, 2 → TX_LED | Only LED3 and R7 share N$21 | [B3](../../../functional_block_indicator_activity/example/example_0774/README.md) |
| R8 | 470 | 1 → N$18, 2 → BG_LED0 | Only LED4 and R8 share N$18 | [B4](../../../functional_block_indicator_activity/example/example_0776/README.md) |
| R9 | 470 | 1 → N$11, 2 → BG_LED1 | Only LED5 and R9 share N$11 | [B5](../../../functional_block_indicator_activity/example/example_0777/README.md) |
| R10 | 470 | 1 → N$10, 2 → BG_LED2 | Only LED6 and R10 share N$10 | [B6](../../../functional_block_indicator_activity/example/example_0778/README.md) |
| R11 | 470 | 1 → N$9, 2 → BG_LED3 | Only LED7 and R11 share N$9 | [B7](../../../functional_block_indicator_activity/example/example_0779/README.md) |
| R12 | 470 | 1 → N$12, 2 → BG_LED4 | Only LED8 and R12 share N$12 | [B8](../../../functional_block_indicator_activity/example/example_0780/README.md) |
| R13 | 470 | 1 → N$13, 2 → BG_LED5 | Only LED9 and R13 share N$13 | [B9](../../../functional_block_indicator_activity/example/example_0781/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

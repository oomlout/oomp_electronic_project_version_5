<!-- atlas-category:start -->
# LED current-limiting resistor · Black Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0736 · e175ef

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_black_board_black_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_black_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R16 | 4.7k | 1 → N$5, 2 → VCC | Only D2 and R16 share N$5 | [B3](../../../functional_block_indicator_activity/example/example_0907/README.md) |
| R12 | 4.7k | 1 → N$9, 2 → VCC | Only D3 and R12 share N$9 | [B5](../../../functional_block_indicator_activity/example/example_0908/README.md) |
| R1 | 4.7k | 1 → SCK, 2 → N$1 | Only LED1 and R1 share N$1 | [B2](../../../functional_block_indicator_activity/example/example_0906/README.md) |
| R2 | 10k | 1 → N$2, 2 → VCC | Only LED2 and R2 share N$2 | [B4](../../../functional_block_indicator_status_power/example/example_0341/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

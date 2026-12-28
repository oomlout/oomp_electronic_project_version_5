<!-- atlas-category:start -->
# LED current-limiting resistor · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0803 · f86e88

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R21 | 4.7k | 1 → N$13, 2 → 3.3V | Only D5 and R21 share N$13 | [B8](../../../functional_block_indicator_activity/example/example_0953/README.md) |
| R1 | 4.7k | 1 → SPI_SCK, 2 → N$1 | Only LED1 and R1 share N$1 | [B7](../../../functional_block_indicator_activity/example/example_0951/README.md) |
| R2 | 10k | 1 → N$2, 2 → 5V | Only LED2 and R2 share N$2 | [B9](../../../functional_block_indicator_status_power/example/example_0361/README.md) |
| R22 | 4.7k | 1 → N$6, 2 → 3.3V | Only LED3 and R22 share N$6 | [B10](../../../functional_block_indicator_activity/example/example_0952/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

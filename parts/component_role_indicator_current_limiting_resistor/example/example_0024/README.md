<!-- atlas-category:start -->
# LED current-limiting resistor · Raspi Robot Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0024 · 089c8d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/README.md) · [Board pattern](../../../board_pattern_driver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 270 | P$1 → N$9, P$2 → VCC | Only LED1 and R1 share N$9 | [B4](../../../functional_block_indicator_activity/example/example_0366/README.md) |
| R2 | 270 | P$1 → N$10, P$2 → VCC | Only LED2 and R2 share N$10 | [B5](../../../functional_block_indicator_activity/example/example_0367/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

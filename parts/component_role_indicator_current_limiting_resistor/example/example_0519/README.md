<!-- atlas-category:start -->
# LED current-limiting resistor · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0519 · a081ce

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → N$1, 2 → 3.3V | Only D1 and R1 share N$1 | [B5](../../../functional_block_indicator_activity/example/example_0755/README.md) |
| R2 | 330 | 1 → N$2, 2 → 3.3V | Only D2 and R2 share N$2 | [B7](../../../functional_block_indicator_activity/example/example_0757/README.md) |
| R3 | 330 | 1 → N$3, 2 → 3.3V | Only D3 and R3 share N$3 | [B9](../../../functional_block_indicator_activity/example/example_0758/README.md) |
| R4 | 330 | 1 → N$7, 2 → 3.3V | Only D4 and R4 share N$7 | [B8](../../../functional_block_indicator_status_power/example/example_0295/README.md) |
| R5 | 330 | 1 → N$6, 2 → D23_LED | Only D5 and R5 share N$6 | [B6](../../../functional_block_indicator_activity/example/example_0756/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# LED current-limiting resistor · Black Board Artemis ATP

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0233 · 4be990

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R16 | 4.7k | 1 → N$5, 2 → 3.3V | Only D2 and R16 share N$5 | [B5](../../../functional_block_indicator_activity/example/example_0616/README.md) |
| R12 | 4.7k | 1 → N$9, 2 → 3.3V | Only D3 and R12 share N$9 | [B7](../../../functional_block_indicator_activity/example/example_0617/README.md) |
| R1 | 4.7k | 1 → ~D5/SCK, 2 → N$1 | Only LED1 and R1 share N$1 | [B4](../../../functional_block_indicator_activity/example/example_0527/README.md) |
| R2 | 10k | 1 → N$2, 2 → 3.3V | Only LED2 and R2 share N$2 | [B6](../../../functional_block_indicator_status_power/example/example_0250/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# LED current-limiting resistor · Red Board Edge

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0412 · 80114c

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 470OHM | 1 → Net-(D2-Pad2), 2 → 3.3V | Only D2 and R5 share Net-(D2-Pad2) | [B20](../../../functional_block_indicator_status/example/example_0396/README.md) |
| R6 | 470OHM | 1 → 3.3V, 2 → Net-(D3-Pad2) | Only D3 and R6 share Net-(D3-Pad2) | [B21](../../../functional_block_indicator_status/example/example_0397/README.md) |
| R2 | 470OHM | 1 → Net-(D4-Pad2), 2 → 5V | Only D4 and R2 share Net-(D4-Pad2) | [B22](../../../functional_block_indicator_status/example/example_0398/README.md) |
| R1 | 470OHM | 1 → /SCK, 2 → Net-(D5-Pad2) | Only D5 and R1 share Net-(D5-Pad2) | [B23](../../../functional_block_indicator_status/example/example_0399/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# LED current-limiting resistor · Lily Pad Dev

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0696 · d5a61f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_development_board_lily_pad_dev_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_development_board_lily_pad_dev_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → N$2, 2 → D13 | Only D1 and R1 share N$2 | [B6](../../../functional_block_indicator_activity/example/example_0871/README.md) |
| R12 | 330 | 1 → STAT, 2 → N$33 | Only D4 and R12 share N$33 | [B12](../../../functional_block_indicator_activity/example/example_0874/README.md) |
| R0 | 100 | 1 → N$18, 2 → N$20 | Only LED0 and R0 share N$18 | [B7](../../../functional_block_indicator_activity/example/example_0875/README.md) |
| R8 | 100 | 1 → N$21, 2 → N$23 | Only LED1 and R8 share N$21 | [B8](../../../functional_block_indicator_activity/example/example_0876/README.md) |
| R9 | 100 | 1 → N$24, 2 → N$26 | Only LED2 and R9 share N$24 | [B9](../../../functional_block_indicator_activity/example/example_0877/README.md) |
| R10 | 100 | 1 → N$27, 2 → N$29 | Only LED3 and R10 share N$27 | [B10](../../../functional_block_indicator_activity/example/example_0872/README.md) |
| R11 | 100 | 1 → N$30, 2 → N$32 | Only LED4 and R11 share N$30 | [B11](../../../functional_block_indicator_activity/example/example_0873/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# LED current-limiting resistor · The Flying Jalapeno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0706 · d8718e

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/README.md) · [Board pattern](../../../board_pattern_controller_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1k | 1 → Net-(D1-PadA), 2 → V1 | Only D1 and R5 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0890/README.md) |
| R6 | 1k | 1 → D13, 2 → Net-(D3-PadA) | Only D3 and R6 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0891/README.md) |
| R20 | 1k | 1 → Net-(D4-PadA), 2 → V2 | Only D4 and R20 share Net-(D4-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0892/README.md) |
| R31 | 1k | 1 → VCC, 2 → Net-(D6-PadA) | Only D6 and R31 share Net-(D6-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0334/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

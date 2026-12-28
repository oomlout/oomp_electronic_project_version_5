<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Artemis Global Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0441 · 88f851

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/README.md) · [Board pattern](../../../board_pattern_gnss_tracker/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1k | 1 → ARTEMIS_RX0, 2 → N$22 | Only D13 and R2 share N$22 | [B8](../../../functional_block_indicator_activity/example/example_0688/README.md) |
| R12 | 1k | 1 → N$5, 2 → 3.3V | Only D2 and R12 share N$5 | [B9](../../../functional_block_indicator_activity/example/example_0689/README.md) |
| R13 | 2.0K | 1 → N$6, 2 → EXT_PWR | Only D3 and R13 share N$6 | [B6](../../../functional_block_indicator_activity/example/example_0686/README.md) |
| R16 | 1k | 1 → N$21, 2 → 3V3SW | Only D4 and R16 share N$21 | [B4](../../../functional_block_indicator_activity/example/example_0683/README.md) |
| R21 | 1k | 1 → N$35, 2 → ARTEMIS_D19 | Only D6 and R21 share N$35 | [B7](../../../functional_block_indicator_activity/example/example_0687/README.md) |
| R3 | 1k | 1 → ARTEMIS_TX0, 2 → N$32 | Only D7 and R3 share N$32 | [B5](../../../functional_block_indicator_activity/example/example_0685/README.md) |
| R29 | 1k | 1 → N$41, 2 → N$40 | Only D9 and R29 share N$40 | [B10](../../../functional_block_indicator_activity/example/example_0684/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

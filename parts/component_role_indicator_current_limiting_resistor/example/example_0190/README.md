<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun LTE GNSS Breakout SARA R510 M8 S

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0190 · 3c01c2

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R33 | 100 | 1 → N$33, 2 → N$34 | Only D12 and R33 share N$34 | [B6](../../../functional_block_indicator_activity/example/example_0489/README.md) |
| R35 | 470 | 1 → N$36, 2 → N$37 | Only D13 and R35 share N$37 | [B5](../../../functional_block_indicator_activity/example/example_0487/README.md) |
| R43 | 1k | 1 → SARA_!ON!, 2 → N$49 | Only D14 and R43 share N$49 | [B9](../../../functional_block_indicator_activity/example/example_0491/README.md) |
| R11 | 1k | 1 → N$7, 2 → N$6 | Only D2 and R11 share N$7 | [B8](../../../functional_block_indicator_status_power/example/example_0324/README.md) |
| R6 | 4.7k | 1 → N$8, 2 → N$1 | Only D4 and R6 share N$8 | [B10](../../../functional_block_indicator_status_power/example/example_0325/README.md) |
| R12 | 4.7k | 1 → N$54, 2 → N$53 | Only D7 and R12 share N$54 | [B7](../../../functional_block_indicator_activity/example/example_0490/README.md) |
| R14 | 4.7k | 1 → N$56, 2 → N$55 | Only D9 and R14 share N$56 | [B11](../../../functional_block_indicator_activity/example/example_0488/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

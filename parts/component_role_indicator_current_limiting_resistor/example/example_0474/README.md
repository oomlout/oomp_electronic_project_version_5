<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun IoT RedBoard - RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0474 · 933e6f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R23 | 4.7k | 1 → Net-(D3-A), 2 → 5V | Only D3 and R23 share Net-(D3-A) | [B9](../../../functional_block_indicator_activity/example/example_0714/README.md) |
| R30 | 2.2k | 1 → GND, 2 → Net-(D5-K) | Only D5 and R30 share Net-(D5-K) | [B6](../../../functional_block_indicator_activity/example/example_0712/README.md) |
| R31 | 2.2k | 1 → GND, 2 → Net-(D6-K) | Only D6 and R31 share Net-(D6-K) | [B7](../../../functional_block_indicator_activity/example/example_0713/README.md) |
| R32 | 4.7k | 1 → Net-(JP6-B), 2 → Net-(D7-K) | Only D7 and R32 share Net-(D7-K) | [B8](../../../functional_block_indicator_status_power/example/example_0163/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

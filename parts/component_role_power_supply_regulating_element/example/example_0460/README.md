<!-- atlas-category:start -->
# Regulating element · SparkFun IoT RedBoard - RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0460 · 933e6f

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U10 | RT9080-3.3 | 1 → VBUS, 2 → GND, 3 → /Core/PERI_POW, 5 → 3.3V_P | Primary device in power supply/linear regulator/rt9080 | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0021/README.md) |
| U11 | RT9080-3.3 | 1 → VBUS, 2 → GND, 3 → Net-(U11-EN), 5 → 3.3V | Primary device in power supply/linear regulator/rt9080 | [B12](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0022/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

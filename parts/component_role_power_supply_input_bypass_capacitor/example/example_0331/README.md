<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun IoT RedBoard - RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0331 · 933e6f

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C30 | 2.2uF | 1 → VBUS, 2 → GND | Recorded association with U10 at VIN on VBUS | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0021/README.md) |
| C27 | 0.1uF | 1 → VBUS, 2 → GND | Recorded association with U11 at VIN on VBUS | [B12](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0022/README.md) |
| C29 | 2.2uF | 1 → VBUS, 2 → GND | Recorded association with U11 at VIN on VBUS | [B12](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0022/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

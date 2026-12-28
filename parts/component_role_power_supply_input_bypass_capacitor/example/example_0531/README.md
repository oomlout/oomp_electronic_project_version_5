<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun Qwiic OLED Display (1.5 in., 128x128)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0531 · e95960

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at IN on 3.3V | [B3](../../../functional_block_power_supply_switching_converter_boost/example/example_0016/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

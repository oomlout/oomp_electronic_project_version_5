<!-- atlas-category:start -->
# Regulating element · SparkFun Qwiic OLED Display (1.5 in., 128x128)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0749 · e95960

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U5 | AP3012 | 1 → /12V_OUT, 2 → GND, 3 → Net-(U5-FB), 4 → 3.3V, 5 → 3.3V | Primary device in power supply/switching converter/boost | [B3](../../../functional_block_power_supply_switching_converter_boost/example/example_0016/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

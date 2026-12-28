<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Mega Pro Mini 3.3 V

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0148 · 4f49e0

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0191/README.md) |
| R3 | 10k | 1 → SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0191/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

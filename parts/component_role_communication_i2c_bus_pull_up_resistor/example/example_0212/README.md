<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun MAX30101 Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0212 · 733f16

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_heart_rate_optical/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 2.2k | 1 → LV_SCL, 2 → 1.8V | Direct pull-up to 1.8V | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0057/README.md) |
| R16 | 2.2k | 1 → LV_SDA, 2 → 1.8V | Direct pull-up to 1.8V | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0057/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

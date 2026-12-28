<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun open Scale

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0111 · 3bf145

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 4.7K | 1 → LV_SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B6](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0082/README.md) |
| R9 | 4.7K | 1 → LV_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0081/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

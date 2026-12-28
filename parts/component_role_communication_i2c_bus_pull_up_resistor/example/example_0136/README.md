<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun GNSS Timing ZED F9 T

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0136 · 4afdf5

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R19 | 2.2k | 1 → SCL/SCK, 2 → N$22 | Optional via JP5 to 3.3V. Jumper state unknown | [B7](../../../functional_block_communication_i2c_pullups/example/example_0176/README.md) |
| R20 | 2.2k | 1 → SDA/!CS, 2 → N$21 | Optional via JP5 to 3.3V. Jumper state unknown | [B7](../../../functional_block_communication_i2c_pullups/example/example_0176/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

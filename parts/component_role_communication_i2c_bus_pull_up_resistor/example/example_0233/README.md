<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0233 · 7b8ce7

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 2.2k | 1 → Net-(JP9-C), 2 → SCL/SCK | Optional via JP9 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0223/README.md) |
| R13 | 2.2k | 1 → Net-(JP9-A), 2 → SDA/~{CS} | Optional via JP9 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0223/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun ZOE M8 Q GPS

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0433 · e57a8d

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_zoe_m8_q_spark_fun_zoe_m8_q_gps_current/README.md) · [Board pattern](../../../board_pattern_gnss_i2c_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_zoe_m8_q_spark_fun_zoe_m8_q_gps_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 2.2k | 1 → SDA/CS, 2 → Net-(JP2-Pad1) | Optional via JP2 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0320/README.md) |
| R4 | 2.2k | 1 → SCL/CLK, 2 → Net-(JP2-Pad3) | Optional via JP2 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0320/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

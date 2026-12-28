<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun Qwiic 5V Boost - AP3012K

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0045 · 17a72f

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_5_v_boost_ap3012_k_spark_fun_qwiic_5_v_boost_ap3012_k_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_5_v_boost_ap3012_k_spark_fun_qwiic_5_v_boost_ap3012_k_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 2.2k | 1 → SDA, 2 → Net-(JP2-C) | Optional via JP2 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0118/README.md) |
| R5 | 2.2k | 1 → Net-(JP2-A), 2 → SCL | Optional via JP2 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0118/README.md) |
| R7 | 2.2k | 1 → Net-(JP4-A), 2 → HV_SDA | Optional via JP4 to VCC. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0119/README.md) |
| R8 | 2.2k | 1 → Net-(JP4-C), 2 → HV_SCL | Optional via JP4 to VCC. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0119/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

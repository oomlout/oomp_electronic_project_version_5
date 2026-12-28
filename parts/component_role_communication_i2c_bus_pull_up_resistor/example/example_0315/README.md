<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Tensor Flow Ambiq Apollo3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0315 · ab76dc

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md) · [Board pattern](../../../board_pattern_controller_machine_learning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 4.7k | 1 → ACCEL_I2C_SCL, 2 → VDD | Direct pull-up to VDD | [B7](../../../functional_block_communication_i2c_pullups/example/example_0263/README.md) |
| R13 | 4.7k | 1 → CAMERA_I2C_SCL, 2 → VDD | Direct pull-up to VDD | [B7](../../../functional_block_communication_i2c_pullups/example/example_0263/README.md) |
| R14 | 4.7k | 1 → ACCEL_I2C_SDA, 2 → VDD | Direct pull-up to VDD | [B7](../../../functional_block_communication_i2c_pullups/example/example_0263/README.md) |
| R15 | 4.7k | 1 → CAMERA_I2C_SDA, 2 → VDD | Direct pull-up to VDD | [B7](../../../functional_block_communication_i2c_pullups/example/example_0263/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

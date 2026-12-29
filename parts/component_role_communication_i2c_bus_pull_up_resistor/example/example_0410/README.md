<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Auto p HAT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0410 · d9aa4c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 5.1k | 1 → SCL_OUT, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0316/README.md) |
| R3 | 5.1k | 1 → SDA_OUT, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0316/README.md) |
| R4 | 10k | 1 → SCL_3.3V, 2 → N$2 | Optional via JP3 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0315/README.md) |
| R45 | 2.2k | 1 → SCL_1.8V, 2 → 1.8V | Direct pull-up to 1.8V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0316/README.md) |
| R47 | 2.2k | 1 → SDA_1.8V, 2 → 1.8V | Direct pull-up to 1.8V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0316/README.md) |
| R5 | 10k | 1 → SDA_3.3V, 2 → N$5 | Optional via JP3 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0315/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

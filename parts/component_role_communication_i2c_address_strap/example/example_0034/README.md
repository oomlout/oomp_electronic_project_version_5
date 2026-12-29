<!-- atlas-category:start -->
# Address strap · SparkFun Nitrogen Dioxide Gas Sensor - GM-102B (Qwiic)

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0034 · 37de09

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_102_b_current/README.md) · [Board pattern](../../../board_pattern_sensor_gas_nitrogen_dioxide/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_102_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | ADR0 | 1 → 3.3V, 2 → ADR0, 3 → GND | Address selector candidate. Verify input function and jumper state | [B12](../../../functional_block_configuration_address/example/example_0217/README.md) |
| JP4 | ADR1 | 1 → 3.3V, 2 → ADR1, 3 → GND | Address selector candidate. Verify input function and jumper state | [B13](../../../functional_block_configuration_address/example/example_0189/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

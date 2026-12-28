<!-- atlas-category:start -->
# Address strap · Spark Fun I2 C Expander PCF8575

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0108 · b260b6

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_i2_c_expander_breakout_pcf8575_spark_fun_i2_c_expander_pcf8575_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_i2_c_expander_breakout_pcf8575_spark_fun_i2_c_expander_pcf8575_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ1 | A0 | 1 → VCC, 2 → A0, 3 → GND | Address selector candidate. Verify input function and jumper state | [B5](../../../functional_block_configuration_address/example/example_0232/README.md) |
| SJ2 | A1 | 1 → VCC, 2 → A1, 3 → GND | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0233/README.md) |
| SJ3 | A2 | 1 → VCC, 2 → A2, 3 → GND | Address selector candidate. Verify input function and jumper state | [B4](../../../functional_block_configuration_address/example/example_0231/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

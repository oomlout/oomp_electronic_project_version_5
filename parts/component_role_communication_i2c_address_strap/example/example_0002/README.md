<!-- atlas-category:start -->
# Address strap · sparkfun esp32 environment sensor shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0002 · 0322ac

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | JUMPER-SMT_2_NO_SILK | 1 → GND, 2 → CCS811_ADDR | Address selector candidate. Verify input function and jumper state | [B19](../../../functional_block_configuration_address/example/example_0145/README.md) |
| JP3 | JUMPER-SMT_3_NO_SILK | 1 → GND, 2 → ADDR_TSL2561, 3 → Net-(JP3-Pad3) | Address selector candidate. Verify input function and jumper state | [B20](../../../functional_block_configuration_address/example/example_0138/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

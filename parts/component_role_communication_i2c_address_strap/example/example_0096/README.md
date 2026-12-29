<!-- atlas-category:start -->
# Address strap · SparkFun Qwiic CCS811 and BME280

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0096 · a733a2

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ADR1 | JUMPER-SMT_2_NO_SILK | 1 → GND, 2 → CCS811_ADDR | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_communication_handshake_cs_address/example/example_0007/README.md) |
| ADR2 | JUMPER-SMT_2_NO_SILK | 1 → GND, 2 → SDO/ADR | Address selector candidate. Verify input function and jumper state | [B3](../../../functional_block_communication_handshake_cs_address/example/example_0007/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

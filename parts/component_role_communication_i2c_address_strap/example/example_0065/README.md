<!-- atlas-category:start -->
# Address strap · Adafruit PCA9685

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0065 · 741595

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/README.md) · [Board pattern](../../../board_pattern_driver_pwm/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ_A0 | SOLDERJUMPERREFLOW_NOPASTE | 1 → VCC, 2 → A0 | Address selector candidate. Verify input function and jumper state | [B1](../../../functional_block_configuration_address/example/example_0042/README.md) |
| SJ_A1 | SOLDERJUMPERREFLOW_NOPASTE | 1 → VCC, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B2](../../../functional_block_configuration_address/example/example_0043/README.md) |
| SJ_A2 | SOLDERJUMPERREFLOW_NOPASTE | 1 → VCC, 2 → A2 | Address selector candidate. Verify input function and jumper state | [B3](../../../functional_block_configuration_address/example/example_0044/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

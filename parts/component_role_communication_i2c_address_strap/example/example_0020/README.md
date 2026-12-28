<!-- atlas-category:start -->
# Address strap · Adafruit Motor Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0020 · 1d5247

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/README.md) · [Board pattern](../../../board_pattern_motor_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| A0 | SOLDERJUMPERREFLOW_NOPASTE | 1 → 3.3V, 2 → A0 | Address selector candidate. Verify input function and jumper state | [B8](../../../functional_block_configuration_address/example/example_0011/README.md) |
| A1 | SOLDERJUMPERREFLOW_NOPASTE | 1 → 3.3V, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B9](../../../functional_block_configuration_address/example/example_0012/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Address strap · Adafruit INA260

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0030 · 2f9043

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ina260_pcb_adafruit_ina260_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0059/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ina260_pcb_adafruit_ina260_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ3 | SOLDERJUMPER | 1 → VCC, 2 → A0 | Address selector candidate. Verify input function and jumper state | [B5](../../../functional_block_configuration_address/example/example_0020/README.md) |
| SJ4 | SOLDERJUMPER | 1 → VCC, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0021/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Address strap · Adafruit ADXL343 ADT7410 Featherwing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0097 · abc215

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0221/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ1 | SOLDERJUMPER | 1 → 3.3V, 2 → A0 | Address selector candidate. Verify input function and jumper state | [B1](../../../functional_block_configuration_address/example/example_0079/README.md) |
| SJ2 | SOLDERJUMPER | 1 → 3.3V, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B2](../../../functional_block_configuration_address/example/example_0080/README.md) |
| SJ3 | SOLDERJUMPER | 1 → SDO, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B3](../../../functional_block_configuration_address/example/example_0081/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

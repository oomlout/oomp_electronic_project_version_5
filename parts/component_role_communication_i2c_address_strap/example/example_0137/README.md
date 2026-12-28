<!-- atlas-category:start -->
# Address strap · Adafruit Neo Key 1x4 QT I2 C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0137 · dd3878

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_key_1x4_pcb_adafruit_neo_key_1x4_qt_i2_c_current/README.md) · [Board pattern](../../../board_pattern_input_keypad_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_key_1x4_pcb_adafruit_neo_key_1x4_qt_i2_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ2 | SOLDERJUMPER | 1 → ADDR0, 2 → GND | Address selector candidate. Verify input function and jumper state | [B9](../../../functional_block_configuration_address/example/example_0124/README.md) |
| SJ3 | SOLDERJUMPER | 1 → ADDR1, 2 → GND | Address selector candidate. Verify input function and jumper state | [B10](../../../functional_block_configuration_address/example/example_0123/README.md) |
| SJ4 | SOLDERJUMPER | 1 → ADDR2, 2 → GND | Address selector candidate. Verify input function and jumper state | [B11](../../../functional_block_configuration_address/example/example_0039/README.md) |
| SJ5 | SOLDERJUMPER | 1 → ADDR3, 2 → GND | Address selector candidate. Verify input function and jumper state | [B12](../../../functional_block_configuration_address/example/example_0119/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

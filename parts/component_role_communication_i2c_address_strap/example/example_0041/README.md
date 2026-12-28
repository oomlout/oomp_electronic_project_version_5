<!-- atlas-category:start -->
# Address strap · Adafruit Neo Trellis 4x4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0041 · 41bc90

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/README.md) · [Board pattern](../../../board_pattern_input_keypad/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ1 | SOLDERJUMPER | 1 → ADDR2, 2 → GND | Address selector candidate. Verify input function and jumper state | [B25](../../../functional_block_configuration_address/example/example_0039/README.md) |
| SJ2 | SOLDERJUMPER | 1 → ADDR3, 2 → GND | Address selector candidate. Verify input function and jumper state | [B26](../../../functional_block_configuration_address/example/example_0119/README.md) |
| SJ3 | SOLDERJUMPER | 1 → ADDR4, 2 → GND | Address selector candidate. Verify input function and jumper state | [B27](../../../functional_block_configuration_address/example/example_0031/README.md) |
| SJ8 | SOLDERJUMPER | 1 → ADDR0, 2 → GND | Address selector candidate. Verify input function and jumper state | [B28](../../../functional_block_configuration_address/example/example_0124/README.md) |
| SJ9 | SOLDERJUMPER | 1 → ADDR1, 2 → GND | Address selector candidate. Verify input function and jumper state | [B29](../../../functional_block_configuration_address/example/example_0123/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

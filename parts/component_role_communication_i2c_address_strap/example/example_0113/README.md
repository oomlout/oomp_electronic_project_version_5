<!-- atlas-category:start -->
# Address strap · Adafruit IS31 FL3741 Matrix

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0113 · baccbe

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_is31_fl3741_pcb_adafruit_is31_fl3741_matrix_current/README.md) · [Board pattern](../../../board_pattern_lighting_matrix/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_is31_fl3741_pcb_adafruit_is31_fl3741_matrix_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ1 | SOLDERJUMPER | 1 → ADDR, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B25](../../../functional_block_configuration_address/example/example_0093/README.md) |
| SJ4 | SOLDERJUMPERCLOSED | 1 → ADDR, 2 → GND | Address selector candidate. Verify input function and jumper state | [B28](../../../functional_block_configuration_address/example/example_0082/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Address strap · PCA9546 STEMMA QT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0121 · c20efe

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_multiplexer/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| A0 | SOLDERJUMPER | 1 → A0, 2 → VCCIO | Address selector candidate. Verify input function and jumper state | [B14](../../../functional_block_configuration_address/example/example_0105/README.md) |
| A1 | SOLDERJUMPER | 1 → A1, 2 → VCCIO | Address selector candidate. Verify input function and jumper state | [B15](../../../functional_block_configuration_address/example/example_0106/README.md) |
| A2 | SOLDERJUMPER | 1 → VCCIO, 2 → A2 | Address selector candidate. Verify input function and jumper state | [B12](../../../functional_block_configuration_address/example/example_0104/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

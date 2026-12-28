<!-- atlas-category:start -->
# Address strap · Adafruit TSC2007

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0135 · daa10f

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tsc2007_pcb_adafruit_tsc2007_current/README.md) · [Board pattern](../../../board_pattern_touch_controller_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tsc2007_pcb_adafruit_tsc2007_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ1 | SOLDERJUMPER | 1 → 3.3V, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0117/README.md) |
| SJ2 | SOLDERJUMPER | 1 → 3.3V, 2 → A0 | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0118/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

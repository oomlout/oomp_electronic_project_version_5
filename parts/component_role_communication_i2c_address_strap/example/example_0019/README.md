<!-- atlas-category:start -->
# Address strap · Adafruit DS2482 S 800 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0019 · 1d2135

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ds2482_s_800_breakout_pcb_adafruit_ds2482_s_800_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_one_wire/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ds2482_s_800_breakout_pcb_adafruit_ds2482_s_800_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ2 | SOLDERJUMPER | 1 → A0, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0115/README.md) |
| SJ3 | SOLDERJUMPER | 1 → VCC, 2 → A2 | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0010/README.md) |
| SJ4 | SOLDERJUMPER | 1 → VCC, 2 → A1 | Address selector candidate. Verify input function and jumper state | [B8](../../../functional_block_configuration_address/example/example_0021/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

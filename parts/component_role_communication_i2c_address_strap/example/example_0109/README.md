<!-- atlas-category:start -->
# Address strap · Adafruit MAX9744

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0109 · b32588

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0035/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ3 | SOLDERJUMPER | 1 → ADDR2_3V3, 2 → GND | Address selector candidate. Verify input function and jumper state | [B23](../../../functional_block_configuration_address/example/example_0091/README.md) |
| SJ4 | SOLDERJUMPER | 1 → ADDR1_3V3, 2 → GND | Address selector candidate. Verify input function and jumper state | [B24](../../../functional_block_configuration_address/example/example_0092/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

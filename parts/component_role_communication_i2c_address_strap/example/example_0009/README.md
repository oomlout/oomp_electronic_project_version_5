<!-- atlas-category:start -->
# Address strap · Adafruit ADS7830 Breakout PCB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0009 · 0ad2ba

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/README.md) · [Board pattern](../../../board_pattern_analog_adc/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ2 | SOLDERJUMPER | 1 → ADDR0, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0005/README.md) |
| SJ3 | SOLDERJUMPER | 1 → ADDR1, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B8](../../../functional_block_configuration_address/example/example_0112/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Address strap · Adafruit PCT2075

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0119 · bf92c7

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pct2075_pcb_adafruit_pct2075_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_contact/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pct2075_pcb_adafruit_pct2075_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ4 | SOLDERJUMPER_2WAY | 1 → GND, 2 → A0, 3 → VCC | Address selector candidate. Verify input function and jumper state | [B5](../../../functional_block_configuration_address/example/example_0102/README.md) |
| SJ5 | SOLDERJUMPER_2WAY | 1 → GND, 2 → A1, 3 → VCC | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0103/README.md) |
| SJ6 | SOLDERJUMPER_2WAY | 1 → GND, 2 → A2, 3 → VCC | Address selector candidate. Verify input function and jumper state | [B4](../../../functional_block_configuration_address/example/example_0101/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

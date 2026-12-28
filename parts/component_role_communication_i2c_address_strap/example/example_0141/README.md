<!-- atlas-category:start -->
# Address strap · Adafruit STEMMA Soil Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0141 · e56f1b

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0298/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ8 | SOLDERJUMPER | 1 → ADDR1, 2 → GND | Address selector candidate. Verify input function and jumper state | [B6](../../../functional_block_configuration_address/example/example_0123/README.md) |
| SJ9 | SOLDERJUMPER | 1 → ADDR0, 2 → GND | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0124/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

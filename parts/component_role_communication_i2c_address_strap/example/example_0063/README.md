<!-- atlas-category:start -->
# Address strap · Adafruit INA237 Power Monitor PCB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0063 · 717cfa

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ina237_power_monitor_pcb_adafruit_ina237_power_monitor_pcb_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0139/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ina237_power_monitor_pcb_adafruit_ina237_power_monitor_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| A0 | SOLDERJUMPERREFLOW_NOPASTE | 1 → VCC, 2 → ADDR0 | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0083/README.md) |
| A1 | SOLDERJUMPERREFLOW_NOPASTE | 1 → VCC, 2 → ADDR1 | Address selector candidate. Verify input function and jumper state | [B8](../../../functional_block_configuration_address/example/example_0084/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

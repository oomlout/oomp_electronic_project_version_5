<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Circuit Playground Bluefruit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0262 · 8d11ce

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → LIS_SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B8](../../../functional_block_communication_i2c_pullups/example/example_0048/README.md) |
| R6 | 10K | 1 → LIS_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B8](../../../functional_block_communication_i2c_pullups/example/example_0048/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

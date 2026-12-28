<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit CAP1188

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0322 · ac2a45

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_touch/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | 10K | 1 → SDA/MISO, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_communication_i2c_pullups/example/example_0056/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

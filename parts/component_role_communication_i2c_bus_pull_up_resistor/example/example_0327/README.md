<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Crickit for Circuit Playground

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0327 · af2ccb

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 2.2K | 1 → CPX_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0057/README.md) |
| R6 | 2.2K | 1 → CPX_SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0057/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

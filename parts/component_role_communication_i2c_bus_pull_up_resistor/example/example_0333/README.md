<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Fun House

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0333 · b0b20e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/README.md) · [Board pattern](../../../board_pattern_controller_multisensor/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → 3.3V, 2 → SCL | Direct pull-up to 3.3V | [B6](../../../functional_block_communication_i2c_pullups/example/example_0060/README.md) |
| R7 | 10K | 1 → 3.3V, 2 → SDA | Direct pull-up to 3.3V | [B6](../../../functional_block_communication_i2c_pullups/example/example_0060/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

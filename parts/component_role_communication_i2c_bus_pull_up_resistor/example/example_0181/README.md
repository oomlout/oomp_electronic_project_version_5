<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit MPL115 A2 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0181 · 60a096

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mpl115_a2_breakout_pcb_adafruit_mpl115_a2_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mpl115_a2_breakout_pcb_adafruit_mpl115_a2_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SCL, 2 → VDD | Direct pull-up to VDD | [B1](../../../functional_block_communication_i2c_pullups/example/example_0033/README.md) |
| R2 | 10K | 1 → SDA, 2 → VDD | Direct pull-up to VDD | [B1](../../../functional_block_communication_i2c_pullups/example/example_0033/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

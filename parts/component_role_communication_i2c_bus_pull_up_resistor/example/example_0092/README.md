<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit HDC1008

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0092 · 32a0b8

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hdc1008_breakout_pcb_adafruit_hdc1008_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_humidity/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hdc1008_breakout_pcb_adafruit_hdc1008_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SCL, 2 → VDD | Direct pull-up to VDD | [B1](../../../functional_block_communication_i2c_pullups/example/example_0015/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

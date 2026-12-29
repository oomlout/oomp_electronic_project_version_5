<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit DS2484 I2 C to 1 Wire Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0308 · a5277a

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ds2484_i2_c_to_1_wire_bus_adapter_breakout_pcb_adafruit_ds2484_i2_c_to_1_wire_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_one_wire/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ds2484_i2_c_to_1_wire_bus_adapter_breakout_pcb_adafruit_ds2484_i2_c_to_1_wire_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → VCC, 2 → SDA | Direct pull-up to VCC | [B3](../../../functional_block_communication_i2c_pullups/example/example_0012/README.md) |
| R3 | 10K | 1 → VCC, 2 → SCL | Direct pull-up to VCC | [B3](../../../functional_block_communication_i2c_pullups/example/example_0012/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

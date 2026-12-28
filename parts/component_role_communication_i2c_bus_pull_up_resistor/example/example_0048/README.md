<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Motor Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0048 · 1af156

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/README.md) · [Board pattern](../../../board_pattern_driver_motor_shield/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 10K | 1 → AD4/SDA, 2 → VCC | Direct pull-up to VCC | [B2](../../../functional_block_communication_i2c_pullups/example/example_0007/README.md) |
| R8 | 10K | 1 → AD5/SCL, 2 → VCC | Direct pull-up to VCC | [B2](../../../functional_block_communication_i2c_pullups/example/example_0007/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic EEPROM

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0250 · 868e97

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_eeprom_breakout_qwiic_eeprom_current/README.md) · [Board pattern](../../../board_pattern_storage_eeprom/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_eeprom_breakout_qwiic_eeprom_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 4.7k | 1 → SDA, 2 → Net-(I2C0-Pad3) | Optional via I2C0 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0234/README.md) |
| R5 | 4.7k | 1 → SCL, 2 → Net-(I2C0-Pad1) | Optional via I2C0 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0234/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

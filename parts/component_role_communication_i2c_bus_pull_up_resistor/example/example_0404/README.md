<!-- atlas-category:start -->
# I²C bus pull-up resistor · Joypad Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0404 · d4d705

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_joy_featherwing_pcb_joypad_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_input_shield_joystick/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_joy_featherwing_pcb_joypad_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | 1 → PA22_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_communication_i2c_pullups/example/example_0073/README.md) |
| R4 | 10k | 1 → PA23_SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_communication_i2c_pullups/example/example_0073/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

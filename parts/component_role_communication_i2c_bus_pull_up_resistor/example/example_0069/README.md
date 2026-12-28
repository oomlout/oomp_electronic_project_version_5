<!-- atlas-category:start -->
# I²C bus pull-up resistor · CAP1203

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0069 · 25b6d0

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_capacitive_touch_slider_cap1203_cap1203_current/README.md) · [Board pattern](../../../board_pattern_input_touch/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_capacitive_touch_slider_cap1203_cap1203_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 2.2k | 1 → SCL, 2 → Net-(JP3-Pad3) | Optional via JP3 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0235/README.md) |
| R5 | 2.2k | 1 → SDA, 2 → Net-(JP3-Pad1) | Optional via JP3 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0235/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

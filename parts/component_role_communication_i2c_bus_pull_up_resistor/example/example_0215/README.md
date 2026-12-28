<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic HUD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0215 · 73dbe2

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_transparent_oled_hud_qwiic_hud_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_transparent_oled_hud_qwiic_hud_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 2.2k | 1 → Net-(JP1-Pad3), 2 → SDA | Optional via JP1 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0213/README.md) |
| R4 | 2.2k | 1 → Net-(JP1-Pad1), 2 → SCL | Optional via JP1 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0213/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

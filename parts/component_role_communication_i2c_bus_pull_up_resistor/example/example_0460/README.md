<!-- atlas-category:start -->
# I²C bus pull-up resistor · Micro Mod Asset Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0460 · f72512

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2k | 1 → SARA_SDA, 2 → N$3 | Optional via JP1 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0156/README.md) |
| R12 | 2.2k | 1 → I2C_SCL, 2 → N$9 | Optional via JP2 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0337/README.md) |
| R4 | 2.2k | 1 → SARA_SCL, 2 → N$2 | Optional via JP1 to 3.3V. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0156/README.md) |
| R7 | 2.2k | 1 → I2C_SDA, 2 → N$13 | Optional via JP2 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0337/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

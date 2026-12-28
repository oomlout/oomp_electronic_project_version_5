<!-- atlas-category:start -->
# I²C bus pull-up resistor · Photon Micro OLED Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0361 · bccd8e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_photon_oled_shield_photon_micro_oled_shield_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_oled/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_oled_shield_photon_micro_oled_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → VDD, 2 → D0/SDA | Direct pull-up to VDD | [B2](../../../functional_block_communication_i2c_pullups/example/example_0289/README.md) |
| R7 | 10K | 1 → VDD, 2 → D1/SCL | Direct pull-up to VDD | [B2](../../../functional_block_communication_i2c_pullups/example/example_0289/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

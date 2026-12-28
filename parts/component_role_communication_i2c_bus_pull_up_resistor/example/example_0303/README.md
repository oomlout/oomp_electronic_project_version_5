<!-- atlas-category:start -->
# I²C bus pull-up resistor · L86-M33 GNSS easyC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0303 · a40f06

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/README.md) · [Board pattern](../../../board_pattern_gnss_receiver_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10k | 1 → SDA, 2 → 3V3 | Direct pull-up to 3V3 | [B6](../../../functional_block_communication_i2c_pullups/example/example_0092/README.md) |
| R7 | 10k | 1 → SCL, 2 → 3V3 | Direct pull-up to 3V3 | [B6](../../../functional_block_communication_i2c_pullups/example/example_0092/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

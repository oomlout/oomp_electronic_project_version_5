<!-- atlas-category:start -->
# I²C bus pull-up resistor · Slider Potentiometer easyC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0305 · a43969

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_soldered_electronics_slider_potentiometer_breakout_with_easy_c_hardware_design_input_slider_potentiometer_easyc_current/README.md) · [Board pattern](../../../board_pattern_input_potentiometer_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_slider_potentiometer_breakout_with_easy_c_hardware_design_input_slider_potentiometer_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → SDA, 2 → 3V3 | Direct pull-up to 3V3 | [B3](../../../functional_block_communication_i2c_pullups/example/example_0093/README.md) |
| R3 | 10k | 1 → SCL, 2 → 3V3 | Direct pull-up to 3V3 | [B3](../../../functional_block_communication_i2c_pullups/example/example_0093/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

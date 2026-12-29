<!-- atlas-category:start -->
# I²C bus pull-up resistor · BMP280-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0483 · 8d51b3

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0033/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4k7 | 1 → LV_SDA, 2 → VCC | Direct pull-up to VCC | [B3](../../../functional_block_level_translation_mosfet/example/example_0010/README.md) |
| R2 | 4k7 | 1 → SDA, 2 → VCCIO | Direct pull-up to VCCIO | [B3](../../../functional_block_level_translation_mosfet/example/example_0010/README.md) |
| R3 | 4k7 | 1 → SCL, 2 → VCCIO | Direct pull-up to VCCIO | [B3](../../../functional_block_level_translation_mosfet/example/example_0010/README.md) |
| R4 | 4k7 | 1 → LV_SCL, 2 → VCC | Direct pull-up to VCC | [B3](../../../functional_block_level_translation_mosfet/example/example_0010/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

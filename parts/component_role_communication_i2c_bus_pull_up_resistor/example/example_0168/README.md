<!-- atlas-category:start -->
# I²C bus pull-up resistor · Weather Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0168 · 59aae8

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_weather/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 4.7K | 1 → 3.3V, 2 → SCL | Direct pull-up to 3.3V | [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0086/README.md) |
| R3 | 4.7K | 1 → 3.3V, 2 → SDA | Direct pull-up to 3.3V | [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0085/README.md) |
| R4 | 4.7K | 1 → 5V, 2 → HV_SDA | Direct pull-up to 5V | [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0085/README.md) |
| R5 | 4.7K | 1 → 5V, 2 → HV_SCL | Direct pull-up to 5V | [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0086/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

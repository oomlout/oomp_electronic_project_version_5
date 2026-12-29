<!-- atlas-category:start -->
# LED current-limiting resistor · Weather Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0282 · 59aae8

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_weather/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → STAT1, 2 → Net-(D1-PadA) | Only D1 and R1 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0562/README.md) |
| R6 | 1K | 1 → STAT2, 2 → Net-(D3-PadA) | Only D3 and R6 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0563/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

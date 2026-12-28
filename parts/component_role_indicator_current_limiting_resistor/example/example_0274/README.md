<!-- atlas-category:start -->
# LED current-limiting resistor · Micro Mod Weather Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0274 · 58bfda

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_weather_carrier_board_micro_mod_weather_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R20 | 1k | 1 → N$16, 2 → N$5 | Only D11 and R20 share N$16 | [B4](../../../functional_block_indicator_status_power/example/example_0224/README.md) |
| R11 | 1k | 1 → N$6, 2 → N$4 | Only D2 and R11 share N$6 | [B5](../../../functional_block_indicator_status_power/example/example_0196/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

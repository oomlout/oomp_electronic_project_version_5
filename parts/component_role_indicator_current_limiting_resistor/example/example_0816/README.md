<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun CAN Bus Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0816 · fbb75d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_can_bus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1K | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R2 share Net-(D2-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0961/README.md) |
| R3 | 1K | 1 → GND, 2 → Net-(D3-PadC) | Only D3 and R3 share Net-(D3-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0962/README.md) |
| R1 | 1K | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R1 share Net-(D4-PadC) | [B7](../../../functional_block_indicator_status_power/example/example_0367/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

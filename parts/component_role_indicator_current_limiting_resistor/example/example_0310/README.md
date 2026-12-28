<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Badger Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0310 · 605436

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R2 share Net-(D2-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0236/README.md) |
| R4 | 330 | 1 → Net-(D3-PadA), 2 → SCK | Only D3 and R4 share Net-(D3-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0595/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

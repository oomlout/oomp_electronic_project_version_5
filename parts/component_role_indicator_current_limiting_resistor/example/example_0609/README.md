<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Thing Plus - RP2350 (Ding and Dent)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0609 · b96645

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R15 | 4.7k | 1 → Net-(PWR0-Pad2), 2 → Net-(D2-PadC) | Only D2 and R15 share Net-(D2-PadC) | [B8](../../../functional_block_indicator_status_power/example/example_0313/README.md) |
| R17 | 4.7k | 1 → Net-(D3-PadA), 2 → V_USB | Only D3 and R17 share Net-(D3-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0816/README.md) |
| R19 | 2.2k | 1 → GND, 2 → Net-(D4-PadC) | Only D4 and R19 share Net-(D4-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0815/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

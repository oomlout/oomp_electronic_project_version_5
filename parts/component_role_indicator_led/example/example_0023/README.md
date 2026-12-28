<!-- atlas-category:start -->
# Indicator LED · Thing Plus ESP32 C6

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0023 · 073941

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | LED-RED_0603-KB | A → 3.3V, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_status_power/example/example_0159/README.md) |
| D4 | Yellow | A → Net-(CHG0-Pad1), C → Net-(U3-STAT) | Two-terminal LED in an indicator circuit | [B35](../../../functional_block_indicator_status/example/example_0362/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

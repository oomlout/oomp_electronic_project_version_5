<!-- atlas-category:start -->
# Indicator LED · RP2040 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0150 · 27c9b5

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Yellow | A → N$17, C → N$9 | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0766/README.md) |
| D3 | RED | A → 3.3V, C → N$7 | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_status_power/example/example_0184/README.md) |
| D4 | BLUE | A → LED_BUILTIN, C → N$1 | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0765/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

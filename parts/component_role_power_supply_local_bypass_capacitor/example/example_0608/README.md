<!-- atlas-category:start -->
# Local bypass capacitor · Red VThing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0608 · a80b4f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C30 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B2](../../../functional_block_programming_debug_controller/example/example_0003/README.md) |
| C7 | 470nF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B2](../../../functional_block_programming_debug_controller/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

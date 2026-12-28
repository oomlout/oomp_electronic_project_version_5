<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Free So C2

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0732 · c8cbe4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C23 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U7 at VDDA on 5V | [B89](../../../functional_block_programming_debug_controller/example/example_0004/README.md) |
| C5 | 1.0uF | 1 → 5V, 2 → GND | Inferred association with U1 at VDDA on 5V | [B5](../../../functional_block_controller_microcontroller_psoc5/example/example_0001/README.md) |
| C6 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U1 at VDDA on 5V | [B5](../../../functional_block_controller_microcontroller_psoc5/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

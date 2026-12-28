<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Micro Mod Function ADIN1110

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0466 · 7eda92

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_single_pair_ethernet_function_board_adin1110_spark_fun_micro_mod_function_adin1110_current/README.md) · [Board pattern](../../../board_pattern_interface_ethernet/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_single_pair_ethernet_function_board_adin1110_spark_fun_micro_mod_function_adin1110_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C16 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDDIO on 3.3V | [B40](../../../functional_block_communication_ethernet_adin1110/example/example_0001/README.md) |
| C17 | 10nF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDDIO on 3.3V | [B40](../../../functional_block_communication_ethernet_adin1110/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

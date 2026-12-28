<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Micro Mod GNSS Function Board ZED F9 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0099 · 199a35

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_function_card/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U9 at VCC on 3.3V | [B43](../../../functional_block_communication_differential_driver/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B67](../../../functional_block_memory_eeprom/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

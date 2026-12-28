<!-- atlas-category:start -->
# Local bypass capacitor · ZED F9 P NEO D9 S Combo

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0210 · 38c0df

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/README.md) · [Board pattern](../../../board_pattern_gnss_dual_receiver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_combo_breakout_zed_f9_p_neo_d9_s_zed_f9_p_neo_d9_s_combo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U4 at VCC on 3.3V | [B41](../../../functional_block_communication_gnss/example/example_0008/README.md) |
| C9 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B41](../../../functional_block_communication_gnss/example/example_0008/README.md) |
| C3 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B40](../../../functional_block_communication_gnss/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

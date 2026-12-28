<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun ZED F9 R Phat

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0725 · c6fe3e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_phat_zed_f9_r_spark_fun_zed_f9_r_phat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B39](../../../functional_block_isolation_optocoupler/example/example_0005/README.md) |
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B40](../../../functional_block_logic_inverter/example/example_0011/README.md) |
| C8 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B41](../../../functional_block_logic_inverter/example/example_0012/README.md) |
| C1 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B32](../../../functional_block_communication_gnss/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

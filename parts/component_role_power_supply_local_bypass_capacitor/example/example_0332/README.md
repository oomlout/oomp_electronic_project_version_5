<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun RTK Facet Main

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0332 · 5a96a5

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_main_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_main_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B70](../../../functional_block_communication_gnss/example/example_0011/README.md) |
| C7 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U3 at VCC on 3.3V | [B70](../../../functional_block_communication_gnss/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

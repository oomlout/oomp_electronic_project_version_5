<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun RTK Facet Display SD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0308 · 53c1be

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_display_spark_fun_rtk_facet_display_sd_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_display_spark_fun_rtk_facet_display_sd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C28 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U13 at VDD on 3.3V | [B3](../../../functional_block_sensor_motion_lis2dh12ns/example/example_0001/README.md) |
| C8 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U13 at VDD on 3.3V | [B3](../../../functional_block_sensor_motion_lis2dh12ns/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

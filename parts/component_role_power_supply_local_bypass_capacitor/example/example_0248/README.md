<!-- atlas-category:start -->
# Local bypass capacitor · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0248 · 440156

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B25](../../../functional_block_analog_switch/example/example_0010/README.md) |
| C14 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VCC on 3.3V | [B26](../../../functional_block_analog_switch/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

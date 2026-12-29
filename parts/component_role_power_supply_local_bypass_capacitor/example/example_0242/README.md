<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun SX1509 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0242 · 4153c5

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → VCC1, 2 → GND | Recorded association with U1 at VCC1 on VCC1 | [B1](../../../functional_block_communication_io_expander_sx1509/example/example_0001/README.md) |
| C3 | 0.1uF | 1 → VCC2, 2 → GND | Recorded association with U1 at VCC2 on VCC2 | [B1](../../../functional_block_communication_io_expander_sx1509/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

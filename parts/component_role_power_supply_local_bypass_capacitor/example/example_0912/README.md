<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Stepoko

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0912 · fcf525

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/README.md) · [Board pattern](../../../board_pattern_controller_cnc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C50 | 0.1uF | 1 → GND, 2 → 5V | Recorded association with U1 at VCC on 5V | [B17](../../../functional_block_controller_microcontroller_atmega328/example/example_0045/README.md) |
| C5 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U6 at VCC on 5V | [B130](../../../functional_block_logic_schmitt_trigger/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

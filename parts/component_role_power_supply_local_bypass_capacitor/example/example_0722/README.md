<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun Thing Plus - RA6M5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0722 · c6430b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_ra6m5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B7](../../../functional_block_controller_microcontroller_ra6m5/example/example_0001/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B7](../../../functional_block_controller_microcontroller_ra6m5/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B7](../../../functional_block_controller_microcontroller_ra6m5/example/example_0001/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B7](../../../functional_block_controller_microcontroller_ra6m5/example/example_0001/README.md) |
| C22 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U5 at VDD on 3.3V | [B49](../../../functional_block_memory_flash/example/example_0059/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

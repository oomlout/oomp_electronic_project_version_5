<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Thing Plus NINA B306

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0211 · 39c3ab

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_nina_b306/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U7 at VDDIO on 3.3V | [B10](../../../functional_block_sensor_environmental_bme280/example/example_0011/README.md) |
| C16 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U7 at VDD on 3.3V | [B10](../../../functional_block_sensor_environmental_bme280/example/example_0011/README.md) |
| C12 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at VDD on 3.3V | [B11](../../../functional_block_sensor_motion_ism330/example/example_0002/README.md) |
| C15 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at VDD on 3.3V | [B11](../../../functional_block_sensor_motion_ism330/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B8](../../../functional_block_controller_module_nina_b306/example/example_0001/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B8](../../../functional_block_controller_module_nina_b306/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

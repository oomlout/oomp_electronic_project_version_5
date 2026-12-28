<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun OpenScale - IoT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0662 · b49130

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VDD on 3.3V | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0052/README.md) |
| C19 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VDD on 3.3V | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0052/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

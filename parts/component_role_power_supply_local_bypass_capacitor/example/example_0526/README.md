<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun ENS160 BME280 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0526 · 91f4a3

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B5](../../../functional_block_sensor_environmental_bme280/example/example_0014/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDDIO on 3.3V | [B5](../../../functional_block_sensor_environmental_bme280/example/example_0014/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_sensor_environmental_ens160/example/example_0002/README.md) |
| C4 | 10uF | 1 → 1.8V, 2 → GND | Inferred association with U2 at VDD on 1.8V | [B6](../../../functional_block_sensor_environmental_ens160/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Local bypass capacitor · Particulate Matter Sensor BMV080

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0841 · eb536c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_particulate_matter_sensor_breakout_bmv080_particulate_matter_bmv080_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_particulate_matter/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_particulate_matter_sensor_breakout_bmv080_particulate_matter_bmv080_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDIO on 3.3V | [B3](../../../functional_block_sensor_environmental_bmv080/example/example_0001/README.md) |
| C2 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDD on 3.3V | [B3](../../../functional_block_sensor_environmental_bmv080/example/example_0001/README.md) |
| C3 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B3](../../../functional_block_sensor_environmental_bmv080/example/example_0001/README.md) |
| C4 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B3](../../../functional_block_sensor_environmental_bmv080/example/example_0001/README.md) |
| C5 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B3](../../../functional_block_sensor_environmental_bmv080/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun Magnetic Imaging Tile - 8x8

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0402 · 6e8748

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_magnetic_imaging_tile_magnetic_imaging_tile_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_imaging/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_magnetic_imaging_tile_magnetic_imaging_tile_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U104 at VDD on 3.3V | [B7](../../../functional_block_logic_counter/example/example_0001/README.md) |
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U105 at VDD on 3.3V | [B8](../../../functional_block_logic_decoder/example/example_0001/README.md) |
| C9 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U106 at VDD on 3.3V | [B5](../../../functional_block_analog_adc/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

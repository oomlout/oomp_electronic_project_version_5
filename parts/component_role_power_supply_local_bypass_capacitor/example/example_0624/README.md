<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic Proximity Sensor VCNL4040

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0624 · abdced

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_proximity_sensor_qwiic_proximity_sensor_vcnl4040_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_proximity/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_proximity_sensor_qwiic_proximity_sensor_vcnl4040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B4](../../../functional_block_sensor_optical_vcnl4040/example/example_0002/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B4](../../../functional_block_sensor_optical_vcnl4040/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

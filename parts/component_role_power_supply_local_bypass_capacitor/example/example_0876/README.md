<!-- atlas-category:start -->
# Local bypass capacitor · AK9753 Human Movement Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0876 · f4dc2d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_infrared_presence/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at DVDD on 3.3V | [B3](../../../functional_block_sensor_optical_ak9753/example/example_0001/README.md) |
| C4 | 1.0uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B3](../../../functional_block_sensor_optical_ak9753/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

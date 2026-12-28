<!-- atlas-category:start -->
# Local bypass capacitor · Adafuit 10 DOF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0742 · cc8a6e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0272/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_10_dof_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B4](../../../functional_block_sensor_environmental_bmp180/example/example_0002/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B5](../../../functional_block_sensor_motion_l3gd20/example/example_0002/README.md) |
| C5 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_sensor_motion_lsm303dlhc/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

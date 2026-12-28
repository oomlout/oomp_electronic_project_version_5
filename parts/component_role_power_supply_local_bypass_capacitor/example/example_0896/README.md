<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun XRP Controller

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0896 · f97338

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0006/README.md) |
| C11 | 0.1uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0006/README.md) |
| C12 | 4.7uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0006/README.md) |
| C16 | 4.7uF | 1 → 1.1V, 2 → GND | Recorded association with U1 at DVDD on 1.1V | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0006/README.md) |
| C29 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at VDDIO on 3.3V | [B15](../../../functional_block_sensor_motion_lsm6dsox/example/example_0006/README.md) |
| C30 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VDD on 3.3V | [B15](../../../functional_block_sensor_motion_lsm6dsox/example/example_0006/README.md) |
| C19 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B103](../../../functional_block_memory_flash/example/example_0066/README.md) |
| C20 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B104](../../../functional_block_memory_ram/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

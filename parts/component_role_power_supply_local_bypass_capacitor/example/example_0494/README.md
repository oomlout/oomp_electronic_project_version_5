<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Qwiic Bus Midpoint

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0494 · 893dfb

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/README.md) · [Board pattern](../../../board_pattern_interface_differential_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B1](../../../functional_block_communication_i2c_buffer_pca9615/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B1](../../../functional_block_communication_i2c_buffer_pca9615/example/example_0002/README.md) |
| C3 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B1](../../../functional_block_communication_i2c_buffer_pca9615/example/example_0002/README.md) |
| C4 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDA on 3.3V | [B1](../../../functional_block_communication_i2c_buffer_pca9615/example/example_0002/README.md) |
| C5 | 1.0uF | 1 → Net-(U3-VCC), 2 → GND | Recorded association with U3 at VCC on Net-(U3-VCC) | [B2](../../../functional_block_power_supply_switching_converter_buck_lmr33630/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

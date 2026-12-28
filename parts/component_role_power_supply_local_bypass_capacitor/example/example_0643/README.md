<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Qwiic Bus Endpoint

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0643 · af47ff

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/README.md) · [Board pattern](../../../board_pattern_interface_differential_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDDA on VCC | [B1](../../../functional_block_communication_i2c_buffer_pca9615/example/example_0003/README.md) |
| C3 | 1.0uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDDA on VCC | [B1](../../../functional_block_communication_i2c_buffer_pca9615/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

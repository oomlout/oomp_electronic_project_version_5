<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun Qwiic Bus Midpoint

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0308 · 893dfb

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/README.md) · [Board pattern](../../../board_pattern_interface_differential_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 100uF | + → VREG_IN, - → GND | Recorded association with U3 at VIN on VREG_IN | [B2](../../../functional_block_power_supply_switching_converter_buck_lmr33630/example/example_0001/README.md) |
| C15 | 0.22uF | 1 → VREG_IN, 2 → GND | Recorded association with U3 at VIN on VREG_IN | [B2](../../../functional_block_power_supply_switching_converter_buck_lmr33630/example/example_0001/README.md) |
| C6 | 4.7uF | 1 → VREG_IN, 2 → GND | Recorded association with U3 at VIN on VREG_IN | [B2](../../../functional_block_power_supply_switching_converter_buck_lmr33630/example/example_0001/README.md) |
| C7 | 4.7uF | 1 → VREG_IN, 2 → GND | Recorded association with U3 at VIN on VREG_IN | [B2](../../../functional_block_power_supply_switching_converter_buck_lmr33630/example/example_0001/README.md) |
| C8 | 0.22uF | 1 → VREG_IN, 2 → GND | Recorded association with U3 at VIN on VREG_IN | [B2](../../../functional_block_power_supply_switching_converter_buck_lmr33630/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

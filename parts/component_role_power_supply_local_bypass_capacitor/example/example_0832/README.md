<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun RTK Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0832 · e8310f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C19 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U13 at VDD on 3.3V | [B12](../../../functional_block_sensor_motion_lis2dh12/example/example_0004/README.md) |
| C28 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U13 at VDD on 3.3V | [B12](../../../functional_block_sensor_motion_lis2dh12/example/example_0004/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B28](../../../functional_block_analog_multiplexer/example/example_0011/README.md) |
| C14 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B51](../../../functional_block_communication_usb_uart_ch340/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

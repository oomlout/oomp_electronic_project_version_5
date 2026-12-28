<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun GPS RTK Surveyor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0514 · 8f7450

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U3 at VCC on 3.3V | [B42](../../../functional_block_communication_gnss/example/example_0016/README.md) |
| C10 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B43](../../../functional_block_communication_usb_uart_ch340/example/example_0025/README.md) |
| C9 | 4.7uF | 1 → VIN, 2 → GND | Inferred association with U10 at VDD on VIN | [B3](../../../functional_block_battery_charger/example/example_0045/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

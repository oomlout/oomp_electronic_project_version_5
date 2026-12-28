<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Artemis Global Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0493 · 88f851

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/README.md) · [Board pattern](../../../board_pattern_gnss_tracker/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.22uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at VDD on 3.3V | [B13](../../../functional_block_sensor_environmental/example/example_0002/README.md) |
| C1 | 10nF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B67](../../../functional_block_communication_usb_uart_ch340/example/example_0024/README.md) |
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B67](../../../functional_block_communication_usb_uart_ch340/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

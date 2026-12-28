<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Polar Heart Rate

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0287 · 4ed183

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U2 at VDD on 5V | [B3](../../../functional_block_controller_microcontroller_pic16f913/example/example_0001/README.md) |
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VCCIO on 3.3V | [B4](../../../functional_block_communication_usb_uart_ft232/example/example_0008/README.md) |
| C14 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U3 at VCC on 5V | [B4](../../../functional_block_communication_usb_uart_ft232/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

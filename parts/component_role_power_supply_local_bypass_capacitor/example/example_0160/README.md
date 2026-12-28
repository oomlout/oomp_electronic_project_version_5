<!-- atlas-category:start -->
# Local bypass capacitor · ESP32 BLDC Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0160 · 2ae693

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_bldc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C23 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U8 at VCC on 3.3V | [B16](../../../functional_block_sensor_magnetic_mag5273/example/example_0003/README.md) |
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B43](../../../functional_block_communication_usb_uart_ch340/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

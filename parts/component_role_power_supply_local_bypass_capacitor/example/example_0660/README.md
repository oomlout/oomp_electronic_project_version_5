<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Data Logger Io T 9 DOF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0660 · b4395f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/README.md) · [Board pattern](../../../board_pattern_data_logger_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C23 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U8 at VDDIO on 3.3V | [B10](../../../functional_block_sensor_magnetic_mmc5983/example/example_0004/README.md) |
| C21 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U7 at VDD on 3.3V | [B11](../../../functional_block_sensor_motion_ism330/example/example_0003/README.md) |
| C22 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U7 at VDD on 3.3V | [B11](../../../functional_block_sensor_motion_ism330/example/example_0003/README.md) |
| C3 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B36](../../../functional_block_communication_usb_uart_ch340/example/example_0032/README.md) |
| C4 | 10nF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B36](../../../functional_block_communication_usb_uart_ch340/example/example_0032/README.md) |
| C26 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U9 at VCC on 3.3V | [B34](../../../functional_block_analog_switch/example/example_0007/README.md) |
| C27 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U10 at VCC on 3.3V | [B33](../../../functional_block_analog_switch/example/example_0008/README.md) |
| C28 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U10 at VCC on 3.3V | [B33](../../../functional_block_analog_switch/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

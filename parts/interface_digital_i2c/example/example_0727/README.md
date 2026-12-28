<!-- atlas-category:start -->
# I²C · Spark Fun Data Logger Io T 9 DOF

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0727 · b4395f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/README.md) · [Board pattern](../../../board_pattern_data_logger_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | QWIIC_RIGHT_ANGLE | 3 → QWIIC_SDA, 4 → QWIIC_SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0033/README.md) |
| J4 | Vertical Qwiic Connector | 3 → QWIIC_SDA, 4 → QWIIC_SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0033/README.md) |
| J5 | I2C_STANDARD_NO_SILK | 3 → QWIIC_SDA, 4 → QWIIC_SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0033/README.md) |
| U1 | ESP-WROOM-32E | 33 → ESP21/SDA, 36 → ESP22/SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0050/README.md) |
| U10 | 74HC4066_QUAD_BILATERAL_SWITCH_QFN | 3 → QWIIC_SDA, 4 → ESP21/SDA, 10 → QWIIC_SCL, 11 → ESP22/SCL | Signal names on the same device | [B33](../../../functional_block_analog_switch/example/example_0008/README.md) |
| U4 | MAX17048 | 7 → ESP22/SCL, 8 → ESP21/SDA | Signal names on the same device | [B35](../../../functional_block_battery_fuel_gauge/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Data Logger Io T 9 DOF](summary.svg)](summary.svg)
<!-- atlas-category:end -->

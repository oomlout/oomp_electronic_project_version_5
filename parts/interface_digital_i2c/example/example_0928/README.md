<!-- atlas-category:start -->
# I²C · Spark Fun RTK Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0928 · e8310f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.199 × 110.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | Internal | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0122/README.md) |
| J17 | Qwiic Right Angle | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0122/README.md) |
| J4 | Qwiic Right Angle | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0122/README.md) |
| R2 | 33 | P1 → SCL_LV, P2 → SDA_LV, P7 → ESP_21/SDA, P8 → ESP_22/SCL | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0375/README.md) |
| U1 | 74HC4052D | 2 → ESP_21/SDA, 15 → ESP_22/SCL | Signal names on the same device | [B28](../../../functional_block_analog_multiplexer/example/example_0011/README.md) |
| U13 | LIS2DH12 | 1 → ESP_22/SCL, 4 → ESP_21/SDA | Signal names on the same device | [B12](../../../functional_block_sensor_motion_lis2dh12/example/example_0004/README.md) |
| U3 | U-BLOX_ZED-F9P | 44 → SDA_LV, 45 → SCL_LV | Signal names on the same device | [B50](../../../functional_block_communication_gnss/example/example_0025/README.md) |
| U5 | ESP-WROOM-3232D | 33 → ESP_21/SDA, 36 → ESP_22/SCL | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_esp32/example/example_0055/README.md) |
| U7 | MAX17048 | 7 → ESP_22/SCL, 8 → ESP_21/SDA | Signal names on the same device | [B49](../../../functional_block_battery_fuel_gauge/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun RTK Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Spark Fun GPS RTK Surveyor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0577 · 8f7450

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.199 × 110.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | Internal | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0122/README.md) |
| J17 | Qwiic Right Angle | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0122/README.md) |
| J4 | Qwiic Right Angle | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0122/README.md) |
| R9 | 33 | P2 → SCL_LV, P3 → SDA_LV, P6 → ESP_21/SDA, P7 → ESP_22/SCL | Signal names on the same device | [B6](../../../functional_block_configuration_resistor_network/example/example_0356/README.md) |
| U1 | ESP-WROOM-3232D-NARROW | 33 → ESP_21/SDA, 36 → ESP_22/SCL | Signal names on the same device | [B15](../../../functional_block_controller_microcontroller_esp32/example/example_0048/README.md) |
| U3 | U-BLOX_ZED-F9P | 44 → SDA_LV, 45 → SCL_LV | Signal names on the same device | [B42](../../../functional_block_communication_gnss/example/example_0016/README.md) |
| U7 | MAX17048 | 7 → ESP_22/SCL, 8 → ESP_21/SDA | Signal names on the same device | [B41](../../../functional_block_battery_fuel_gauge/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun GPS RTK Surveyor](summary.svg)](summary.svg)
<!-- atlas-category:end -->

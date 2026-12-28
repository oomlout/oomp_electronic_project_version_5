<!-- atlas-category:start -->
# I²C · Spark Fun RTK Facet L Band Main

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0839 · d0f9d9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.5 × 43 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0169/README.md) |
| J18 | FPC_12_0.5MM_BACKFLIP | 3 → ESP_22/SCL, 4 → ESP_21/SDA | Signal names on the same connector | [B92](../../../functional_block_connector_flex/example/example_0030/README.md) |
| J8 | FPC_12_0.5MM_BACKFLIP | 9 → ESP_22/SCL, 10 → ESP_21/SDA | Signal names on the same connector | [B93](../../../functional_block_connector_flex/example/example_0031/README.md) |
| U1 | 74HC4052D | 2 → ESP_21/SDA, 15 → ESP_22/SCL | Signal names on the same device | [B34](../../../functional_block_analog_multiplexer/example/example_0010/README.md) |
| U3 | U-BLOX_ZED-F9P | 44 → SDA_LV, 45 → SCL_LV | Signal names on the same device | [B80](../../../functional_block_communication_gnss/example/example_0023/README.md) |
| U5 | ESP-WROOM-3232D-DFMP | 33 → ESP_21/SDA, 36 → ESP_22/SCL | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0054/README.md) |
| U7 | MAX17048 | 7 → ESP_22/SCL, 8 → ESP_21/SDA | Signal names on the same device | [B78](../../../functional_block_battery_fuel_gauge/example/example_0029/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun RTK Facet L Band Main](summary.svg)](summary.svg)
<!-- atlas-category:end -->

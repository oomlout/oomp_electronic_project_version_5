<!-- atlas-category:start -->
# I²C · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0006 · 01de2e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 151.765 × 101.6 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | CONN_10_3.5MM_RA_HEADER | 5 → ESP22/SCL, 6 → ESP21/SDA | Signal names on the same connector | [B157](../../../functional_block_connector_terminal/example/example_0155/README.md) |
| J4 | Vertical Qwiic Connector | 3 → SDA2, 4 → SCL2 | Signal names on the same connector | [B7](../../../functional_block_connector_i2c_qwiic/example/example_0004/README.md) |
| U1 | ESP32-WROVER-IE | 14 → ESP12/SDA2, 23 → ESP15/SCL2, 33 → ESP21/SDA, 36 → ESP22/SCL | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0036/README.md) |
| U15 | USB251XB_USB2514B | 22 → USB251SDA, 24 → USB251SCL | Signal names on the same device | [B125](../../../functional_block_communication_usb_hub/example/example_0002/README.md) |
| U4 | U-BLOX_ZED-F9P | 44 → ESP21/SDA, 45 → ESP22/SCL | Signal names on the same device | [B123](../../../functional_block_communication_gnss/example/example_0003/README.md) |
| U5 | U-BLOX_NEO-D9S-00B | 18 → ESP21/SDA, 19 → ESP22/SCL | Signal names on the same device | [B122](../../../functional_block_communication_gnss/example/example_0002/README.md) |
| U9 | 74LVC4066D_QUAD_BILATERAL_SWITCH | 1 → ESP15/SCL2, 2 → SCL2, 3 → SDA2, 4 → ESP12/SDA2 | Signal names on the same device | [B116](../../../functional_block_analog_switch/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun RTK EVK](summary.svg)](summary.svg)
<!-- atlas-category:end -->

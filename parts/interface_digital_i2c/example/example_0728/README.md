<!-- atlas-category:start -->
# I²C · Reference Station

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0728 · b441a6

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 151.765 × 101.6 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | Vertical Qwiic Connector | 3 → ESP21/SDA, 4 → ESP22/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0147/README.md) |
| J13 | CONN_10_3.5MM_RA_HEADER | 6 → ESP22/SCL, 7 → ESP21/SDA | Signal names on the same connector | [B122](../../../functional_block_connector_terminal/example/example_0220/README.md) |
| J4 | Vertical Qwiic Connector | 3 → ESP21/SDA, 4 → ESP22/SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0147/README.md) |
| U1 | ESP-WROOM-32E | 33 → ESP21/SDA, 36 → ESP22/SCL | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0051/README.md) |
| U5 | ATECC608A | 5 → ESP21/SDA, 6 → ESP22/SCL, 5S → ESP21/SDA, 6S → ESP22/SCL | Signal names on the same device | [B166](../../../functional_block_security_authentication/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Reference Station](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Qwiic GPS RTK2 ublox ZED-F9P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0443 · 6f2213

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Qwiic Right Angle | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0100/README.md) |
| J3 | PTH | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0100/README.md) |
| J4 | Qwiic Right Angle | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0100/README.md) |
| J7 | CONN_09NO_SILK | 1 → SCL/SCK, 4 → SDA/~{CS} | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0100/README.md) |
| U3 | ZED-F9P | 44 → SDA_LV, 45 → SCL_LV | Signal names on the same device | [B29](../../../functional_block_communication_gnss/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic GPS RTK2 ublox ZED-F9P](summary.svg)](summary.svg)
<!-- atlas-category:end -->

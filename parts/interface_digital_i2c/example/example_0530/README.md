<!-- atlas-category:start -->
# I²C · Qwiic GPS RTK ublox NEO M8 P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0530 · 83f40f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40.64 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_07NO_SILK | 4 → SDA/~{CS}, 7 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0115/README.md) |
| J2 | Qwiic Right Angle | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0115/README.md) |
| J3 | PTH | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0115/README.md) |
| J4 | Qwiic Right Angle | 3 → SDA/~{CS}, 4 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0115/README.md) |
| U1 | NEO-M8P | 18 → SDA_LV, 19 → SCL_LV | Signal names on the same device | [B21](../../../functional_block_communication_gnss/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic GPS RTK ublox NEO M8 P](summary.svg)](summary.svg)
<!-- atlas-category:end -->

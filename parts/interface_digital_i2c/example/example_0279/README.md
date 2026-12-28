<!-- atlas-category:start -->
# I²C · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0279 · 440156

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D15 | DF5A5.6LFU | 1 → SDA, 3 → SCL, 4 → SCL, 5 → SDA | Signal names on the same device | [B62](../../../functional_block_protection_esd/example/example_0009/README.md) |
| D16 | DF5A5.6LFU | 3 → SCL, 4 → SDA | Signal names on the same device | [B63](../../../functional_block_protection_esd/example/example_0010/README.md) |
| J11 | Conn_02x10 | 11 → SDA, 13 → SCL | Signal names on the same connector | [B38](../../../functional_block_connector_header_gnss/example/example_0001/README.md) |
| J13 | JST_Locking_6 | 4 → SCL, 5 → SDA | Signal names on the same connector | [B39](../../../functional_block_connector_jst/example/example_0090/README.md) |
| J14 | Qwiic_Vertical | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0072/README.md) |
| J3 | Conn_01x15 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0072/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on GNSS Flex Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->

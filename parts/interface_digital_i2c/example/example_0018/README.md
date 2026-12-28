<!-- atlas-category:start -->
# I²C · RTC Module

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0018 · 041ec4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_rtc_module_rtc_module_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_rtc_module_rtc_module_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | SMD | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0008/README.md) |
| J2 | SMD | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0008/README.md) |
| J3 | PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0008/README.md) |
| U2 | RV-1805 | 4 → SCL, 5 → SDA | Signal names on the same device | [B4](../../../functional_block_clock_realtime_rv1805/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on RTC Module](summary.svg)](summary.svg)
<!-- atlas-category:end -->

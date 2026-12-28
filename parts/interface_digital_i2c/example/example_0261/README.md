<!-- atlas-category:start -->
# I²C · RTC Module

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0261 · 3ed2eb

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_rtc_module_rtc_module_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_rtc_module_rtc_module_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 19.05 × 19.05 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | M05PTH | 4 → SCL, 5 → SDA | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_1697/README.md) |
| U1 | DS1307 | 5 → SDA, 6 → SCL | Signal names on the same device | [B2](../../../functional_block_clock_realtime_ds1307/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on RTC Module](summary.svg)](summary.svg)
<!-- atlas-category:end -->

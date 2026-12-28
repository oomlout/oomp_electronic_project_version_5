<!-- atlas-category:start -->
# I²C · Qwiic RTC RV8803

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0698 · ae8db1

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_real_time_clock_module_rv_8803_qwiic_rtc_rv8803_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_real_time_clock_module_rv_8803_qwiic_rtc_rv8803_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0143/README.md) |
| J2 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0143/README.md) |
| J3 | CONN_08NO_SILK_FEMALE_PTH | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0143/README.md) |
| U1 | RV-8803 | 1 → SDA, 8 → SCL | Signal names on the same device | [B5](../../../functional_block_clock_realtime_rv8803/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic RTC RV8803](summary.svg)](summary.svg)
<!-- atlas-category:end -->

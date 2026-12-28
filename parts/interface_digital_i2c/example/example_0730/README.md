<!-- atlas-category:start -->
# I²C · SparkFun OpenScale - IoT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0730 · b49130

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 46.99 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J9 | Qwiic_RA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0148/README.md) |
| U2 | TMP102 | 1 → SCL, 6 → SDA | Signal names on the same device | [B12](../../../functional_block_sensor_environmental_tmp102/example/example_0004/README.md) |
| U6 | ESP32-PICO-V3-02 | 34 → SCL, 35 → SDA | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0052/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun OpenScale - IoT](summary.svg)](summary.svg)
<!-- atlas-category:end -->

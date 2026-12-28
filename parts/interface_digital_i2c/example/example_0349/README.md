<!-- atlas-category:start -->
# I²C · Spark Fun RTK Facet Display SD

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0349 · 53c1be

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_display_spark_fun_rtk_facet_display_sd_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_display_spark_fun_rtk_facet_display_sd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 49.5 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | FPC_12_0.5MM_BACKFLIP | 9 → ESP_22/SCL, 10 → ESP_21/SDA | Signal names on the same connector | [B8](../../../functional_block_connector_flex/example/example_0018/README.md) |
| J3 | I2C_STANDARD_NO_SILK | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B10](../../../functional_block_connector_header/example/example_1849/README.md) |
| OLED1 | OLED0.66-TRIMTRIM | 16 → ESP_22/SCL, 17 → ESP_21/SDA, 18 → ESP_21/SDA | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0023/README.md) |
| U13 | LIS2DH12NS | 1 → ESP_22/SCL, 4 → ESP_21/SDA | Signal names on the same device | [B3](../../../functional_block_sensor_motion_lis2dh12ns/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun RTK Facet Display SD](summary.svg)](summary.svg)
<!-- atlas-category:end -->

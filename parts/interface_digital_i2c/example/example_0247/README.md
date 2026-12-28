<!-- atlas-category:start -->
# I²C · Spark Fun RTK Facet Display SD

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0247 · 3b031c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_display_sd_current/README.md) · [Board pattern](../../../board_pattern_display_breakout/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_display_sd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 49.5 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | I2C | 3 → ESP_21/SDA, 4 → ESP_22/SCL | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_1661/README.md) |
| U1 | OLED_0.66" | 16 → ESP_22/SCL, 17 → ESP_21/SDA, 18 → ESP_21/SDA | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun RTK Facet Display SD](summary.svg)](summary.svg)
<!-- atlas-category:end -->

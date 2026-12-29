<!-- atlas-category:start -->
# I²C · Spark Fun Level Translator PCA9306

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0638 · 9f54c2

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_pca9306_level_translator_breakout_spark_fun_level_translator_pca9306_current/README.md) · [Board pattern](../../../board_pattern_interface_level_translation/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pca9306_level_translator_breakout_spark_fun_level_translator_pca9306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 19.05 × 12.7 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_041X04_NO_SILK | 3 → SDA1, 4 → SCL1 | Signal names on the same connector | [B5](../../../functional_block_connector_header/example/example_2439/README.md) |
| J2 | CONN_05NO_SILK | 3 → SDA2, 4 → SCL2 | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_2440/README.md) |
| U1 | PCA9306 | P3 → SCL1, P4 → SDA1, P5 → SDA2, P6 → SCL2 | Signal names on the same device | [B7](../../../functional_block_level_translation_integrated_pca9306/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Level Translator PCA9306](summary.svg)](summary.svg)
<!-- atlas-category:end -->

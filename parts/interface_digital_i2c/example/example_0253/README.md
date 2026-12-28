<!-- atlas-category:start -->
# I²C · Spark Fun LTE GNSS Breakout SARA R510 M8 S

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0253 · 3c01c2

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J14 | I2C_STANDARD_NO_SILK | 3 → SARA_SDA, 4 → SARA_SCL | Signal names on the same connector | [B90](../../../functional_block_connector_header/example/example_1675/README.md) |
| U1 | SARA-R510M8S | 26 → SARA_SDA_1.8V, 27 → SARA_SCL_1.8V | Signal names on the same device | [B66](../../../functional_block_communication_cellular/example/example_0005/README.md) |
| U7 | PCA9306 | P3 → SARA_SCL_1.8V, P4 → SARA_SDA_1.8V, P5 → SARA_SDA, P6 → SARA_SCL | Signal names on the same device | [B97](../../../functional_block_level_translation_integrated_pca9306/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun LTE GNSS Breakout SARA R510 M8 S](summary.svg)](summary.svg)
<!-- atlas-category:end -->

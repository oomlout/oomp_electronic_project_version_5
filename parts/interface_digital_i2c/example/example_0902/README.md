<!-- atlas-category:start -->
# I²C · BLM Badge

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0902 · e2dc2f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 56.261 × 81.7245 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_stemma_qt/example/example_0188/README.md) |
| IC3 | ATSAMD21E | 1 → SDA, 2 → SCL | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_atsamd21e/example/example_0012/README.md) |
| R9 | 10K | 7 → SDA, 8 → SCL | Signal names on the same device | [B7](../../../functional_block_configuration_resistor_network/example/example_0275/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on BLM Badge](summary.svg)](summary.svg)
<!-- atlas-category:end -->

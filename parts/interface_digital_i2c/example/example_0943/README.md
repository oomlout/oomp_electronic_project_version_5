<!-- atlas-category:start -->
# I²C · Adafruit Pi Stemma QT Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0943 · ebf53f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_stemma_qt_breakout_pcb_adafruit_pi_stemma_qt_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_stemma_qt_breakout_pcb_adafruit_pi_stemma_qt_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 14.732 × 15.2501 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0190/README.md) |
| R3 | 10K Pack | 7 → SCL, 8 → SDA | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0280/README.md) |
| RPI1 | RASPBERRYPI_2X3_SMTTOP | 3 → SDA, 5 → SCL, 3' → SDA, 5' → SCL | Signal names on the same device | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0190/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Pi Stemma QT Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->

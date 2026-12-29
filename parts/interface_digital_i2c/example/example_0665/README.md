<!-- atlas-category:start -->
# I²C · Adafruit GPIO Expander Bonnet

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0665 · a60268

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65.024 × 30.6705 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA_3V, 4 → SCL_3V | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0132/README.md) |
| IC1 | MCP23017SS | 12 → SCL, 13 → SDA | Signal names on the same device | [B13](../../../functional_block_communication_io_expander_mcp23017/example/example_0003/README.md) |
| JP9 | HEADER-1X2ROUND | 1 → SDA_3V, 2 → SCL_3V | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0132/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 3 → SDA_3V, 5 → SCL_3V, S3 → SDA_3V, S5 → SCL_3V | Signal names on the same connector | [B26](../../../functional_block_connector_host_raspberry_pi/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit GPIO Expander Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->

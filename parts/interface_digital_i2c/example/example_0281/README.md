<!-- atlas-category:start -->
# I²C · Adafruit ATECC608

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0281 · 446bc1

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_atecc608_pcb_adafruit_atecc608_current/README.md) · [Board pattern](../../../board_pattern_security_authentication/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_atecc608_pcb_adafruit_atecc608_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0060/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0060/README.md) |
| ECC1 | ATECC608 | 5 → SDA, 6 → SCL | Signal names on the same device | [B1](../../../functional_block_security_secure_element_atecc608/example/example_0001/README.md) |
| JP2 | HEADER-1X4ROUND | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0060/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ATECC608](summary.svg)](summary.svg)
<!-- atlas-category:end -->

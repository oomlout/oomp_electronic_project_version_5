<!-- atlas-category:start -->
# I²C · Adafruit Infineon Trust M

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0468 · 7380fd

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_infineon_trust_m_pcb_adafruit_infineon_trust_m_current/README.md) · [Board pattern](../../../board_pattern_security_authentication/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_infineon_trust_m_pcb_adafruit_infineon_trust_m_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0091/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0091/README.md) |
| IC1 | OPTIGA_TRUST_X | 3 → SDA, 8 → SCL | Signal names on the same device | [B1](../../../functional_block_security_secure_element_optiga/example/example_0001/README.md) |
| JP1 | HEADER-1X570MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0091/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Infineon Trust M](summary.svg)](summary.svg)
<!-- atlas-category:end -->

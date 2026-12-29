<!-- atlas-category:start -->
# I²C · Adafruit 24 LC32 I2 C EEPROM

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0034 · 088152

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_24_lc32_pcb_adafruit_24_lc32_i2_c_eeprom_current/README.md) · [Board pattern](../../../board_pattern_storage_eeprom/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_24_lc32_pcb_adafruit_24_lc32_i2_c_eeprom_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0010/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0010/README.md) |
| JP1 | HEADER-1X670MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0010/README.md) |
| Q2 | BSS138 | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B1](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0009/README.md) |
| R3 | 10K | 5 → SDA_3V, 6 → SDA, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B1](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0009/README.md) |
| U1 | Generic I2C EEPROM | 5 → SDA_3V, 6 → SCL_3V | Signal names on the same device | [B10](../../../functional_block_memory_eeprom/example/example_0001/README.md) |
| U3 | Generic I2C EEPROM | 5 → SDA_3V, 6 → SCL_3V | Signal names on the same device | [B11](../../../functional_block_memory_eeprom/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 24 LC32 I2 C EEPROM](summary.svg)](summary.svg)
<!-- atlas-category:end -->

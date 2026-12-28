<!-- atlas-category:start -->
# I²C · Adafruit ST25 DV16

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0122 · 1a6b8b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_st25_dv16_pcb_adafruit_st25_dv16_current/README.md) · [Board pattern](../../../board_pattern_radio_nfc_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_st25_dv16_pcb_adafruit_st25_dv16_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 31.75 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0027/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0027/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0027/README.md) |
| R3 | 10K | 6 → SCL, 7 → SDA | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0040/README.md) |
| RF1 | ST25DVXX_TSSOP | 5 → SDA, 6 → SCL | Signal names on the same device | [B4](../../../functional_block_communication_radio_nfc_st25dv/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit ST25 DV16](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Adafruit DPS310

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0607 · 95a7a2

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dps310_pcb_adafruit_dps310_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dps310_pcb_adafruit_dps310_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0117/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDI/SDA, 4 → SCK/SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0117/README.md) |
| JP1 | HEADER-1X770MIL | 4 → SCK/SCL, 6 → SDI/SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0117/README.md) |
| Q2 | BSS138 | 3 → SDI/SDA, 6 → SCK/SCL | Signal names on the same device | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0034/README.md) |
| R3 | 10K | 6 → SDI/SDA, 8 → SCK/SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0173/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DPS310](summary.svg)](summary.svg)
<!-- atlas-category:end -->

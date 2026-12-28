<!-- atlas-category:start -->
# I²C · Adafruit Feather RP2040 Adalogger

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0345 · 52d1e8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QTRA | 3 → SDA, 4 → SCL | Signal names on the same connector | [B7](../../../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md) |
| IC1 | RP2040_QFN56 | 4 → SDA, 5 → SCL | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_rp2040/example/example_0011/README.md) |
| JP3 | HEADER-1X12 | 11 → SCL, 12 → SDA | Signal names on the same connector | [B7](../../../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Feather RP2040 Adalogger](summary.svg)](summary.svg)
<!-- atlas-category:end -->

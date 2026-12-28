<!-- atlas-category:start -->
# I²C · Adafruit Metro RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0001 · 001761

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | 22p BOTTOM 0.5mm FPC | 20 → SCL, 21 → SDA | Signal names on the same connector | [B34](../../../functional_block_connector_flex/example/example_0001/README.md) |
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0001/README.md) |
| IOH0 | 20611 | 1 → SCL, 2 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0001/README.md) |
| X4 | RP2350B | 20 → SDA, 21 → SCL | Signal names on the same connector | [B6](../../../functional_block_controller_microcontroller_rp2350/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Metro RP2350](summary.svg)](summary.svg)
<!-- atlas-category:end -->

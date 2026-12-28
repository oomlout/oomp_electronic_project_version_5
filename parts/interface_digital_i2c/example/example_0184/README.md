<!-- atlas-category:start -->
# I²C · Adafruit RP2040 Tester Brains

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0184 · 2b4cf7

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/README.md) · [Board pattern](../../../board_pattern_programmer_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_rp2040_based_tester_brains_pcb_adafruit_rp2040_tester_brains_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 104.013 × 69.85 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CB1 | PICOWBELL_DUALSMT | S11 → SDA, S12 → SDA, S13 → SCL, S14 → SCL | Signal names on the same connector | [B12](../../../functional_block_connector_pico/example/example_0001/README.md) |
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_stemma_qt/example/example_0039/README.md) |
| JP8 | HEADER-1X12OVAL | 1 → SDA, 2 → SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_stemma_qt/example/example_0039/README.md) |
| X3 | TESTER_PROGCABLE_FLIP | 13 → SCL, 14 → SDA | Signal names on the same connector | [B24](../../../functional_block_programming_debug_port/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit RP2040 Tester Brains](summary.svg)](summary.svg)
<!-- atlas-category:end -->

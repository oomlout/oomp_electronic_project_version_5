<!-- atlas-category:start -->
# I²C · Adafruit AW9523

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0618 · 98872c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_aw9523_pcb_adafruit_aw9523_current/README.md) · [Board pattern](../../../board_pattern_interface_io_expander/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_aw9523_pcb_adafruit_aw9523_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0121/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0121/README.md) |
| IC1 | AW9523 | 19 → SCL, 20 → SDA | Signal names on the same device | [B5](../../../functional_block_communication_io_expander_aw9523/example/example_0001/README.md) |
| JP1 | HEADER-1X11 | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0121/README.md) |
| R3 | 10K | 7 → SDA, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0182/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit AW9523](summary.svg)](summary.svg)
<!-- atlas-category:end -->

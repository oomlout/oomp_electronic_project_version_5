<!-- atlas-category:start -->
# I²C · Adafruit Macro Pad 2040

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0105 · 16958c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/README.md) · [Board pattern](../../../board_pattern_input_keypad/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 104.14 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_stemma_qt/example/example_0022/README.md) |
| IC3 | RP2040_QFN56 | 31 → SDA, 32 → SCL | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_rp2040/example/example_0004/README.md) |
| R14 | 5.1K | 2 → SDA, 3 → SCL | Signal names on the same device | [B8](../../../functional_block_configuration_resistor_network/example/example_0030/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Macro Pad 2040](summary.svg)](summary.svg)
<!-- atlas-category:end -->

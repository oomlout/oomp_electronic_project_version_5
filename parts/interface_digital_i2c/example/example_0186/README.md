<!-- atlas-category:start -->
# I²C · Adafruit QT2040 Trinkey

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0186 · 2b7d51

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QTSKINNY | 3 → SDA, 4 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0040/README.md) |
| IC2 | RP2040_QFN56 | 27 → SDA, 28 → SCL | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0007/README.md) |
| R1 | 10K | 2 → SCL, 3 → SDA | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0058/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit QT2040 Trinkey](summary.svg)](summary.svg)
<!-- atlas-category:end -->

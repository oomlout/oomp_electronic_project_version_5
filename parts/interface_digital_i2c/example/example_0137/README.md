<!-- atlas-category:start -->
# I²C · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0137 · 1eab69

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85.725 × 53.975 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0031/README.md) |
| JP3 | 2x16 SOCKET | 8 → SCL, 10 → SDA | Signal names on the same connector | [B59](../../../functional_block_connector_header_expansion/example/example_0001/README.md) |
| Q2 | BSS138 Dual | 1 → SCL, 3 → SDA_5V, 4 → SDA, 6 → SCL_5V | Signal names on the same device | [B9](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0007/README.md) |
| R15 | 10K Pack | 1 → SCL_5V, 2 → SDA, 3 → SDA_5V, 4 → SCL | Signal names on the same device | [B6](../../../functional_block_configuration_resistor_network/example/example_0047/README.md) |
| U4 | TLV320DAC3100 | 9 → SDA, 10 → SCL | Signal names on the same device | [B47](../../../functional_block_audio_dac/example/example_0002/README.md) |
| X4 | RP2350B | 20 → SDA, 21 → SCL | Signal names on the same connector | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0002/README.md) |
| X7 | 47151-0001 | 15 → SCL_5V, 16 → SDA_5V | Signal names on the same connector | [B56](../../../functional_block_connector_hdmi/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Fruit Jam](summary.svg)](summary.svg)
<!-- atlas-category:end -->

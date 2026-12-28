<!-- atlas-category:start -->
# I²C · Adafruit Sparkle Motion WLED Friend

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0674 · a893dc

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 33.147 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | JST SH 4P | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0134/README.md) |
| R1 | 10K Pack | 3 → SCL, 4 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0209/README.md) |
| X3 | HUSB238 | 6 → SDA, 7 → SCL | Signal names on the same connector | [B25](../../../functional_block_communication_usb_pd/example/example_0001/README.md) |
| X4 | ESP32-MINI-1 | 16 → SDA, 18 → SCL | Signal names on the same connector | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Sparkle Motion WLED Friend](summary.svg)](summary.svg)
<!-- atlas-category:end -->

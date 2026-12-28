<!-- atlas-category:start -->
# I²C · pico dev

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0204 · 308c4f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_u2if_pico_dev_pico_dev_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_u2if_pico_dev_pico_dev_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 99.06 × 76.2 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | I2C0 | 2 → SCL_0, 3 → SDA_0 | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_0277/README.md) |
| J6 | I2C0 | 2 → SCL_0, 3 → SDA_0 | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_0278/README.md) |
| J7 | I2C0 | 2 → SCL_0, 3 → SDA_0 | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_0279/README.md) |
| U1 | Pico | 6 → SDA_0, 7 → SCL_0, 19 → SDA_1, 20 → SCL_1 | Signal names on the same device | [B30](../../../functional_block_unresolved_device/example/example_0013/README.md) |
| U2 | SSD1306_I2C | 3 → SCL_1, 4 → SDA_1 | Signal names on the same device | [B31](../../../functional_block_display_panel/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on pico dev](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · pico dev

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0919 · e556e4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_u2if_pico_dev_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0032/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_u2if_pico_dev_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 99.06 × 76.2 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J22 | I2C1 | 2 → SDA1_GP14, 3 → SCL1_GP15 | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_1163/README.md) |
| J23 | I2C1 | 2 → SDA1_GP14, 3 → SCL1_GP15 | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_1164/README.md) |
| J5 | I2C0 | 2 → SCL_0, 3 → SDA_0 | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_1166/README.md) |
| J6 | I2C0 | 2 → SCL_0, 3 → SDA_0 | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_1167/README.md) |
| J7 | I2C0 | 2 → SCL_0, 3 → SDA_0 | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1168/README.md) |
| U1 | Pico | 6 → SDA_0, 7 → SCL_0, 19 → SDA1_GP14, 20 → SCL1_GP15 | Signal names on the same device | [B39](../../../functional_block_unresolved_device/example/example_0018/README.md) |
| U2 | SSD1306_I2C | 3 → SCL1_GP15, 4 → SDA1_GP14 | Signal names on the same device | [B40](../../../functional_block_display_panel/example/example_0045/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on pico dev](summary.svg)](summary.svg)
<!-- atlas-category:end -->

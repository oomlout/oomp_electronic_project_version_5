<!-- atlas-category:start -->
# I²C · Adafruit 1.2inch 8x8 backpack

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0218 · 33d726

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_1_2inch_8x8_backpack_current/README.md) · [Board pattern](../../../board_pattern_display_led_matrix/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_1_2inch_8x8_backpack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 40.64 × 32.004 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | 1X4-CLEANBIG | 1 → SCL, 2 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0046/README.md) |
| CONN1 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0046/README.md) |
| CONN2 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0046/README.md) |
| U2 | HT16K33 | P$26 → SCL, P$27 → SDA | Signal names on the same device | [B1](../../../functional_block_display_led_driver_ht16k33/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 1.2inch 8x8 backpack](summary.svg)](summary.svg)
<!-- atlas-category:end -->

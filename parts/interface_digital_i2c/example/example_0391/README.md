<!-- atlas-category:start -->
# I²C · Adafruit TFT 2.8in Resistive Touchshield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0391 · 5e9daf

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 70.358 × 54.356 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ARD0 | ARDUINO_R3_ICSPSMT | SCL → SCL, SDA → SDA | Signal names on the same connector | [B32](../../../functional_block_connector_arduino/example/example_0012/README.md) |
| CONN1 | STEMMA_I2C_QT | 3 → SDA_3V, 4 → SCL_3V | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0075/README.md) |
| IC2 | TSC2007PW | 11 → SDA_3V, 12 → SCL_3V | Signal names on the same device | [B34](../../../functional_block_input_touch_tsc2007/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit TFT 2.8in Resistive Touchshield](summary.svg)](summary.svg)
<!-- atlas-category:end -->

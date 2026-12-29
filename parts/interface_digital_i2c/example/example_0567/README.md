<!-- atlas-category:start -->
# I²C · Adafruit TCS3448 14-Channel Light / Color Sensor Breakout - STEMMA QT / Qwiic

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0567 · 8cf001

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tcs3448_14_channel_light_color_sensor_breakout_pcb_adafruit_tcs3448_14_channel_light_color_sensor_breakout_rev_e_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tcs3448_14_channel_light_color_sensor_breakout_pcb_adafruit_tcs3448_14_channel_light_color_sensor_breakout_rev_e_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0111/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0111/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0111/README.md) |
| Q2 | BSS138 | 1 → SCL_2V, 3 → SDA, 4 → SDA_2V, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0032/README.md) |
| R3 | 10K Pack | 5 → SDA_2V, 6 → SDA, 7 → SCL_2V, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0164/README.md) |
| X1 | TCS3448 | 2 → SCL_2V, 8 → SDA_2V | Signal names on the same connector | [B5](../../../functional_block_sensor_optical_tcs3448/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit TCS3448 14-Channel Light / Color Sensor Breakout - STEMMA QT / Qwiic](summary.svg)](summary.svg)
<!-- atlas-category:end -->
